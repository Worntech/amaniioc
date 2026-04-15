import logging
import re
import requests

from django.conf import settings
from .models import SmsMessageLog, HospitalProfile, SystemPreference

logger = logging.getLogger(__name__)


def _safe_text(value, limit=1000):
    if value is None:
        return ""
    return str(value)[:limit]


def normalize_tz_phone(phone: str) -> str:
    if not phone:
        logger.warning("SMS DEBUG: phone number missing/empty before normalization.")
        return ""

    original_phone = str(phone).strip()
    phone = re.sub(r"[^\d+]", "", original_phone)

    if phone.startswith("+255"):
        phone = phone[1:]
    elif phone.startswith("255"):
        pass
    elif phone.startswith("0"):
        phone = "255" + phone[1:]
    elif phone.startswith("7") and len(phone) == 9:
        phone = "255" + phone
    else:
        phone = phone.lstrip("+")

    logger.warning(
        "SMS DEBUG: phone normalized | original=%r | normalized=%r",
        original_phone,
        phone,
    )
    return phone


def hospital_sms_name():
    try:
        profile = HospitalProfile.get_solo()
        sms_name = (
            getattr(profile, "short_name", None)
            or getattr(profile, "name", None)
            or settings.HOSPITAL_SMS_NAME
        )
        logger.warning("SMS DEBUG: hospital_sms_name=%r", sms_name)
        return sms_name
    except Exception as exc:
        logger.exception(
            "SMS DEBUG: failed getting HospitalProfile, fallback to settings. Error=%s",
            exc,
        )
        return settings.HOSPITAL_SMS_NAME


def build_patient_registration_message(patient):
    hosp = hospital_sms_name()
    name = patient.full_name if hasattr(patient, "full_name") else str(patient)
    mrn = getattr(patient, "patient_number", "") or str(patient.pk)

    message = (
        f"Karibu {name}. Umesajiliwa kwenye {hosp}. "
        f"Namba yako ya mgonjwa ni {mrn}. "
        f"Tafadhali ihifadhi kwa matumizi ya baadaye."
    )

    logger.warning(
        "SMS DEBUG: patient registration message built | patient_id=%s | phone=%r | msg=%r",
        getattr(patient, "pk", None),
        getattr(patient, "phone_number", None),
        message,
    )
    return message


def build_payment_message(payment):
    hosp = hospital_sms_name()
    invoice = payment.invoice
    patient = invoice.patient

    invoice_no = getattr(invoice, "invoice_number", "") or str(invoice.pk)
    total_paid = getattr(invoice, "amount_paid", 0)
    balance = getattr(invoice, "balance", 0)

    message = (
        f"{hosp}: Tumepokea malipo yako ya TZS {payment.amount} "
        f"kwa ankara #{invoice_no}. "
        f"Jumla iliyolipwa sasa ni TZS {total_paid}. "
        f"Salio ni TZS {balance}. Asante."
    )

    logger.warning(
        "SMS DEBUG: payment message built | payment_id=%s | invoice_id=%s | patient_id=%s | phone=%r | msg=%r",
        getattr(payment, "pk", None),
        getattr(invoice, "pk", None),
        getattr(patient, "pk", None),
        getattr(patient, "phone_number", None),
        message,
    )
    return message


def send_sms_message(
    *,
    phone_number,
    message,
    source=SmsMessageLog.SOURCE_MANUAL,
    recipient_type=SmsMessageLog.RECIPIENT_NUMBER,
    patient=None,
    staff=None,
    invoice=None,
    payment=None,
    sent_by=None,
):
    logger.warning("SMS DEBUG: send_sms_message called.")
    logger.warning(
        "SMS DEBUG: meta | source=%s | recipient_type=%s | patient_id=%s | staff_id=%s | invoice_id=%s | payment_id=%s | sent_by=%s",
        source,
        recipient_type,
        getattr(patient, "pk", None),
        getattr(staff, "pk", None),
        getattr(invoice, "pk", None),
        getattr(payment, "pk", None),
        getattr(sent_by, "pk", None) if getattr(sent_by, "is_authenticated", False) else None,
    )

    prefs = SystemPreference.get_solo()
    logger.warning("SMS DEBUG: prefs | sms_enabled=%s", getattr(prefs, "sms_enabled", None))

    msisdn = normalize_tz_phone(phone_number)

    log = SmsMessageLog.objects.create(
        phone_number=msisdn or str(phone_number or ""),
        message=message,
        source=source,
        recipient_type=recipient_type,
        patient=patient,
        staff=staff,
        invoice=invoice,
        payment=payment,
        sent_by=sent_by if getattr(sent_by, "is_authenticated", False) else None,
        status=SmsMessageLog.STATUS_PENDING,
    )
    logger.warning("SMS DEBUG: log created | log_id=%s", log.pk)

    if not prefs.sms_enabled:
        log.status = SmsMessageLog.STATUS_FAILED
        log.error_message = "SMS is disabled in system preferences."
        log.save(update_fields=["status", "error_message"])
        return False, log

    if not msisdn:
        log.status = SmsMessageLog.STATUS_FAILED
        log.error_message = "Invalid phone number."
        log.save(update_fields=["status", "error_message"])
        return False, log

    payload = {
        "from": settings.NEXTSMS_SENDER_ID,
        "to": msisdn,
        "text": message,
    }

    logger.warning(
        "SMS DEBUG: settings in use | api_url=%r | username=%r | sender_id=%r",
        getattr(settings, "NEXTSMS_API_URL", None),
        getattr(settings, "NEXTSMS_USERNAME", None),
        getattr(settings, "NEXTSMS_SENDER_ID", None),
    )
    logger.warning(
        "SMS DEBUG: payload prepared | to=%r | message_len=%s | message_preview=%r",
        msisdn,
        len(message or ""),
        _safe_text(message, 200),
    )

    try:
        logger.warning("SMS DEBUG: sending JSON + BASIC AUTH request to provider...")

        response = requests.post(
            settings.NEXTSMS_API_URL,
            json=payload,
            auth=(settings.NEXTSMS_USERNAME, settings.NEXTSMS_PASSWORD),
            timeout=10,
        )

        log.provider_response = _safe_text(response.text, 5000)

        logger.warning(
            "SMS DEBUG: provider response | status=%s | body=%r",
            response.status_code,
            _safe_text(response.text, 1000),
        )

        if 200 <= response.status_code < 300:
            log.status = SmsMessageLog.STATUS_SENT
            try:
                data = response.json()
                logger.warning("SMS DEBUG: parsed JSON response=%r", data)
                log.provider_message_id = str(
                    data.get("message_id")
                    or data.get("id")
                    or data.get("reference")
                    or data.get("code")
                    or ""
                )
            except Exception as exc:
                logger.warning("SMS DEBUG: response was not valid JSON. Error=%s", exc)

            log.save(update_fields=["status", "provider_response", "provider_message_id"])
            return True, log

        log.status = SmsMessageLog.STATUS_FAILED
        log.error_message = f"HTTP {response.status_code}: {_safe_text(response.text, 500)}"
        log.save(update_fields=["status", "provider_response", "error_message"])
        return False, log

    except requests.exceptions.RequestException as exc:
        logger.exception("SMS DEBUG: requests exception while sending SMS.")
        log.status = SmsMessageLog.STATUS_FAILED
        log.error_message = f"RequestException: {exc}"
        log.save(update_fields=["status", "error_message"])
        return False, log

    except Exception as exc:
        logger.exception("SMS DEBUG: unexpected exception while sending SMS.")
        log.status = SmsMessageLog.STATUS_FAILED
        log.error_message = str(exc)
        log.save(update_fields=["status", "error_message"])
        return False, log
def build_password_reset_sms_message(code):
    hosp = hospital_sms_name()
    return (
        f"{hosp}: Namba yako ya kuthibitisha kubadili nenosiri ni {code}. "
        f"Itatumika kwa dakika 10 tu. Usimpe mtu mwingine."
    )