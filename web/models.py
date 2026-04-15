# BillingInvoiceItem.save()
from django.conf import settings
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.utils import timezone
from decimal import Decimal
from django.db.models import Sum
from django.contrib.auth.models import Group, Permission

from django.db import models
from django.contrib.auth.models import PermissionsMixin
from django.contrib.auth.base_user import AbstractBaseUser

import os
from pathlib import Path

from datetime import timedelta
from django.utils import timezone
import secrets

from django.conf import settings
from django.core.files.storage import FileSystemStorage
from django.db import models
from django.utils import timezone




# user table--------------------------------------------------------------------
class MyUserManager(BaseUserManager):
    def create_user(self, email, username, password=None):
        if not email:
            raise ValueError("email is required")
        if not username:
            raise ValueError("Your user name is required")
        
        

        user=self.model(
            email=self.normalize_email(email),
            username=username,
            
            
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self, email, username, password=None):
        user=self.create_user(
            email=self.normalize_email(email),
            username=username,
            password=password,

        )
        user.is_admin=True
        user.is_staff=True
        
        user.is_superuser=True
        user.save(using=self._db)
        return user


class MyUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(verbose_name="email", max_length=100, unique=True)
    username = models.CharField(verbose_name="user name", max_length=100, unique=True)

    date_joined = models.DateTimeField(verbose_name="date joined", auto_now_add=True)
    last_login = models.DateTimeField(verbose_name="last login", auto_now=True)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=True)   # anaweza kuingia admin/site (optional)
    is_admin = models.BooleanField(default=False)  # (optional)
    hide_email = models.BooleanField(default=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    objects = MyUserManager()

    def __str__(self):
        return self.username


class PasswordResetSMSCode(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="password_reset_sms_codes",
    )
    phone_number = models.CharField(max_length=30)
    code = models.CharField(max_length=6, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["user", "code"]),
            models.Index(fields=["expires_at"]),
        ]

    def __str__(self):
        return f"{self.user} - {self.code}"

    @property
    def is_expired(self):
        return timezone.now() > self.expires_at

    @property
    def is_used(self):
        return self.used_at is not None

    @classmethod
    def generate_code(cls, length=6):
        return "".join(secrets.choice("0123456789") for _ in range(length))

    @classmethod
    def issue_for_user(cls, user, phone_number):
        # close old active codes
        cls.objects.filter(
            user=user,
            used_at__isnull=True,
            expires_at__gte=timezone.now(),
        ).update(used_at=timezone.now())

        return cls.objects.create(
            user=user,
            phone_number=phone_number,
            code=cls.generate_code(),
            expires_at=timezone.now() + timedelta(minutes=10),
        )
        
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.code})"


class StaffRole(models.Model):
    name = models.CharField(max_length=100, unique=True)  # e.g. Doctor, Nurse
    code = models.CharField(max_length=30, unique=True)   # e.g. DOCTOR, NURSE
    is_clinical = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Staff role"
        verbose_name_plural = "Staff roles"
        ordering = ["name"]

    def __str__(self):
        return self.name



class SystemPermission(models.Model):
    """
    Dummy model: tunaitumia kutengeneza custom permissions za app nzima
    kama staff_create, patient_list, reports, n.k.
    """
    class Meta:
        managed = True
        default_permissions = ()  # isi-create add/change/delete/view za model hii
        permissions = [
            # =========================
            # STAFF
            # =========================
            ("staff_list", "Can view staff list"),
            ("staff_create", "Can create staff"),
            ("staff_update", "Can update staff"),
            ("staff_delete", "Can delete staff"),

            # =========================
            # ROLES & PERMISSIONS
            # =========================
            ("role_list", "Can view roles list"),
            ("role_create", "Can create role"),
            ("role_update", "Can update role"),
            ("role_delete", "Can delete role"),

            # =========================
            # PATIENTS
            # =========================
            ("patient_list", "Can view patient list"),
            ("patient_create", "Can register patient"),
            ("patient_update", "Can update patient"),
            ("patient_delete", "Can delete patient"),

            # =========================
            # OPD / CLINICS
            # =========================
            ("clinic_list", "Can view clinics"),
            ("visit_register", "Can register visit"),
            ("opd_visit_list", "Can view OPD visit list"),
            ("clinic_examination", "Can perform clinic examination"),

            ("clinic_deactivate", "Can deactivate clinic"),

            ("clinic_update", "Can edit clinic"),
            ("clinic_field_create", "Can create clinic field"),
            ("clinic_field_update", "Can update clinic field"),
            ("clinic_field_delete", "Can delete clinic field"),

            # =========================
            # IPD / WARDS
            # =========================
            ("ward_list", "Can view wards & beds"),
            ("ward_create", "Can create ward"),
            ("ward_update", "Can update ward"),
            ("ward_detail", "Can view ward detail"),
            ("ward_delete", "Can deactivate ward"),

            ("admission_list", "Can view admissions"),
            ("admission_discharged_list", "Can view discharged admissions"),

            ("admission_create", "Can create admission"),
            ("admission_update", "Can edit admission"),
            ("admission_detail", "Can view admission detail"),
            ("request_admission_from_visit", "Can request admission from visit"),

            ("admission_discharge", "Can make admission discharge"),

            ("bed_block", "Can block/deactivate bed"),
            ("bed_create", "Can add bed"),
            ("bed_update", "Can edit bed"),
            ("bed_delete", "Can delete/deactivate bed"),

            # =========================
            # SURGERY
            # =========================
            ("surgery_order_list", "Can view surgery orders"),
            ("surgery_order_detail", "Can view surgery order detail"),
            ("surgery_order_create_from_visit", "Can create surgery order from OPD visit"),
            ("surgery_order_create_from_admission", "Can create surgery order from admission"),

            ("surgery_procedure_list", "Can view surgery procedures"),
            ("surgery_procedure_create", "Can create surgery procedure"),
            ("surgery_procedure_update", "Can update surgery procedure"),
            
            ("surgery_order_update_status", "Can update surgery order status"),

            # =========================
            # LAB
            # =========================
            ("lab_order_list", "Can view lab orders"),
            ("lab_test_list", "Can view lab test catalog"),

            # =========================
            # IMAGING
            # =========================
            ("imaging_test_list", "Can view imaging tests"),
            ("imaging_worklist", "Can view imaging worklist"),

            # =========================
            # PHARMACY
            # =========================
            ("pharmacy_dashboard", "Can view pharmacy dashboard"),
            ("prescription_queue", "Can view prescription queue"),
            ("drug_list", "Can view drug catalogue"),
            ("store_list", "Can view stores & stock"),

            # =========================
            # BILLING
            # =========================
            ("billing_dashboard", "Can view billing dashboard"),
            ("billing_today_invoices", "Can view today's invoices"),
            ("billing_cash_payments", "Can view cash payments"),
            ("billing_insurance_payments", "Can view insurance payments"),
            ("invoice_list", "Can view all invoices"),
            ("billing_report", "Can view billing reports"),
            ("invoice_detail", "Can view invoice detail"),

            # =========================
            # REPORTS (✅ NEW)
            # =========================
            ("patient_report", "Can view patient report"),
            ("opd_report", "Can view OPD report"),
            ("ipd_report", "Can view IPD report"),
            ("lab_report", "Can view laboratory report"),
            ("imaging_report", "Can view imaging report"),
            ("pharmacy_report", "Can view pharmacy report"),
            ("inventory_report", "Can view inventory report"),
            ("surgery_report", "Can view surgery report"),
            ("insurance_report", "Can view insurance/claims report"),

            # =========================
            # INSURANCE / CLAIMS
            # =========================
            ("insurance_provider_list", "Can view insurance providers"),
            ("claim_pending_list", "Can view pending claims"),
            ("claim_history_list", "Can view claims history"),
            

            # =========================
            # SETTINGS
            # =========================
            ("hospital_profile", "Can manage hospital profile"),
            ("department_list", "Can manage departments & services"),
            ("system_preferences", "Can manage system preferences"),
            ("about_developer", "Can view about developer"),
            
            # SMS
            # =========================
            ("sms_center", "Can access SMS center"),
            ("sms_send_manual", "Can send manual SMS"),
            ("sms_view_logs", "Can view SMS logs"),
        ]

    def __str__(self):
        return "SystemPermission"



class Staff(models.Model):
    class Gender(models.TextChoices):
        MALE = "M", "Male"
        FEMALE = "F", "Female"
        OTHER = "O", "Other"

    class EmploymentType(models.TextChoices):
        FULL_TIME = "FULL_TIME", "Full-time"
        PART_TIME = "PART_TIME", "Part-time"
        LOCUM = "LOCUM", "Locum / Session"
        CONTRACT = "CONTRACT", "Contract"

    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        INACTIVE = "INACTIVE", "Inactive"
        SUSPENDED = "SUSPENDED", "Suspended"

    # optional link to login user (can be null for staff without login)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staff_profile",
    )

    employee_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    other_names = models.CharField(max_length=100, blank=True)

    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20)

    gender = models.CharField(max_length=1, choices=Gender.choices)
    date_of_birth = models.DateField(null=True, blank=True)

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staff_members",
    )
    role = models.ForeignKey(
        Group,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staff_members",
        help_text="System permission role (Django Group)."
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    professional_reg_no = models.CharField(
        max_length=100,
        blank=True,
        help_text="e.g. medical council / professional registration number",
    )

    employment_type = models.CharField(
        max_length=20,
        choices=EmploymentType.choices,
        default=EmploymentType.FULL_TIME,
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
    )

    date_joined = models.DateField()
    date_left = models.DateField(null=True, blank=True)

    national_id = models.CharField(max_length=50, blank=True)
    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)

    emergency_contact_name = models.CharField(max_length=100, blank=True)
    emergency_contact_phone = models.CharField(max_length=20, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.full_name} ({self.employee_id})"

    @property
    def full_name(self):
        if self.other_names:
            return f"{self.first_name} {self.other_names} {self.last_name}"
        return f"{self.first_name} {self.last_name}"


def generate_patient_number():
    """
    Simple sequential patient number: PT-000001, PT-000002, ...
    """
    last = Patient.objects.order_by("-id").first()
    if not last or not last.patient_number:
        return "PT-000001"

    try:
        last_num = int(last.patient_number.split("-")[-1])
    except Exception:
        last_num = last.id or 0

    new_num = last_num + 1
    return f"PT-{new_num:06d}"

class Patient(models.Model):
    class Gender(models.TextChoices):
        MALE = "M", "Male"
        FEMALE = "F", "Female"
        OTHER = "O", "Other"

    class MaritalStatus(models.TextChoices):
        SINGLE = "SINGLE", "Single"
        MARRIED = "MARRIED", "Married"
        DIVORCED = "DIVORCED", "Divorced"
        WIDOWED = "WIDOWED", "Widowed"

    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        INACTIVE = "INACTIVE", "Inactive"
        DECEASED = "DECEASED", "Deceased"

    # >>> NEW: payer type ya patient (Cash / NHIF)
    class PayerType(models.TextChoices):
        CASH = "CASH", "Cash"
        NHIF = "NHIF", "NHIF"

    patient_number = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        help_text="System-generated patient number (MRN).",
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    other_names = models.CharField(max_length=150, blank=True)

    gender = models.CharField(max_length=1, choices=Gender.choices)
    date_of_birth = models.DateField(null=True, blank=True)
    marital_status = models.CharField(
        max_length=20,
        choices=MaritalStatus.choices,
        blank=True,
    )

    phone_number = models.CharField(max_length=30)
    alt_phone_number = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="Alternative phone",
    )
    email = models.EmailField(blank=True)
    national_id = models.CharField(
        max_length=50,
        blank=True,
        help_text="NIDA or national ID number",
    )

    occupation = models.CharField(max_length=100, blank=True)

    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    region = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, default="Tanzania")

    # >>> NEW: malipo ya msingi ya huyu mgonjwa (Cash / NHIF)
    payer_type = models.CharField(
        max_length=20,
        choices=PayerType.choices,
        default=PayerType.CASH,
        help_text="Default payer type for this patient (Cash/NHIF).",
    )
    nhif_number = models.CharField(max_length=50, blank=True)
    nhif_scheme = models.CharField(max_length=100, blank=True)

    # Next of kin / emergency contact
    next_of_kin_name = models.CharField(max_length=150, blank=True)
    next_of_kin_relationship = models.CharField(max_length=100, blank=True)
    next_of_kin_phone = models.CharField(max_length=30, blank=True)

    registration_date = models.DateTimeField(default=timezone.now)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
    )

    is_deleted = models.BooleanField(
        default=False,
        help_text="Soft delete flag – patient hidden from UI.",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["patient_number"]),
            models.Index(fields=["first_name", "last_name"]),
            models.Index(fields=["phone_number"]),
            # >>> NEW: kama unataka searching kwa payer_type iwe rahisi
            models.Index(fields=["payer_type"]),
        ]

    def __str__(self):
        return f"{self.full_name} ({self.patient_number})"

    @property
    def full_name(self):
        parts = [self.first_name, self.other_names, self.last_name]
        return " ".join(p for p in parts if p).strip()

    def save(self, *args, **kwargs):
        # Auto-generate patient_number if not set
        if not self.patient_number:
            self.patient_number = generate_patient_number()
        super().save(*args, **kwargs)
        


class Clinic(models.Model):
    name = models.CharField(max_length=150)
    code = models.SlugField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    
    # 🔹 HII NDIYO DEFAULT COST YA KUMUONA DAKTARI (CONSULTATION FEE)
    consultation_fee = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
        help_text="Default consultation fee for this clinic.",
    )

    def __str__(self):
        return self.name

from decimal import Decimal
from django.db import models
from django.utils.text import slugify
from django.db.models import Q, F

class ClinicField(models.Model):
    FIELD_TEXT = "TEXT"
    FIELD_TEXTAREA = "TEXTAREA"
    FIELD_INTEGER = "INTEGER"
    FIELD_DECIMAL = "DECIMAL"
    FIELD_DATE = "DATE"
    FIELD_SELECT = "SELECT"
    FIELD_CHECKBOX = "CHECKBOX"
    FIELD_MULTIPLE = "MULTIPLE"
    # ✅ Legacy (kwa code/records za zamani)
    FIELD_NUMBER = "NUMBER"

    FIELD_TYPES = [
        (FIELD_TEXT, "Short text"),
        (FIELD_TEXTAREA, "Long text"),
        (FIELD_INTEGER, "Integer number"),
        (FIELD_DECIMAL, "Decimal number"),
        (FIELD_DATE, "Date"),
        (FIELD_SELECT, "Single select"),
        (FIELD_MULTIPLE, "Multi select"),
        (FIELD_CHECKBOX, "Yes/No (checkbox)"),
    ]

    clinic = models.ForeignKey("Clinic", on_delete=models.CASCADE, related_name="fields")
    name = models.SlugField(max_length=100, help_text="Internal name e.g. blood_sugar_level")
    label = models.CharField(max_length=200, help_text="Label shown e.g. 'Blood Sugar (mmol/L)'")
    field_type = models.CharField(max_length=20, choices=FIELD_TYPES, default=FIELD_TEXT)
    required = models.BooleanField(default=False)
    help_text = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    show_in_summary = models.BooleanField(default=False)

    # ✅ Common UX
    placeholder = models.CharField(max_length=120, blank=True)
    default_value = models.CharField(max_length=255, blank=True)

    # ✅ TEXT settings
    text_max_length = models.PositiveIntegerField(null=True, blank=True)
    text_pattern = models.CharField(max_length=255, blank=True, help_text="Regex pattern (optional)")

    # ✅ TEXTAREA settings
    textarea_rows = models.PositiveIntegerField(null=True, blank=True)

    # ✅ NUMBER settings (for INTEGER/DECIMAL)
    min_value = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    max_value = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    step = models.DecimalField(max_digits=12, decimal_places=4, null=True, blank=True)
    unit = models.CharField(max_length=30, blank=True, help_text="e.g. mmHg, bpm, °C, mmol/L")

    # ✅ DATE settings
    min_date = models.DateField(null=True, blank=True)
    max_date = models.DateField(null=True, blank=True)

    # ✅ SELECT/MULTIPLE settings
    allow_other = models.BooleanField(default=False, help_text="Add an 'Other' option")
    other_label = models.CharField(max_length=50, blank=True)

    class Meta:
        unique_together = ("clinic", "name")
        ordering = ["clinic", "order", "id"]
        constraints = [
            models.CheckConstraint(
                check=(
                    Q(min_value__isnull=True) |
                    Q(max_value__isnull=True) |
                    Q(min_value__lte=F("max_value"))
                ),
                name="clinicfield_min_le_max",
            ),
        ]

    def __str__(self):
        return f"{self.clinic.name} - {self.label}"

    @property
    def needs_options(self) -> bool:
        return self.field_type in {self.FIELD_SELECT, self.FIELD_MULTIPLE}

    def clean(self):
        # kuhakikisha name ni slug safe
        if self.name:
            self.name = slugify(self.name).replace("-", "_")[:100]


class ClinicFieldOption(models.Model):
    field = models.ForeignKey(ClinicField, on_delete=models.CASCADE, related_name="options")
    label = models.CharField(max_length=150)
    value = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["field", "order", "id"]
        constraints = [
            models.UniqueConstraint(fields=["field", "value"], name="uniq_field_option_value")
        ]

    def save(self, *args, **kwargs):
        # ✅ ukiacha value tupu → tumia slug ya label
        if not self.value and self.label:
            self.value = slugify(self.label)[:100]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.field.label}: {self.label}"

class OutpatientVisit(models.Model):
    STATUS_CHOICES = [
        ("WAITING_TRIAGE", "Waiting for triage"),
        ("WAITING_CONSULT", "Waiting for consultation"),
        ("IN_CONSULT", "In consultation"),
        ("COMPLETED", "Completed"),
    ]

    # Mgonjwa
    patient = models.ForeignKey(
        "web.Patient",
        on_delete=models.PROTECT,
        related_name="visits",
    )

    # Clinic / OPD
    clinic = models.ForeignKey(
        Clinic,
        on_delete=models.PROTECT,
        related_name="visits",
    )

    # Queue / ticket number (Visit #)
    queue_number = models.CharField(
        max_length=20,
        blank=True,
        help_text="Queue / ticket number for this visit (optional).",
    )

    # Tarehe & muda wa kufika
    visit_date = models.DateField()
    arrival_time = models.TimeField(null=True, blank=True)

    # Maelezo ya kliniki
    chief_complaint = models.CharField(
        max_length=255,
        blank=True,
        help_text="Main reason for visit (chief complaint).",
    )

    # Muhtasari wa uchunguzi / diagnosis
    diagnosis_summary = models.TextField(
        blank=True,
        help_text="Brief diagnosis summary for this visit.",
    )

    # Maelezo mengine ya daktari
    clinical_notes = models.TextField(
        blank=True,
        help_text="Full clinical notes / assessment & plan.",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="WAITING_TRIAGE",
    )

    # Emergency?
    is_emergency = models.BooleanField(
        default=False,
        help_text="Mark if this is an emergency case.",
    )

    # Staff wanaohusika na visit hii
    triage_nurse = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="triaged_visits",
        help_text="Nurse who performed triage.",
    )
    doctor = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="consulted_visits",
        help_text="Attending doctor for this visit.",
    )

    # 🔴 NEW: flag ya kama mgonjwa ameruhusiwa kumuona daktari
    can_see_doctor = models.BooleanField(
        default=False,
        help_text="Set to true once consultation payment is cleared and patient can see the doctor.",
    )

    # VITALS
    height_cm = models.FloatField(
        null=True,
        blank=True,
        help_text="Height in centimeters.",
    )
    weight_kg = models.FloatField(
        null=True,
        blank=True,
        help_text="Weight in kilograms.",
    )
    temperature_c = models.FloatField(
        null=True,
        blank=True,
        help_text="Body temperature in °C.",
    )
    pulse_rate = models.FloatField(
        null=True,
        blank=True,
        help_text="Pulse / heart rate in bpm.",
    )
    respiratory_rate = models.FloatField(
        null=True,
        blank=True,
        help_text="Respiratory rate (breaths per minute).",
    )
    bp_systolic = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Systolic blood pressure (mmHg).",
    )
    bp_diastolic = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Diastolic blood pressure (mmHg).",
    )
    spo2 = models.FloatField(
        null=True,
        blank=True,
        help_text="Oxygen saturation SpO₂ in %. ",
    )
    rbs_mmol_l = models.FloatField(
        null=True,
        blank=True,
        help_text="Random blood sugar in mmol/L.",
    )

    # Meta info
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_visits",
    )

    class Meta:
        ordering = ["-visit_date", "-created_at"]

    def __str__(self):
        return f"{self.patient} - {self.clinic} {self.visit_date}"

    @property
    def is_cleared_for_doctor(self) -> bool:
        """
        True if this visit is allowed to proceed with consultation / orders.
        - Emergencies: always allowed
        - NHIF patients: always allowed
        - Others: depend on can_see_doctor flag (payment cleared)
        """
        if self.is_emergency:
            return True

        payer_type = getattr(self.patient, "payer_type", None)  # e.g. 'CASH', 'NHIF'
        if payer_type == "NHIF":
            return True

        return self.can_see_doctor
    
    class Meta:
        permissions = [
            ("triage_edit_visit", "Can edit triage/vitals"),
            ("triage_clear_visit", "Can clear triage/vitals"),
            ("clinical_edit_visit", "Can edit clinical notes/diagnosis"),
        ]
        
class OphthalmologyExam(models.Model):
    VA_CHOICES = [
        ("", "---------"),
        ("6/5", "6/5"),
        ("6/6", "6/6"),
        ("6/9", "6/9"),
        ("6/12", "6/12"),
        ("6/18", "6/18"),
        ("6/24", "6/24"),
        ("6/36", "6/36"),
        ("6/60", "6/60"),
        ("CF", "Counting Fingers"),
        ("HM", "Hand Movements"),
        ("PL", "Perception of Light"),
        ("NPL", "No Perception of Light"),
    ]

    IOP_METHOD_CHOICES = [
        ("", "---------"),
        ("NCT", "Non-contact tonometry"),
        ("APPLANATION", "Applanation"),
        ("PERKINS", "Perkins"),
        ("SCHIOTZ", "Schiotz"),
        ("OTHER", "Other"),
    ]

    EYELID_CHOICES = [
        ("", "---------"),
        ("NORMAL", "Normal"),
        ("BLEPHARITIS", "Blepharitis"),
        ("PTOSIS", "Ptosis"),
        ("ENTROPION", "Entropion"),
        ("ECTROPION", "Ectropion"),
        ("CHALAZION", "Chalazion"),
        ("STYE", "Stye"),
        ("OTHER", "Other"),
    ]

    CONJUNCTIVA_CHOICES = [
        ("", "---------"),
        ("NORMAL", "Normal"),
        ("INJECTED", "Injected"),
        ("ALLERGIC", "Allergic conjunctivitis"),
        ("PINGUECULA", "Pinguecula"),
        ("PTERYGIUM", "Pterygium"),
        ("SUBCONJ_HEM", "Subconjunctival hemorrhage"),
        ("DISCHARGE", "Discharge"),
        ("OTHER", "Other"),
    ]

    CORNEA_CHOICES = [
        ("", "---------"),
        ("CLEAR", "Clear"),
        ("SCAR", "Scar"),
        ("ULCER", "Ulcer"),
        ("EDEMA", "Edema"),
        ("KERATITIS", "Keratitis"),
        ("FB", "Foreign body"),
        ("OPACITY", "Opacity"),
        ("OTHER", "Other"),
    ]

    AC_CHOICES = [
        ("", "---------"),
        ("DQ", "Deep and quiet"),
        ("SHALLOW", "Shallow"),
        ("CELLS_FLARE", "Cells / flare"),
        ("HYPHEMA", "Hyphema"),
        ("HYPOPYON", "Hypopyon"),
        ("OTHER", "Other"),
    ]

    PUPIL_CHOICES = [
        ("", "---------"),
        ("RR", "Round and reactive"),
        ("SLUGGISH", "Sluggish"),
        ("FIXED", "Fixed"),
        ("IRREGULAR", "Irregular"),
        ("RAPD", "RAPD"),
        ("OTHER", "Other"),
    ]

    IRIS_CHOICES = [
        ("", "---------"),
        ("NORMAL", "Normal"),
        ("IRREGULAR", "Irregular"),
        ("ATROPHY", "Atrophy"),
        ("NVI", "Neovascularization"),
        ("COLOBOMA", "Coloboma"),
        ("OTHER", "Other"),
    ]

    LENS_CHOICES = [
        ("", "---------"),
        ("CLEAR", "Clear"),
        ("CAT_IMMATURE", "Cataract immature"),
        ("CAT_MATURE", "Cataract mature"),
        ("PSEUDOPHAKIA", "Pseudophakia"),
        ("APHAKIA", "Aphakia"),
        ("PCO", "Posterior capsular opacity"),
        ("OTHER", "Other"),
    ]

    VITREOUS_CHOICES = [
        ("", "---------"),
        ("CLEAR", "Clear"),
        ("FLOATERS", "Floaters"),
        ("HEMORRHAGE", "Hemorrhage"),
        ("INFLAMMATION", "Inflammation"),
        ("HAZE", "Haze"),
        ("OTHER", "Other"),
    ]

    FUNDUS_CHOICES = [
        ("", "---------"),
        ("NORMAL", "Normal"),
        ("DR", "Diabetic retinopathy"),
        ("HTR", "Hypertensive retinopathy"),
        ("MACULOPATHY", "Maculopathy"),
        ("RD", "Retinal detachment"),
        ("DISC_CUPPING", "Disc cupping"),
        ("OPTIC_ATROPHY", "Optic atrophy"),
        ("PAPILLEDEMA", "Papilledema"),
        ("OTHER", "Other"),
    ]

    MANAGEMENT_CHOICES = [
        ("", "---------"),
        ("MEDICAL", "Medical treatment"),
        ("REFRACTION", "Refraction / glasses"),
        ("MINOR_PROC", "Minor procedure"),
        ("SURGERY", "Surgery"),
        ("REVIEW", "Review"),
        ("REFER", "Refer"),
    ]

    visit = models.OneToOneField(
        "web.OutpatientVisit",
        on_delete=models.CASCADE,
        related_name="eye_exam",
    )

    # HISTORY
    history_present_illness = models.TextField(blank=True)
    ocular_history = models.TextField(blank=True)
    medical_history = models.TextField(blank=True)
    medication_history = models.TextField(blank=True)
    allergy_history = models.TextField(blank=True)
    family_history = models.TextField(blank=True)
    social_history = models.TextField(blank=True)

    # VISUAL ACUITY
    unaided_va_od = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    unaided_va_os = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    pinhole_va_od = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    pinhole_va_os = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    with_glasses_va_od = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    with_glasses_va_os = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    near_va_od = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    near_va_os = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)

    # REFRACTION
    auto_refraction_od = models.CharField(max_length=100, blank=True)
    auto_refraction_os = models.CharField(max_length=100, blank=True)

    subjective_sphere_od = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    subjective_sphere_os = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    subjective_cyl_od = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    subjective_cyl_os = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    subjective_axis_od = models.PositiveIntegerField(null=True, blank=True)
    subjective_axis_os = models.PositiveIntegerField(null=True, blank=True)
    add_power = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    best_corrected_va_od = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    best_corrected_va_os = models.CharField(max_length=20, choices=VA_CHOICES, blank=True)
    final_rx_notes = models.TextField(blank=True)

    # IOP
    iop_od = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    iop_os = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    iop_method = models.CharField(max_length=20, choices=IOP_METHOD_CHOICES, blank=True)

    # ANTERIOR SEGMENT OD
    eyelid_od = models.CharField(max_length=20, choices=EYELID_CHOICES, blank=True)
    conjunctiva_od = models.CharField(max_length=20, choices=CONJUNCTIVA_CHOICES, blank=True)
    cornea_od = models.CharField(max_length=20, choices=CORNEA_CHOICES, blank=True)
    ac_od = models.CharField(max_length=20, choices=AC_CHOICES, blank=True)
    pupil_od = models.CharField(max_length=20, choices=PUPIL_CHOICES, blank=True)
    iris_od = models.CharField(max_length=20, choices=IRIS_CHOICES, blank=True)
    lens_od = models.CharField(max_length=20, choices=LENS_CHOICES, blank=True)
    vitreous_od = models.CharField(max_length=20, choices=VITREOUS_CHOICES, blank=True)
    fundus_od = models.CharField(max_length=20, choices=FUNDUS_CHOICES, blank=True)

    # ANTERIOR SEGMENT OS
    eyelid_os = models.CharField(max_length=20, choices=EYELID_CHOICES, blank=True)
    conjunctiva_os = models.CharField(max_length=20, choices=CONJUNCTIVA_CHOICES, blank=True)
    cornea_os = models.CharField(max_length=20, choices=CORNEA_CHOICES, blank=True)
    ac_os = models.CharField(max_length=20, choices=AC_CHOICES, blank=True)
    pupil_os = models.CharField(max_length=20, choices=PUPIL_CHOICES, blank=True)
    iris_os = models.CharField(max_length=20, choices=IRIS_CHOICES, blank=True)
    lens_os = models.CharField(max_length=20, choices=LENS_CHOICES, blank=True)
    vitreous_os = models.CharField(max_length=20, choices=VITREOUS_CHOICES, blank=True)
    fundus_os = models.CharField(max_length=20, choices=FUNDUS_CHOICES, blank=True)

    # OPTIONAL NOTES
    slit_lamp_notes = models.TextField(blank=True)
    posterior_segment_notes = models.TextField(blank=True)

    # INVESTIGATIONS
    need_oct = models.BooleanField(default=False)
    need_b_scan = models.BooleanField(default=False)
    need_visual_field = models.BooleanField(default=False)
    need_fundus_photo = models.BooleanField(default=False)
    need_topography = models.BooleanField(default=False)
    need_pachymetry = models.BooleanField(default=False)
    need_blood_sugar = models.BooleanField(default=False)
    investigation_notes = models.TextField(blank=True)

    # DIAGNOSIS / PLAN
    primary_diagnosis = models.CharField(max_length=255, blank=True)
    secondary_diagnosis = models.CharField(max_length=255, blank=True)
    management_plan = models.CharField(max_length=20, choices=MANAGEMENT_CHOICES, blank=True)
    management_notes = models.TextField(blank=True)
    referred_to = models.CharField(max_length=255, blank=True)
    review_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Eye Exam - Visit #{self.visit_id}"

class VisitDynamicValue(models.Model):
    """
    Stores answers for dynamic clinic fields for a given visit.
    All data is stored as text; we interpret it according to field_type.
    For MULTIPLE we can store comma separated values.
    """

    visit = models.ForeignKey(
        OutpatientVisit,
        on_delete=models.CASCADE,
        related_name="dynamic_values",
    )
    field = models.ForeignKey(
        ClinicField,
        on_delete=models.CASCADE,
        related_name="visit_values",
    )
    value = models.TextField(blank=True)

    class Meta:
        unique_together = ("visit", "field")

    def __str__(self):
        return f"{self.visit} - {self.field.label}: {self.value}"

# -------------------------
# IPD / WARDS & BEDS
# -------------------------

class Ward(models.Model):
    # NEW: default deposit amount for admissions in this ward
    default_deposit_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
        help_text="Default admission deposit amount for this ward.",
    )
    
    TYPE_GENERAL = "GENERAL"
    TYPE_SURGICAL = "SURGICAL"
    TYPE_MEDICAL = "MEDICAL"
    TYPE_ICU = "ICU"
    TYPE_MATERNITY = "MATERNITY"
    TYPE_PAEDIATRIC = "PAEDIATRIC"
    TYPE_ISOLATION = "ISOLATION"

    WARD_TYPE_CHOICES = [
        (TYPE_GENERAL, "General"),
        (TYPE_SURGICAL, "Surgical"),
        (TYPE_MEDICAL, "Medical"),
        (TYPE_ICU, "ICU"),
        (TYPE_MATERNITY, "Maternity"),
        (TYPE_PAEDIATRIC, "Paediatric"),
        (TYPE_ISOLATION, "Isolation"),
    ]

    GENDER_MIXED = "MIXED"
    GENDER_MALE = "MALE"
    GENDER_FEMALE = "FEMALE"

    GENDER_CHOICES = [
        (GENDER_MIXED, "Mixed"),
        (GENDER_MALE, "Male only"),
        (GENDER_FEMALE, "Female only"),
    ]

    name = models.CharField(max_length=150)
    code = models.SlugField(
        max_length=50,
        unique=True,
        help_text="Short code, e.g. gen-ward-1",
    )
    ward_type = models.CharField(
        max_length=20,
        choices=WARD_TYPE_CHOICES,
        default=TYPE_GENERAL,
    )
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        default=GENDER_MIXED,
    )
    floor = models.CharField(max_length=50, blank=True)
    block = models.CharField(max_length=50, blank=True)
    capacity = models.PositiveIntegerField(
        default=0,
        help_text="Planned number of beds for this ward.",
    )
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    @property
    def total_beds(self):
        return self.beds.count()

    @property
    def occupied_beds(self):
        from .models import Bed  # kuepuka circular import wakati wa migrations
        return self.beds.filter(status=Bed.STATUS_OCCUPIED).count()

    @property
    def available_beds(self):
        from .models import Bed
        return self.beds.filter(status=Bed.STATUS_AVAILABLE).count()


class Bed(models.Model):
    STATUS_AVAILABLE = "AVAILABLE"
    STATUS_OCCUPIED = "OCCUPIED"
    STATUS_CLEANING = "CLEANING"
    STATUS_MAINTENANCE = "MAINTENANCE"
    STATUS_BLOCKED = "BLOCKED"

    STATUS_CHOICES = [
        (STATUS_AVAILABLE, "Available"),
        (STATUS_OCCUPIED, "Occupied"),
        (STATUS_CLEANING, "Cleaning"),
        (STATUS_MAINTENANCE, "Maintenance"),
        (STATUS_BLOCKED, "Blocked"),
    ]

    TYPE_GENERAL = "GENERAL"
    TYPE_PRIVATE = "PRIVATE"
    TYPE_ICU = "ICU"
    TYPE_NICU = "NICU"
    TYPE_MATERNITY = "MATERNITY"

    BED_TYPE_CHOICES = [
        (TYPE_GENERAL, "General"),
        (TYPE_PRIVATE, "Private"),
        (TYPE_ICU, "ICU"),
        (TYPE_NICU, "NICU"),
        (TYPE_MATERNITY, "Maternity"),
    ]

    ward = models.ForeignKey(
        Ward,
        on_delete=models.CASCADE,
        related_name="beds",
    )
    number = models.CharField(
        max_length=20,
        help_text="Internal number, e.g. 1, 2A, 12B",
    )
    label = models.CharField(
        max_length=50,
        blank=True,
        help_text="Optional display name, e.g. Bed 1A",
    )
    bed_type = models.CharField(
        max_length=20,
        choices=BED_TYPE_CHOICES,
        default=TYPE_GENERAL,
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_AVAILABLE,
    )
    is_active = models.BooleanField(default=True)
    notes = models.CharField(max_length=255, blank=True)

    class Meta:
        unique_together = ("ward", "number")
        ordering = ["ward", "number"]

    def __str__(self):
        return f"{self.ward.name} – {self.label or self.number}"
    
    @property
    def current_admission(self):
        """
        Admission ya sasa iliyo ADMITTED kwenye bed hii (kama ipo).
        """
        from .models import InpatientAdmission  # local import kuepuka circular

        return (
            InpatientAdmission.objects
            .filter(
                bed=self,
                status=InpatientAdmission.STATUS_ADMITTED,
            )
            .select_related("patient")
            .order_by("-admission_date", "-admission_time", "-pk")
            .first()
        )


# -------------------------
# IPD / INPATIENT ADMISSIONS
# -------------------------

class InpatientAdmission(models.Model):
    # ✅ NEW STATUS
    STATUS_REQUESTED = "REQUESTED"
    STATUS_ADMITTED = "ADMITTED"
    STATUS_DISCHARGED = "DISCHARGED"
    STATUS_TRANSFERRED = "TRANSFERRED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_REQUESTED, "Requested"),
        (STATUS_ADMITTED, "Admitted"),
        (STATUS_DISCHARGED, "Discharged"),
        (STATUS_TRANSFERRED, "Transferred"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    ADMISSION_TYPE_EMERGENCY = "EMERGENCY"
    ADMISSION_TYPE_ELECTIVE = "ELECTIVE"
    ADMISSION_TYPE_OPD = "OPD"
    ADMISSION_TYPE_OTHER = "OTHER"

    ADMISSION_TYPE_CHOICES = [
        (ADMISSION_TYPE_EMERGENCY, "Emergency"),
        (ADMISSION_TYPE_ELECTIVE, "Elective / Planned"),
        (ADMISSION_TYPE_OPD, "From OPD / Clinic"),
        (ADMISSION_TYPE_OTHER, "Other / Unknown"),
    ]

    # ✅ NEW LINK TO OPD VISIT (avoid duplicates)
    opd_visit = models.OneToOneField(
        "web.OutpatientVisit",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ipd_admission",
        help_text="OPD visit that created this admission request (optional).",
    )

    patient = models.ForeignKey(
        "web.Patient",
        on_delete=models.PROTECT,
        related_name="ipd_admissions",
    )
    ward = models.ForeignKey(
        "web.Ward",
        on_delete=models.PROTECT,
        related_name="ipd_admissions",
        null=True,
        blank=True,
    )
    bed = models.ForeignKey(
        "web.Bed",
        on_delete=models.PROTECT,
        related_name="ipd_admissions",
        null=True,
        blank=True,
        help_text="Bed assigned to this admission.",
    )

    admission_date = models.DateField(default=timezone.localdate)
    admission_time = models.TimeField(null=True, blank=True)

    admission_type = models.CharField(
        max_length=20,
        choices=ADMISSION_TYPE_CHOICES,
        default=ADMISSION_TYPE_OPD,
    )
    is_emergency = models.BooleanField(default=False)

    admission_reason = models.CharField(
        max_length=255,
        blank=True,
        help_text="Short reason for admission, e.g. 'Severe pneumonia'",
    )
    diagnosis_on_admission = models.TextField(blank=True)

    # ✅ default becomes REQUESTED
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_REQUESTED,
    )

    discharge_date = models.DateField(null=True, blank=True)
    discharge_time = models.TimeField(null=True, blank=True)
    discharge_notes = models.TextField(blank=True)

    attending_doctor = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ipd_attending_admissions",
    )
    primary_nurse = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ipd_primary_nurse_admissions",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_ipd_admissions",
    )

    class Meta:
        ordering = ["-admission_date", "-admission_time", "-pk"]

    def __str__(self):
        return f"{self.patient} – {self.ward.name if self.ward else '—'} ({self.get_status_display()})"

    @property
    def is_active(self):
        return self.status in [self.STATUS_REQUESTED, self.STATUS_ADMITTED]



# -------------------------
# LABORATORY MODELS
# -------------------------

class LabTest(models.Model):
    CATEGORY_HEMATOLOGY = "HEMATOLOGY"
    CATEGORY_BIOCHEMISTRY = "BIOCHEMISTRY"
    CATEGORY_MICROBIOLOGY = "MICROBIOLOGY"
    CATEGORY_SEROLOGY = "SEROLOGY"
    CATEGORY_IMAGING = "IMAGING"
    CATEGORY_OTHER = "OTHER"

    CATEGORY_CHOICES = [
        (CATEGORY_HEMATOLOGY, "Hematology"),
        (CATEGORY_BIOCHEMISTRY, "Biochemistry"),
        (CATEGORY_MICROBIOLOGY, "Microbiology"),
        (CATEGORY_SEROLOGY, "Serology / Immunology"),
        (CATEGORY_IMAGING, "Imaging / Radiology"),
        (CATEGORY_OTHER, "Other"),
    ]

    SAMPLE_BLOOD = "BLOOD"
    SAMPLE_URINE = "URINE"
    SAMPLE_STOOL = "STOOL"
    SAMPLE_SPUTUM = "SPUTUM"
    SAMPLE_CSF = "CSF"
    SAMPLE_OTHER = "OTHER"

    SAMPLE_CHOICES = [
        (SAMPLE_BLOOD, "Blood"),
        (SAMPLE_URINE, "Urine"),
        (SAMPLE_STOOL, "Stool"),
        (SAMPLE_SPUTUM, "Sputum"),
        (SAMPLE_CSF, "CSF"),
        (SAMPLE_OTHER, "Other"),
    ]

    code = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=200)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default=CATEGORY_OTHER,
        blank=True,
    )
    sample_type = models.CharField(
        max_length=20,
        choices=SAMPLE_CHOICES,
        default=SAMPLE_BLOOD,
        blank=True,
    )
    default_unit = models.CharField(max_length=50, blank=True)
    reference_range = models.CharField(max_length=120, blank=True)
    tat_minutes = models.PositiveIntegerField(
        default=60,
        help_text="Expected turnaround time in minutes.",
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text="Optional billing price.",
    )
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["category", "name"]

    def __str__(self):
        return f"{self.code} – {self.name}"


class LabOrder(models.Model):
    STATUS_PENDING = "PENDING"
    STATUS_IN_PROGRESS = "IN_PROGRESS"
    STATUS_COMPLETED = "COMPLETED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_IN_PROGRESS, "In progress"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    PRIORITY_ROUTINE = "ROUTINE"
    PRIORITY_URGENT = "URGENT"

    PRIORITY_CHOICES = [
        (PRIORITY_ROUTINE, "Routine"),
        (PRIORITY_URGENT, "Urgent / STAT"),
    ]

    patient = models.ForeignKey(
        "web.Patient",
        on_delete=models.PROTECT,
        related_name="lab_orders",
    )
    clinic = models.ForeignKey(
        Clinic,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="lab_orders",
    )
    visit = models.ForeignKey(
        "web.OutpatientVisit",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="lab_orders",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default=PRIORITY_ROUTINE,
    )

    provisional_diagnosis = models.CharField(
        max_length=255,
        blank=True,
    )
    clinical_notes = models.TextField(
        blank=True,
        help_text="Relevant clinical information for laboratory.",
    )

    ordering_clinician = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ordered_lab_orders",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_lab_orders",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Lab order #{self.pk} – {self.patient}"

    @property
    def is_completed(self):
        return self.status == self.STATUS_COMPLETED


class LabOrderItem(models.Model):
    STATUS_ORDERED = "ORDERED"
    STATUS_IN_PROGRESS = "IN_PROGRESS"
    STATUS_COMPLETED = "COMPLETED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_ORDERED, "Ordered"),
        (STATUS_IN_PROGRESS, "In progress"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    FLAG_NORMAL = "NORMAL"
    FLAG_HIGH = "HIGH"
    FLAG_LOW = "LOW"
    FLAG_CRITICAL = "CRITICAL"
    FLAG_OTHER = "OTHER"

    RESULT_FLAG_CHOICES = [
        (FLAG_NORMAL, "Normal"),
        (FLAG_HIGH, "High"),
        (FLAG_LOW, "Low"),
        (FLAG_CRITICAL, "Critical"),
        (FLAG_OTHER, "Other / abnormal"),
    ]

    order = models.ForeignKey(
        LabOrder,
        on_delete=models.CASCADE,
        related_name="items",
    )
    test = models.ForeignKey(
        LabTest,
        on_delete=models.PROTECT,
        related_name="order_items",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_ORDERED,
    )

    unit = models.CharField(max_length=50, blank=True)
    reference_range = models.CharField(max_length=120, blank=True)

    # Results
    result_value = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    result_text = models.TextField(
        blank=True,
        help_text="Optional free-text result description.",
    )
    result_flag = models.CharField(
        max_length=20,
        choices=RESULT_FLAG_CHOICES,
        blank=True,
    )

    result_date = models.DateTimeField(null=True, blank=True)

    performed_by = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="performed_lab_items",
    )
    remarks = models.TextField(blank=True)

    class Meta:
        ordering = ["order", "pk"]

    def __str__(self):
        return f"{self.order} – {self.test.code}"

# =========================
# PHARMACY / STORE MODELS
# =========================


class Store(models.Model):
    TYPE_MAIN = "MAIN"
    TYPE_PHARMACY = "PHARM"
    TYPE_WARD = "WARD"

    STORE_TYPE_CHOICES = [
        (TYPE_MAIN, "Main store"),
        (TYPE_PHARMACY, "Pharmacy"),
        (TYPE_WARD, "Ward store"),
    ]

    code = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=150)
    store_type = models.CharField(
        max_length=10,
        choices=STORE_TYPE_CHOICES,
        default=TYPE_PHARMACY,
    )
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["store_type", "name"]

    def __str__(self):
        return f"{self.name} ({self.get_store_type_display()})"


class Drug(models.Model):
    FORM_TABLET = "TAB"
    FORM_CAPSULE = "CAP"
    FORM_SYRUP = "SYR"
    FORM_INJECTION = "INJ"
    FORM_INHALER = "INH"
    FORM_TOPICAL = "TOP"
    FORM_OTHER = "OTHER"

    FORM_CHOICES = [
        (FORM_TABLET, "Tablet"),
        (FORM_CAPSULE, "Capsule"),
        (FORM_SYRUP, "Syrup"),
        (FORM_INJECTION, "Injection"),
        (FORM_INHALER, "Inhaler"),
        (FORM_TOPICAL, "Topical"),
        (FORM_OTHER, "Other"),
    ]

    ROUTE_PO = "PO"
    ROUTE_IV = "IV"
    ROUTE_IM = "IM"
    ROUTE_SC = "SC"
    ROUTE_PR = "PR"
    ROUTE_TOPICAL = "TOP"
    ROUTE_INHALATION = "INH"
    ROUTE_OTHER = "OTHER"

    ROUTE_CHOICES = [
        (ROUTE_PO, "Oral"),
        (ROUTE_IV, "IV"),
        (ROUTE_IM, "IM"),
        (ROUTE_SC, "SC"),
        (ROUTE_PR, "Per rectum"),
        (ROUTE_TOPICAL, "Topical"),
        (ROUTE_INHALATION, "Inhalation"),
        (ROUTE_OTHER, "Other"),
    ]

    code = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=255)
    generic_name = models.CharField(max_length=255, blank=True)
    strength = models.CharField(max_length=100, blank=True)  # e.g. 500 mg
    form = models.CharField(
        max_length=10,
        choices=FORM_CHOICES,
        default=FORM_TABLET,
    )
    route = models.CharField(
        max_length=10,
        choices=ROUTE_CHOICES,
        blank=True,
    )
    atc_code = models.CharField(max_length=20, blank=True)

    unit = models.CharField(
        max_length=50,
        default="tablet",
        help_text="Unit of issue, e.g. tablet, capsule, mL",
    )
    pack_size = models.PositiveIntegerField(
        default=1,
        help_text="Units per pack (e.g. 100 tablets per bottle)",
    )

    # ✅ NEW: selling price (billing uses this)
    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        help_text="Selling price per unit (used for pharmacy invoices).",
    )

    min_stock_level = models.PositiveIntegerField(default=0)
    max_stock_level = models.PositiveIntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=0)

    is_controlled = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} {self.strength} ({self.form})"



class StockBatch(models.Model):
    drug = models.ForeignKey(
        Drug,
        on_delete=models.PROTECT,
        related_name="batches",
    )
    store = models.ForeignKey(
        Store,
        on_delete=models.PROTECT,
        related_name="batches",
    )
    batch_no = models.CharField(max_length=50, blank=True)
    expiry_date = models.DateField(null=True, blank=True)
    quantity = models.PositiveIntegerField(default=0)
    unit_cost = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["expiry_date", "id"]

    def __str__(self):
        return f"{self.drug} - {self.batch_no or 'N/A'} ({self.store})"


class StockMovement(models.Model):
    MOVE_RECEIPT = "RECEIPT"
    MOVE_DISPENSE = "DISPENSE"
    MOVE_ADJUSTMENT = "ADJUSTMENT"
    MOVE_TRANSFER_IN = "TRANSFER_IN"
    MOVE_TRANSFER_OUT = "TRANSFER_OUT"
    MOVE_RETURN = "RETURN"

    MOVEMENT_TYPE_CHOICES = [
        (MOVE_RECEIPT, "Receipt"),
        (MOVE_DISPENSE, "Dispense to patient"),
        (MOVE_ADJUSTMENT, "Adjustment"),
        (MOVE_TRANSFER_IN, "Transfer in"),
        (MOVE_TRANSFER_OUT, "Transfer out"),
        (MOVE_RETURN, "Return"),
    ]

    drug = models.ForeignKey(
        Drug,
        on_delete=models.PROTECT,
        related_name="movements",
    )
    store = models.ForeignKey(
        Store,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="movements",
    )
    batch = models.ForeignKey(
        StockBatch,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="movements",
    )
    movement_type = models.CharField(
        max_length=20,
        choices=MOVEMENT_TYPE_CHOICES,
    )
    quantity = models.IntegerField(
        help_text="Positive for IN, negative for OUT.",
    )
    reference = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional reference (invoice no, prescription no, etc.)",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="stock_movements",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.movement_type} {self.quantity} {self.drug} ({self.store})"


# =========================
#  PHARMACY / PRESCRIPTIONS
# =========================

class PrescriptionItem(models.Model):
    STATUS_PENDING = "PENDING"
    STATUS_PARTIAL = "PARTIAL"
    STATUS_DISPENSED = "DISPENSED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_PARTIAL, "Partially dispensed"),
        (STATUS_DISPENSED, "Dispensed"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    prescription = models.ForeignKey(
        "web.Prescription",
        on_delete=models.CASCADE,
        related_name="items",
    )
    drug = models.ForeignKey("web.Drug", on_delete=models.PROTECT)
    dose = models.CharField(max_length=100)
    frequency = models.CharField(max_length=100)
    route = models.CharField(max_length=20, blank=True)
    duration_days = models.PositiveIntegerField(null=True, blank=True)

    quantity_prescribed = models.DecimalField(max_digits=10, decimal_places=2)
    quantity_dispensed = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )
    instructions = models.CharField(max_length=255, blank=True)

    # -------------- MUHIMU: auto status --------------
    def auto_set_status(self):
        """
        Hii inahesabu status ya item kutoka kwenye quantities.
        Ikiwa status ni CANCELLED hatuigusi.
        """
        if self.status == self.STATUS_CANCELLED:
            return

        prescribed = self.quantity_prescribed or 0
        dispensed = self.quantity_dispensed or 0

        if dispensed <= 0:
            self.status = self.STATUS_PENDING
        elif dispensed >= prescribed:
            # clamp ili isizidi
            self.quantity_dispensed = prescribed
            self.status = self.STATUS_DISPENSED
        else:
            self.status = self.STATUS_PARTIAL


class Prescription(models.Model):
    # PRIORITY CONSTANTS
    PRIORITY_ROUTINE = "ROUTINE"
    PRIORITY_URGENT = "URGENT"
    PRIORITY_CHOICES = [
        (PRIORITY_ROUTINE, "Routine"),
        (PRIORITY_URGENT, "Urgent / STAT"),
    ]

    # STATUS CONSTANTS
    STATUS_PENDING = "PENDING"
    STATUS_PARTIAL = "PARTIAL"
    STATUS_DISPENSED = "DISPENSED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_PARTIAL, "Partially dispensed"),
        (STATUS_DISPENSED, "Dispensed"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    patient = models.ForeignKey("web.Patient", on_delete=models.PROTECT)
    clinic = models.ForeignKey(
        "web.Clinic",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )
    visit = models.ForeignKey(
        "web.OutpatientVisit",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default=PRIORITY_ROUTINE,
    )
    indication = models.CharField(max_length=255, blank=True)
    notes = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def recalc_status_from_items(self, commit=True):
        items = list(self.items.all())
        if not items:
            self.status = self.STATUS_CANCELLED
        else:
            all_cancelled = all(i.status == PrescriptionItem.STATUS_CANCELLED for i in items)
            all_dispensed = all(i.status == PrescriptionItem.STATUS_DISPENSED for i in items)
            any_dispensed_or_partial = any(
                i.status in (PrescriptionItem.STATUS_PARTIAL, PrescriptionItem.STATUS_DISPENSED)
                for i in items
            )

            if all_cancelled:
                self.status = self.STATUS_CANCELLED
            elif all_dispensed:
                self.status = self.STATUS_DISPENSED
            elif any_dispensed_or_partial:
                self.status = self.STATUS_PARTIAL
            else:
                self.status = self.STATUS_PENDING

        if commit:
            self.save(update_fields=["status"])
    class Meta:
        permissions = [
            ("dispense_prescription", "Can dispense prescription"),
        ]


class ImagingTest(models.Model):
    MODALITY_XRAY = "XRAY"
    MODALITY_US = "US"
    MODALITY_CT = "CT"
    MODALITY_MRI = "MRI"
    MODALITY_OTHER = "OTHER"

    MODALITY_CHOICES = [
        (MODALITY_XRAY, "X-Ray"),
        (MODALITY_US, "Ultrasound"),
        (MODALITY_CT, "CT"),
        (MODALITY_MRI, "MRI"),
        (MODALITY_OTHER, "Other"),
    ]

    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)
    modality = models.CharField(max_length=10, choices=MODALITY_CHOICES)
    body_part = models.CharField(max_length=100, blank=True)

    # ✅ BILLING PRICE
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
        help_text="Billing price for this imaging test.",
    )

    default_duration_minutes = models.PositiveIntegerField(default=15)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["modality", "name"]

    def __str__(self):
        return f"{self.code} – {self.name}"


class ImagingOrder(models.Model):
    PRIORITY_ROUTINE = "ROUTINE"
    PRIORITY_URGENT = "URGENT"

    PRIORITY_CHOICES = [
        (PRIORITY_ROUTINE, "Routine"),
        (PRIORITY_URGENT, "Urgent / STAT"),
    ]

    STATUS_PENDING = "PENDING"
    STATUS_SCHEDULED = "SCHEDULED"
    STATUS_IN_PROGRESS = "IN_PROGRESS"
    STATUS_REPORTED = "REPORTED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_SCHEDULED, "Scheduled"),
        (STATUS_IN_PROGRESS, "In progress"),
        (STATUS_REPORTED, "Reported"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    patient = models.ForeignKey(
        "web.Patient",
        on_delete=models.PROTECT,
        related_name="imaging_orders",
    )
    clinic = models.ForeignKey(
        "web.Clinic",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )
    visit = models.ForeignKey(
        "web.OutpatientVisit",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="imaging_orders",
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default=PRIORITY_ROUTINE,
    )
    clinical_indication = models.CharField(
        max_length=255,
        blank=True,
        help_text="Why are we ordering this exam?",
    )
    notes_to_radiology = models.TextField(
        blank=True,
        help_text="Extra info to imaging/radiologist.",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )

    scheduled_datetime = models.DateTimeField(null=True, blank=True)
    performed_datetime = models.DateTimeField(null=True, blank=True)
    reported_datetime = models.DateTimeField(null=True, blank=True)

    ordered_by = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="imaging_orders",
    )
    reported_by = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="imaging_reports",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"ImagingOrder #{self.pk} – {self.patient}"

    def recalc_status_from_items(self, commit=True):
        """
        Rekebisha status ya order kulingana na items.
        """
        items = list(self.items.all())
        if not items:
            self.status = self.STATUS_CANCELLED
        else:
            all_cancelled = all(
                i.status == ImagingOrderItem.STATUS_CANCELLED for i in items
            )
            any_completed = any(
                i.status == ImagingOrderItem.STATUS_COMPLETED for i in items
            )
            any_pending = any(
                i.status == ImagingOrderItem.STATUS_PENDING for i in items
            )

            if all_cancelled:
                self.status = self.STATUS_CANCELLED
            elif any_completed and not any_pending:
                self.status = self.STATUS_REPORTED
            elif any_completed and any_pending:
                self.status = self.STATUS_IN_PROGRESS
            else:
                self.status = self.STATUS_PENDING

        if commit:
            self.save(update_fields=["status"])
            
    class Meta:
        permissions = [
            ("enter_imaging_report", "Can enter/update imaging report"),
        ]


class ImagingOrderItem(models.Model):
    SIDE_NA = "NA"
    SIDE_LEFT = "LEFT"
    SIDE_RIGHT = "RIGHT"
    SIDE_BOTH = "BOTH"

    SIDE_CHOICES = [
        (SIDE_NA, "N/A"),
        (SIDE_LEFT, "Left"),
        (SIDE_RIGHT, "Right"),
        (SIDE_BOTH, "Bilateral"),
    ]

    STATUS_PENDING = "PENDING"
    STATUS_COMPLETED = "COMPLETED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    order = models.ForeignKey(
        ImagingOrder,
        on_delete=models.CASCADE,
        related_name="items",
    )
    test = models.ForeignKey(
        ImagingTest,
        on_delete=models.PROTECT,
        related_name="order_items",
    )
    body_side = models.CharField(
        max_length=10,
        choices=SIDE_CHOICES,
        default=SIDE_NA,
    )
    additional_details = models.CharField(
        max_length=255,
        blank=True,
        help_text="e.g. 'rule out fracture', 'follow up lesion'...",
    )

    # Report fields
    findings = models.TextField(blank=True)
    impression = models.TextField(blank=True)
    recommendations = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )

    performed_by = models.ForeignKey(
        "web.Staff",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="imaging_items_performed",
    )
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.order} – {self.test.code}"

    def has_report(self):
        return bool(self.findings or self.impression or self.recommendations)



# end user table -------------
# Create your models here.
class Contact(models.Model):
    Full_Name = models.CharField(max_length=100, null=True)
    Email = models.EmailField(max_length=200, null=True)
    Phone = models.CharField(max_length=100, null=True)
    Message = models.CharField(max_length=100, null=True)
    date_created = models.DateTimeField(auto_now_add=True, null=True)

class BillingInvoice(models.Model):
    STATUS_UNPAID = "UNPAID"
    STATUS_PARTIAL = "PARTIAL"
    STATUS_PAID = "PAID"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_UNPAID, "Unpaid"),
        (STATUS_PARTIAL, "Partially paid"),
        (STATUS_PAID, "Paid"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    SOURCE_OPD = "OPD"
    SOURCE_IPD = "IPD"
    SOURCE_ADMISSION_DEPOSIT = "IPD_DEP"   # 🔴 NEW
    SOURCE_LAB = "LAB"
    SOURCE_IMAGING = "IMG"
    SOURCE_PHARMACY = "PHARM"
    SOURCE_OTHER = "OTHER"

    SOURCE_CHOICES = [
        (SOURCE_OPD, "Outpatient visit"),
        (SOURCE_IPD, "Inpatient / ward"),
        (SOURCE_LAB, "Laboratory"),
        (SOURCE_IMAGING, "Imaging"),
        (SOURCE_PHARMACY, "Pharmacy"),
        (SOURCE_OTHER, "Other"),
    ]

    PAYER_CASH = "CASH"
    PAYER_NHIF = "NHIF"

    PAYER_CHOICES = [
        (PAYER_CASH, "Cash"),
        (PAYER_NHIF, "NHIF"),
    ]

    patient = models.ForeignKey(
        "web.Patient",
        on_delete=models.PROTECT,
        related_name="invoices",
    )

    # Optional links to clinical objects
    opd_visit = models.ForeignKey(
        "web.OutpatientVisit",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    admission = models.ForeignKey(
        "web.InpatientAdmission",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    lab_order = models.ForeignKey(
        "web.LabOrder",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    imaging_order = models.ForeignKey(
        "web.ImagingOrder",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    prescription = models.ForeignKey(
        "web.Prescription",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )

    source = models.CharField(
        max_length=10,
        choices=SOURCE_CHOICES,
        default=SOURCE_OTHER,
    )

    payer_type = models.CharField(
        max_length=10,
        choices=PAYER_CHOICES,
        default=PAYER_CASH,
    )
    nhif_number = models.CharField(
        max_length=50,
        blank=True,
        help_text="NHIF card number, if applicable.",
    )

    invoice_number = models.CharField(
        max_length=50,
        unique=True,
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_UNPAID,
    )

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    discount_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    amount_paid = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        "web.Staff",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="created_invoices",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Invoice #{self.id} - {self.patient}"

    # ---------- TOTALS & STATUS ----------

    def generate_number(self):
        if not self.invoice_number:
            self.invoice_number = f"INV-{self.id:06d}"

    def recalc_totals(self, commit=True):
        """
        Recalculate invoice totals & status, and kama imefungwa na OPD visit,
        update visit.can_see_doctor (for ALL payer types) pale invoice ikisha-lipwa.
        """
        # Subtotal from items
        subtotal = (
            self.items.aggregate(total=Sum("line_total"))["total"]
            or Decimal("0.00")
        )
        self.subtotal = subtotal
        self.total_amount = subtotal - (self.discount_amount or Decimal("0.00"))

        # Paid amount (only non-void payments)
        paid = (
            self.payments
            .filter(is_void=False)
            .aggregate(total=Sum("amount"))["total"]
            or Decimal("0.00")
        )
        self.amount_paid = paid
        self.balance = (self.total_amount or Decimal("0.00")) - paid

        # Status – sawa kwa CASH na NHIF (hakuna auto-PAID)
        if self.total_amount <= 0:
            self.status = self.STATUS_CANCELLED
        elif self.balance <= 0:
            self.status = self.STATUS_PAID
        elif paid > 0:
            self.status = self.STATUS_PARTIAL
        else:
            self.status = self.STATUS_UNPAID

        # Auto-update OutpatientVisit.can_see_doctor kama ipo
        if self.opd_visit_id:
            visit = self.opd_visit
            if hasattr(visit, "can_see_doctor"):
                new_flag = (self.status == self.STATUS_PAID)
                if visit.can_see_doctor != new_flag:
                    visit.can_see_doctor = new_flag
                    visit.save(update_fields=["can_see_doctor", "updated_at"])

        if commit:
            self.save()

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if not self.invoice_number:
            self.generate_number()
            super().save(update_fields=["invoice_number"])

    # ---------- HELPERS FOR DIFFERENT AREAS ----------

    @classmethod
    def create_for_opd_visit(cls, visit, created_by=None,
                             amount=Decimal("0.00"), payer_type=None):
        """
        Create OPD consultation invoice for a visit.
        Payer type defaults to patient's payer_type (eg. CASH / NHIF).
        """
        effective_payer = (
            payer_type
            or getattr(visit.patient, "payer_type", None)
            or cls.PAYER_CASH
        )

        invoice = cls.objects.create(
            patient=visit.patient,
            opd_visit=visit,
            source=cls.SOURCE_OPD,
            payer_type=effective_payer,
            created_by=getattr(created_by, "staff", None),
        )
        BillingInvoiceItem.objects.create(
            invoice=invoice,
            service_type=BillingInvoiceItem.SERVICE_OPD_CONSULT,
            description=f"OPD consultation – {visit.clinic.name}",
            quantity=Decimal("1.00"),
            unit_price=amount,
        )
        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_lab_order(cls, order, created_by=None, payer_type=None):
        """
        Invoice ya LabOrder (order.items -> tests).
        """
        effective_payer = (
            payer_type
            or getattr(order.patient, "payer_type", None)
            or cls.PAYER_CASH
        )

        invoice = cls.objects.create(
            patient=order.patient,
            lab_order=order,
            source=cls.SOURCE_LAB,
            payer_type=effective_payer,
            created_by=getattr(created_by, "staff", None),
        )

        for item in order.items.select_related("test"):
            # ✅ FIX: kwenye LabTest yako field ni "price"
            price = getattr(item.test, "price", Decimal("0.00"))
            BillingInvoiceItem.objects.create(
                invoice=invoice,
                service_type=BillingInvoiceItem.SERVICE_LAB,
                description=f"Lab test – {item.test.name}",
                quantity=Decimal("1.00"),
                unit_price=price,
                related_code=item.test.code,
            )

        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_imaging_order(cls, order, created_by=None, payer_type=None):
        """
        Invoice ya ImagingOrder (order.items -> imaging tests).
        """
        invoice = cls.objects.create(
            patient=order.patient,
            imaging_order=order,
            source=cls.SOURCE_IMAGING,
            payer_type=payer_type or cls.PAYER_CASH,
            created_by=getattr(created_by, "staff", None),
        )

        for item in order.items.select_related("test"):
            # ✅ prefer test.price, fallback default_price if your old field exists
            price = getattr(item.test, "price", None)
            if price is None:
                price = getattr(item.test, "default_price", Decimal("0.00"))

            BillingInvoiceItem.objects.create(
                invoice=invoice,
                service_type=BillingInvoiceItem.SERVICE_IMAGING,
                description=f"Imaging – {item.test.name}",
                quantity=Decimal("1.00"),
                unit_price=price or Decimal("0.00"),
                related_code=item.test.code,
            )

        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_prescription(cls, prescription, created_by=None, payer_type=None):
        """
        Invoice ya pharmacy based on prescription items
        (quantity_prescribed * drug.price).
        """
        effective_payer = (
            payer_type
            or getattr(prescription.patient, "payer_type", None)
            or cls.PAYER_CASH
        )

        invoice = cls.objects.create(
            patient=prescription.patient,
            prescription=prescription,
            source=cls.SOURCE_PHARMACY,
            payer_type=effective_payer,
            created_by=getattr(created_by, "staff", None),
        )

        for item in prescription.items.select_related("drug"):
            qty = item.quantity_prescribed or Decimal("0.00")

            # ✅ HAPA NDO FIX: tumia price (selling price) ya drug
            price = getattr(item.drug, "price", None)
            if price is None:
                # fallback kama bado una field ya zamani (optional)
                price = getattr(item.drug, "default_price", Decimal("0.00"))

            BillingInvoiceItem.objects.create(
                invoice=invoice,
                service_type=BillingInvoiceItem.SERVICE_PHARMACY,
                description=f"Drug – {item.drug.name}",
                quantity=qty,
                unit_price=price or Decimal("0.00"),
                related_code=item.drug.code,
            )

        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_admission_deposit(cls, admission, created_by=None,
                                     amount=Decimal("0.00"), payer_type=None):
        """
        Invoice ya deposit ya IPD admission (unaweza kuchukua amount
        kutoka ward au admission config).
        """
        invoice = cls.objects.create(
            patient=admission.patient,
            admission=admission,
            source=cls.SOURCE_IPD,
            payer_type=payer_type or cls.PAYER_CASH,
            created_by=getattr(created_by, "staff", None),
        )
        BillingInvoiceItem.objects.create(
            invoice=invoice,
            service_type=BillingInvoiceItem.SERVICE_IPD_ADMISSION,
            description=f"Admission deposit – Ward {admission.ward.name}",
            quantity=Decimal("1.00"),
            unit_price=amount,
        )
        invoice.recalc_totals()
        return invoice



class BillingInvoiceItem(models.Model):
    SERVICE_OPD_CONSULT = "OPD_CONSULT"
    SERVICE_IPD_ADMISSION = "IPD_ADMISSION"
    SERVICE_LAB = "LAB"
    SERVICE_IMAGING = "IMAGING"
    SERVICE_PHARMACY = "PHARMACY"
    SERVICE_OTHER = "OTHER"

    SERVICE_CHOICES = [
        (SERVICE_OPD_CONSULT, "OPD consultation"),
        (SERVICE_IPD_ADMISSION, "IPD / Ward"),
        (SERVICE_LAB, "Laboratory"),
        (SERVICE_IMAGING, "Imaging"),
        (SERVICE_PHARMACY, "Pharmacy"),
        (SERVICE_OTHER, "Other"),
    ]

    invoice = models.ForeignKey(
        BillingInvoice,
        on_delete=models.CASCADE,
        related_name="items",
    )
    service_type = models.CharField(
        max_length=20,
        choices=SERVICE_CHOICES,
        default=SERVICE_OTHER,
    )
    description = models.CharField(max_length=255)

    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("1.00"))
    unit_price = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    line_total = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))

    related_code = models.CharField(
        max_length=100,
        blank=True,
        help_text="Code ya test / dawa / service kama ipo.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["invoice_id", "id"]

    def __str__(self):
        return f"{self.description} ({self.quantity} x {self.unit_price})"

    def save(self, *args, **kwargs):
        self.line_total = (self.quantity or Decimal("0.00")) * (self.unit_price or Decimal("0.00"))
        super().save(*args, **kwargs)


from decimal import Decimal

from django.db import models
from django.db.models import Sum
from django.utils import timezone


class BillingInvoice(models.Model):
    STATUS_UNPAID = "UNPAID"
    STATUS_PARTIAL = "PARTIAL"
    STATUS_PAID = "PAID"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_UNPAID, "Unpaid"),
        (STATUS_PARTIAL, "Partially paid"),
        (STATUS_PAID, "Paid"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    SOURCE_OPD = "OPD"
    SOURCE_IPD = "IPD"
    SOURCE_ADMISSION_DEPOSIT = "IPD_DEP"   # deposit ya IPD admission
    SOURCE_LAB = "LAB"
    SOURCE_IMAGING = "IMG"
    SOURCE_PHARMACY = "PHARM"
    SOURCE_SURGERY = "SURG"
    SOURCE_OTHER = "OTHER"

    SOURCE_CHOICES = [
        (SOURCE_OPD, "Outpatient visit"),
        (SOURCE_IPD, "Inpatient / ward"),
        (SOURCE_ADMISSION_DEPOSIT, "Admission deposit"),
        (SOURCE_LAB, "Laboratory"),
        (SOURCE_IMAGING, "Imaging"),
        (SOURCE_PHARMACY, "Pharmacy"),
        (SOURCE_SURGERY, "Surgery / Theatre"),
        (SOURCE_OTHER, "Other"),
    ]

    PAYER_CASH = "CASH"
    PAYER_NHIF = "NHIF"

    PAYER_CHOICES = [
        (PAYER_CASH, "Cash"),
        (PAYER_NHIF, "NHIF"),
    ]

    patient = models.ForeignKey(
        "web.Patient",
        on_delete=models.PROTECT,
        related_name="invoices",
    )

    # Optional links to clinical objects
    opd_visit = models.ForeignKey(
        "web.OutpatientVisit",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    admission = models.ForeignKey(
        "web.InpatientAdmission",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    lab_order = models.ForeignKey(
        "web.LabOrder",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    imaging_order = models.ForeignKey(
        "web.ImagingOrder",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    prescription = models.ForeignKey(
        "web.Prescription",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )
    surgery_order = models.ForeignKey(
        "web.SurgeryOrder",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="billing_invoices",
    )

    source = models.CharField(
        max_length=10,
        choices=SOURCE_CHOICES,
        default=SOURCE_OTHER,
    )

    payer_type = models.CharField(
        max_length=10,
        choices=PAYER_CHOICES,
        default=PAYER_CASH,
    )
    nhif_number = models.CharField(
        max_length=50,
        blank=True,
        help_text="NHIF card number, if applicable.",
    )

    invoice_number = models.CharField(
        max_length=50,
        unique=True,
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_UNPAID,
    )

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    discount_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    amount_paid = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        "web.Staff",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="created_invoices",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Invoice #{self.id} - {self.patient}"

    # ---------- TOTALS & STATUS ----------

    def generate_number(self):
        if not self.invoice_number:
            self.invoice_number = f"INV-{self.id:06d}"

    def recalc_totals(self, commit=True):
        """
        Recalculate invoice totals & status, na kama imefungwa na OPD visit,
        update visit.can_see_doctor (for ALL payer types) pale invoice ikisha-lipwa.
        """
        # Subtotal from items
        subtotal = (
            self.items.aggregate(total=Sum("line_total"))["total"]
            or Decimal("0.00")
        )
        self.subtotal = subtotal
        self.total_amount = subtotal - (self.discount_amount or Decimal("0.00"))

        # Paid amount (only non-void payments)
        paid = (
            self.payments
            .filter(is_void=False)
            .aggregate(total=Sum("amount"))["total"]
            or Decimal("0.00")
        )
        self.amount_paid = paid
        self.balance = (self.total_amount or Decimal("0.00")) - paid

        # Status – sawa kwa CASH na NHIF
        if self.total_amount <= 0:
            self.status = self.STATUS_CANCELLED
        elif self.balance <= 0:
            self.status = self.STATUS_PAID
        elif paid > 0:
            self.status = self.STATUS_PARTIAL
        else:
            self.status = self.STATUS_UNPAID

        # Auto-update OutpatientVisit.can_see_doctor kama ipo
        if self.opd_visit_id:
            visit = self.opd_visit
            if hasattr(visit, "can_see_doctor"):
                new_flag = (self.status == self.STATUS_PAID)
                if visit.can_see_doctor != new_flag:
                    visit.can_see_doctor = new_flag
                    visit.save(update_fields=["can_see_doctor", "updated_at"])

        if commit:
            self.save()

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if not self.invoice_number:
            self.generate_number()
            super().save(update_fields=["invoice_number"])

    # ---------- HELPERS FOR DIFFERENT AREAS ----------

    @classmethod
    def create_for_opd_visit(cls, visit, created_by=None,
                             amount=Decimal("0.00"), payer_type=None):
        """
        Create OPD consultation invoice for a visit.
        Payer type defaults to patient's payer_type (eg. CASH / NHIF).
        """
        effective_payer = (
            payer_type
            or getattr(visit.patient, "payer_type", None)
            or cls.PAYER_CASH
        )

        invoice = cls.objects.create(
            patient=visit.patient,
            opd_visit=visit,
            source=cls.SOURCE_OPD,
            payer_type=effective_payer,
            created_by=getattr(created_by, "staff", None),
        )
        BillingInvoiceItem.objects.create(
            invoice=invoice,
            service_type=BillingInvoiceItem.SERVICE_OPD_CONSULT,
            description=f"OPD consultation – {visit.clinic.name}",
            quantity=Decimal("1.00"),
            unit_price=amount,
        )
        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_lab_order(cls, order, created_by=None, payer_type=None):
        """
        Invoice ya LabOrder (order.items -> tests).
        """
        effective_payer = (
            payer_type
            or getattr(order.patient, "payer_type", None)
            or cls.PAYER_CASH
        )

        invoice = cls.objects.create(
            patient=order.patient,
            lab_order=order,
            source=cls.SOURCE_LAB,
            payer_type=effective_payer,
            created_by=getattr(created_by, "staff", None),
        )

        for item in order.items.select_related("test"):
            price = getattr(item.test, "price", Decimal("0.00"))
            BillingInvoiceItem.objects.create(
                invoice=invoice,
                service_type=BillingInvoiceItem.SERVICE_LAB,
                description=f"Lab test – {item.test.name}",
                quantity=Decimal("1.00"),
                unit_price=price,
                related_code=item.test.code,
            )

        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_imaging_order(cls, order, created_by=None, payer_type=None):
        """
        Invoice ya ImagingOrder (order.items -> imaging tests).
        """
        invoice = cls.objects.create(
            patient=order.patient,
            imaging_order=order,
            source=cls.SOURCE_IMAGING,
            payer_type=payer_type or cls.PAYER_CASH,
            created_by=getattr(created_by, "staff", None),
        )

        for item in order.items.select_related("test"):
            price = getattr(item.test, "price", None)
            if price is None:
                price = getattr(item.test, "default_price", Decimal("0.00"))

            BillingInvoiceItem.objects.create(
                invoice=invoice,
                service_type=BillingInvoiceItem.SERVICE_IMAGING,
                description=f"Imaging – {item.test.name}",
                quantity=Decimal("1.00"),
                unit_price=price or Decimal("0.00"),
                related_code=item.test.code,
            )

        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_prescription(cls, prescription, created_by=None, payer_type=None):
        """
        Invoice ya pharmacy based on prescription items
        (quantity_prescribed * drug.price).
        """
        effective_payer = (
            payer_type
            or getattr(prescription.patient, "payer_type", None)
            or cls.PAYER_CASH
        )

        invoice = cls.objects.create(
            patient=prescription.patient,
            prescription=prescription,
            source=cls.SOURCE_PHARMACY,
            payer_type=effective_payer,
            created_by=getattr(created_by, "staff", None),
        )

        for item in prescription.items.select_related("drug"):
            qty = item.quantity_prescribed or Decimal("0.00")

            price = getattr(item.drug, "price", None)
            if price is None:
                price = getattr(item.drug, "default_price", Decimal("0.00"))

            BillingInvoiceItem.objects.create(
                invoice=invoice,
                service_type=BillingInvoiceItem.SERVICE_PHARMACY,
                description=f"Drug – {item.drug.name}",
                quantity=qty,
                unit_price=price or Decimal("0.00"),
                related_code=item.drug.code,
            )

        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_admission_deposit(cls, admission, created_by=None,
                                     amount=Decimal("0.00"), payer_type=None):
        """
        Invoice ya deposit ya IPD admission.
        """
        invoice = cls.objects.create(
            patient=admission.patient,
            admission=admission,
            source=cls.SOURCE_ADMISSION_DEPOSIT,
            payer_type=payer_type or cls.PAYER_CASH,
            created_by=getattr(created_by, "staff", None),
        )
        BillingInvoiceItem.objects.create(
            invoice=invoice,
            service_type=BillingInvoiceItem.SERVICE_IPD_ADMISSION,
            description=f"Admission deposit – Ward {admission.ward.name}",
            quantity=Decimal("1.00"),
            unit_price=amount,
        )
        invoice.recalc_totals()
        return invoice

    @classmethod
    def create_for_surgery_order(cls, order, created_by=None, payer_type=None):
        """
        Invoice ya surgery (SurgeryOrder.items -> procedures).
        Inatarajia:
            order.patient
            order.items (FK -> SurgeryProcedure kama 'procedure')
        """
        effective_payer = (
            payer_type
            or getattr(order.patient, "payer_type", None)
            or cls.PAYER_CASH
        )

        invoice = cls.objects.create(
            patient=order.patient,
            surgery_order=order,
            source=cls.SOURCE_SURGERY,
            payer_type=effective_payer,
            created_by=getattr(created_by, "staff", None),
        )

        for item in order.items.select_related("procedure"):
            price = getattr(item.procedure, "default_price", Decimal("0.00"))
            qty = getattr(item, "quantity", None) or Decimal("1.00")

            BillingInvoiceItem.objects.create(
                invoice=invoice,
                service_type=BillingInvoiceItem.SERVICE_SURGERY,
                description=f"Surgery – {item.procedure.name}",
                quantity=qty,
                unit_price=price,
                related_code=item.procedure.code,
            )

        invoice.recalc_totals()
        return invoice




class BillingInvoiceItem(models.Model):
    SERVICE_OPD_CONSULT = "OPD_CONSULT"
    SERVICE_IPD_ADMISSION = "IPD_ADMISSION"
    SERVICE_LAB = "LAB"
    SERVICE_IMAGING = "IMAGING"
    SERVICE_PHARMACY = "PHARMACY"
    SERVICE_SURGERY = "SURGERY"
    SERVICE_OTHER = "OTHER"

    SERVICE_CHOICES = [
        (SERVICE_OPD_CONSULT, "OPD consultation"),
        (SERVICE_IPD_ADMISSION, "IPD / Ward"),
        (SERVICE_LAB, "Laboratory"),
        (SERVICE_IMAGING, "Imaging"),
        (SERVICE_PHARMACY, "Pharmacy"),
        (SERVICE_SURGERY, "Surgery / Theatre"),
        (SERVICE_OTHER, "Other"),
    ]

    invoice = models.ForeignKey(
        BillingInvoice,
        on_delete=models.CASCADE,
        related_name="items",
    )
    service_type = models.CharField(
        max_length=20,
        choices=SERVICE_CHOICES,
        default=SERVICE_OTHER,
    )
    description = models.CharField(max_length=255)

    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("1.00"),
    )
    unit_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    line_total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )

    related_code = models.CharField(
        max_length=100,
        blank=True,
        help_text="Code ya test / dawa / service kama ipo.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["invoice_id", "id"]

    def __str__(self):
        return f"{self.description} ({self.quantity} x {self.unit_price})"

    def save(self, *args, **kwargs):
        self.line_total = (self.quantity or Decimal("0.00")) * (self.unit_price or Decimal("0.00"))
        super().save(*args, **kwargs)
        
    class Meta:
        permissions = [
            ("view_billing_reports", "Can view billing reports"),
            ("receive_payments", "Can record payments"),
        ]


class BillingPayment(models.Model):
    METHOD_CASH = "CASH"
    METHOD_NHIF = "NHIF"
    METHOD_MOBILE = "MOBILE"
    METHOD_CARD = "CARD"

    METHOD_CHOICES = [
        (METHOD_CASH, "Cash"),
        (METHOD_NHIF, "NHIF"),
        (METHOD_MOBILE, "Mobile money"),
        (METHOD_CARD, "Card"),
    ]

    invoice = models.ForeignKey(
        BillingInvoice,
        on_delete=models.PROTECT,
        related_name="payments",
    )
    method = models.CharField(
        max_length=10,
        choices=METHOD_CHOICES,
        default=METHOD_CASH,
    )
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    reference = models.CharField(
        max_length=100,
        blank=True,
        help_text="Receipt / NHIF auth / Txn ID",
    )
    notes = models.TextField(blank=True)
    received_by = models.ForeignKey(
        "web.Staff",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="billing_payments_received",
    )

    payment_date = models.DateTimeField(default=timezone.now)
    is_void = models.BooleanField(default=False)

    class Meta:
        ordering = ["-payment_date"]

    def __str__(self):
        return f"Payment {self.amount} {self.method} for invoice {self.invoice_id}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Recalculate invoice totals after each payment
        self.invoice.recalc_totals(commit=True)


class SurgeryProcedure(models.Model):
    """
    Master list ya taratibu za upasuaji (procedures) na bei.
    """
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    default_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} – {self.name}"



class SurgeryProcedure(models.Model):
    """
    Master list ya taratibu za upasuaji (procedures) na bei.
    """
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    default_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} – {self.name}"


class SurgeryOrder(models.Model):
    """
    Order / booking ya upasuaji (inaweza toka OPD visit au IPD admission).
    """
    PRIORITY_ROUTINE = "ROUTINE"
    PRIORITY_URGENT = "URGENT"
    PRIORITY_EMERGENCY = "EMERGENCY"

    PRIORITY_CHOICES = [
        (PRIORITY_ROUTINE, "Routine"),
        (PRIORITY_URGENT, "Urgent"),
        (PRIORITY_EMERGENCY, "Emergency"),
    ]

    STATUS_REQUESTED = "REQUESTED"
    STATUS_SCHEDULED = "SCHEDULED"
    STATUS_COMPLETED = "COMPLETED"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_REQUESTED, "Requested"),
        (STATUS_SCHEDULED, "Scheduled"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    patient = models.ForeignKey(
        "web.Patient",
        on_delete=models.PROTECT,
        related_name="surgery_orders",
    )
    visit = models.ForeignKey(
        "web.OutpatientVisit",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="surgery_orders",
    )
    admission = models.ForeignKey(
        "web.InpatientAdmission",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="surgery_orders",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_REQUESTED,
    )
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default=PRIORITY_ROUTINE,
    )

    scheduled_date = models.DateField(null=True, blank=True)
    scheduled_time = models.TimeField(null=True, blank=True)
    theatre = models.CharField(
        max_length=100,
        blank=True,
        help_text="Operating theatre / room, e.g. Theatre 1",
    )

    indications = models.TextField(
        blank=True,
        help_text="Indication(s) for surgery.",
    )
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        "web.Staff",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="surgery_orders_created",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Surgery order #{self.pk} for {self.patient}"


class SurgeryOrderItem(models.Model):
    """
    Item(s) ndani ya surgery order (mara nyingi procedure moja,
    lakini tunaruhusu zaidi ya moja).
    """
    order = models.ForeignKey(
        SurgeryOrder,
        on_delete=models.CASCADE,
        related_name="items",
    )
    procedure = models.ForeignKey(
        SurgeryProcedure,
        on_delete=models.PROTECT,
        related_name="order_items",
    )
    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("1.00"),
    )
    notes = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional: side, extra details, etc.",
    )

    class Meta:
        ordering = ["order_id", "id"]

    def __str__(self):
        return f"{self.procedure.name} x {self.quantity} (Order #{self.order_id})"


class InsuranceProvider(models.Model):
    name = models.CharField(max_length=150, unique=True)
    code = models.CharField(max_length=30, unique=True)  # e.g. NHIF
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.code})"


class InsuranceClaim(models.Model):
    STATUS_DRAFT = "DRAFT"
    STATUS_SUBMITTED = "SUBMITTED"
    STATUS_APPROVED = "APPROVED"
    STATUS_REJECTED = "REJECTED"
    STATUS_PAID = "PAID"
    STATUS_CANCELLED = "CANCELLED"

    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_SUBMITTED, "Submitted"),
        (STATUS_APPROVED, "Approved"),
        (STATUS_REJECTED, "Rejected"),
        (STATUS_PAID, "Paid"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    provider = models.ForeignKey(
        "web.InsuranceProvider",
        on_delete=models.PROTECT,
        related_name="claims",
    )

    # link to your invoice
    invoice = models.OneToOneField(
        "web.BillingInvoice",
        on_delete=models.PROTECT,
        related_name="insurance_claim",
    )

    claim_number = models.CharField(max_length=60, blank=True, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)

    amount_claimed = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    amount_approved = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    amount_paid = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))

    submitted_at = models.DateTimeField(null=True, blank=True)
    processed_at = models.DateTimeField(null=True, blank=True)

    notes = models.TextField(blank=True)

    created_by = models.ForeignKey(
        "web.Staff",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="created_claims",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Claim {self.claim_number or self.id} - {self.invoice.invoice_number}"

    def generate_number(self):
        if not self.claim_number:
            self.claim_number = f"CLM-{self.id:06d}"

    def recalc_amounts(self, commit=True):
        # Default claim amount follows invoice total
        self.amount_claimed = self.invoice.total_amount or Decimal("0.00")

        # If approved not set yet, you may auto-copy claimed while approved status
        if self.status in [self.STATUS_APPROVED, self.STATUS_PAID] and self.amount_approved == Decimal("0.00"):
            self.amount_approved = self.amount_claimed

        if commit:
            self.save()

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new and not self.claim_number:
            self.generate_number()
            super().save(update_fields=["claim_number"])


class HospitalProfile(models.Model):
    """
    Singleton model: always use pk=1
    """
    name = models.CharField(max_length=200, default="Worntech Hospital")
    short_name = models.CharField(max_length=80, blank=True, default="")
    address = models.TextField(blank=True, default="")
    phone = models.CharField(max_length=50, blank=True, default="")
    email = models.EmailField(blank=True, default="")
    website = models.CharField(max_length=120, blank=True, default="")
    logo = models.ImageField(upload_to="hospital/", blank=True, null=True)

    slogan = models.CharField(max_length=200, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return self.name


class SystemPreference(models.Model):
    """
    Singleton preferences: always use pk=1
    """
    currency_code = models.CharField(max_length=10, default="TZS")  # TZS / USD etc
    invoice_prefix = models.CharField(max_length=20, default="INV")
    allow_partial_payments = models.BooleanField(default=True)
    low_stock_threshold = models.PositiveIntegerField(default=10)
    
    sms_enabled = models.BooleanField(default=True)
    sms_send_on_patient_registration = models.BooleanField(default=True)
    sms_send_on_payment_received = models.BooleanField(default=True)

    # Optional toggles (you can expand later)
    require_payment_before_clinical = models.BooleanField(default=True)
    enable_nhif_claims = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return "System Preferences"
    
# =========================================================
# BACKUP STORAGE
# =========================================================

BACKUP_STORAGE_ROOT = os.path.join(settings.BASE_DIR, "backup_storage")
backup_storage = FileSystemStorage(location=BACKUP_STORAGE_ROOT)


def backup_upload_to(instance, filename):
    base_name = Path(filename).name
    date_path = timezone.now().strftime("%Y/%m/%d")
    return f"system_backups/{date_path}/{base_name}"


class BackupRecord(models.Model):
    TYPE_JSON = "JSON"
    TYPE_MEDIA = "MEDIA"
    TYPE_FULL = "FULL"

    TYPE_CHOICES = [
        (TYPE_JSON, "JSON backup"),
        (TYPE_MEDIA, "Media backup"),
        (TYPE_FULL, "Full backup"),
    ]

    STATUS_READY = "READY"
    STATUS_PROCESSING = "PROCESSING"
    STATUS_RESTORED = "RESTORED"
    STATUS_FAILED = "FAILED"

    STATUS_CHOICES = [
        (STATUS_READY, "Ready"),
        (STATUS_PROCESSING, "Processing"),
        (STATUS_RESTORED, "Restored"),
        (STATUS_FAILED, "Failed"),
    ]

    title = models.CharField(max_length=200, blank=True, default="")
    backup_type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES,
        default=TYPE_FULL,
        db_index=True,
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_READY,
        db_index=True,
    )

    file = models.FileField(
        upload_to=backup_upload_to,
        storage=backup_storage,
        max_length=500,
    )
    file_size = models.BigIntegerField(default=0)

    notes = models.TextField(blank=True, default="")
    metadata = models.JSONField(default=dict, blank=True)
    last_error = models.TextField(blank=True, default="")

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="created_backup_records",
    )
    restored_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="restored_backup_records",
    )
    restored_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Backup Record"
        verbose_name_plural = "Backup Records"

    def __str__(self):
        return self.title or f"{self.get_backup_type_display()} - {self.created_at:%Y-%m-%d %H:%M}"

    @property
    def filename(self):
        try:
            return os.path.basename(self.file.name)
        except Exception:
            return ""

    @property
    def file_size_mb(self):
        if not self.file_size:
            return 0
        return round(self.file_size / (1024 * 1024), 2)

    def suggested_download_name(self):
        ext = Path(self.filename).suffix or (
            ".json" if self.backup_type == self.TYPE_JSON else ".zip"
        )
        title = (self.title or self.get_backup_type_display()).strip().replace(" ", "_")
        stamp = self.created_at.strftime("%Y%m%d_%H%M%S") if self.created_at else timezone.now().strftime("%Y%m%d_%H%M%S")
        return f"{title}_{stamp}{ext}".replace("__", "_")


class SmsMessageLog(models.Model):
    SOURCE_PATIENT_REG = "PATIENT_REG"
    SOURCE_PAYMENT = "PAYMENT"
    SOURCE_MANUAL = "MANUAL"

    SOURCE_CHOICES = [
        (SOURCE_PATIENT_REG, "Patient registration"),
        (SOURCE_PAYMENT, "Payment receipt"),
        (SOURCE_MANUAL, "Manual SMS"),
    ]

    STATUS_PENDING = "PENDING"
    STATUS_SENT = "SENT"
    STATUS_FAILED = "FAILED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_SENT, "Sent"),
        (STATUS_FAILED, "Failed"),
    ]

    RECIPIENT_NUMBER = "NUMBER"
    RECIPIENT_STAFF = "STAFF"
    RECIPIENT_PATIENT = "PATIENT"

    RECIPIENT_CHOICES = [
        (RECIPIENT_NUMBER, "Phone number"),
        (RECIPIENT_STAFF, "System user / staff"),
        (RECIPIENT_PATIENT, "Patient"),
    ]

    phone_number = models.CharField(max_length=30)
    message = models.TextField()

    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default=SOURCE_MANUAL)
    recipient_type = models.CharField(max_length=20, choices=RECIPIENT_CHOICES, default=RECIPIENT_NUMBER)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)

    patient = models.ForeignKey(
        "web.Patient",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="sms_logs",
    )
    staff = models.ForeignKey(
        "web.Staff",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="sms_logs",
    )
    invoice = models.ForeignKey(
        "web.BillingInvoice",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="sms_logs",
    )
    payment = models.ForeignKey(
        "web.BillingPayment",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="sms_logs",
    )
    sent_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="sent_sms_logs",
    )

    provider_message_id = models.CharField(max_length=120, blank=True)
    provider_response = models.TextField(blank=True)
    error_message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.phone_number} - {self.get_status_display()} - {self.get_source_display()}"