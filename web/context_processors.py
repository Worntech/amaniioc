from django.utils import timezone

def hms_settings(request):
    """
    Makes HospitalProfile + SystemPreference available in ALL templates.
    """
    hospital_profile = None
    system_prefs = None

    try:
        from .models import HospitalProfile, SystemPreference
        hospital_profile = HospitalProfile.get_solo()
        system_prefs = SystemPreference.get_solo()
    except Exception:
        # if migrations not applied yet, or during startup
        pass

    return {
        "hospital_profile": hospital_profile,
        "system_prefs": system_prefs,
        "current_year": timezone.now().year,
    }
