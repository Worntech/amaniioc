import json
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from web.models import Patient


def clean_value(value):
    if value is None:
        return ""
    return str(value).strip()


def map_gender(old_value):
    value = clean_value(old_value).lower()
    if value == "male":
        return Patient.Gender.MALE
    elif value == "female":
        return Patient.Gender.FEMALE
    return Patient.Gender.OTHER


def map_payer_type(old_value):
    value = clean_value(old_value).lower()
    if value == "nhif":
        return Patient.PayerType.NHIF
    return Patient.PayerType.CASH


def parse_registration_date(value):
    if not value:
        return timezone.now()

    dt = parse_datetime(value)
    if dt is None:
        return timezone.now()

    if timezone.is_naive(dt):
        dt = timezone.make_aware(dt, timezone.get_current_timezone())

    return dt


class Command(BaseCommand):
    help = "Import patients from old website JSON dump into new Patient model."

    def add_arguments(self, parser):
        parser.add_argument("json_file", type=str, help="Path to old patients JSON file")
        parser.add_argument(
            "--limit",
            type=int,
            default=None,
            help="Import only first N records for testing",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        json_file = options["json_file"]
        limit = options["limit"]

        try:
            with open(json_file, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            raise CommandError(f"File not found: {json_file}")
        except json.JSONDecodeError:
            raise CommandError("Invalid JSON file.")

        if not isinstance(data, list):
            raise CommandError("Expected Django dumpdata JSON list.")

        created_count = 0
        skipped_count = 0

        for index, item in enumerate(data, start=1):
            if limit and index > limit:
                break

            fields = item.get("fields", {})

            first_name = clean_value(fields.get("First_Name"))
            other_names = clean_value(fields.get("Middle_Name"))
            last_name = clean_value(fields.get("Last_Name"))
            gender = map_gender(fields.get("Sex"))
            address = clean_value(fields.get("Place"))
            phone_number = clean_value(fields.get("Phone"))
            payer_type = map_payer_type(fields.get("Payment"))
            registration_date = parse_registration_date(fields.get("date_joined"))

            # Kama jina lote halipo, ruka
            if not first_name and not last_name:
                skipped_count += 1
                self.stdout.write(
                    self.style.WARNING(
                        f"Skipped row {index}: missing first_name and last_name"
                    )
                )
                continue

            # Kuepuka duplicate rahisi
            duplicate_qs = Patient.objects.filter(
                first_name__iexact=first_name or "",
                last_name__iexact=last_name or "",
                phone_number=phone_number or "",
            )
            if duplicate_qs.exists():
                skipped_count += 1
                self.stdout.write(
                    self.style.WARNING(
                        f"Skipped row {index}: possible duplicate "
                        f"({first_name} {last_name}, {phone_number})"
                    )
                )
                continue

            patient = Patient(
                # patient_number HATUWEKI -> itajigenerate yenyewe
                first_name=first_name or "Unknown",
                last_name=last_name or "Unknown",
                other_names=other_names,

                gender=gender,
                date_of_birth=None,          # old model haina DOB halisi
                marital_status="",

                phone_number=phone_number,
                alt_phone_number="",
                email="",
                national_id="",
                occupation="",

                address=address,
                city="",
                region="",
                country="Tanzania",

                payer_type=payer_type,
                nhif_number="",
                nhif_scheme="",

                next_of_kin_name="",
                next_of_kin_relationship="",
                next_of_kin_phone="",

                registration_date=registration_date,
                status=Patient.Status.ACTIVE,
                is_deleted=False,
            )

            # save() yako itagenerate patient_number automatically
            patient.save()
            created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Import completed. Created: {created_count}, Skipped: {skipped_count}"
            )
        )