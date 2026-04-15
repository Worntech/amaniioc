# web/forms.py
# OutpatientVisitForm
from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from .models import Patient
from .models import Clinic, OutpatientVisit
from .models import Staff
from .models import OutpatientVisit, ClinicField, VisitDynamicValue
from django.forms import inlineformset_factory
from .models import Ward, Bed   # hakikisha import iko juu au hapa
from .models import Ward, Bed, InpatientAdmission
from .models import Prescription, PrescriptionItem
from .models import ImagingTest, ImagingOrder, ImagingOrderItem
from .models import *
from .models import InsuranceProvider, InsuranceClaim
from .models import HospitalProfile, SystemPreference, Department, BackupRecord, SmsMessageLog

from django import forms
from django.contrib.auth.models import Group
from .models import OphthalmologyExam


from .models import (
    BillingInvoice,
    BillingPayment,
)



from .models import (
    # ... models zako nyingine ...
    Drug,
    Store,
    StockBatch,
    Prescription,
    PrescriptionItem,
    Clinic,
    ClinicField,
    ClinicFieldOption,
    OutpatientVisit,
    VisitDynamicValue,
    LabTest,
    LabOrder,
    LabOrderItem,
)


class StaffForm(forms.ModelForm):
    date_joined = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
    date_of_birth = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    date_left = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))

    class Meta:
        model = Staff
        fields = [
            "employee_id",
            "first_name",
            "last_name",
            "other_names",
            "gender",
            "date_of_birth",
            "date_joined",
            "date_left",
            "employment_type",
            "status",
            "department",
            "role",   # ✅ Group role
            "professional_reg_no",
            "email",
            "phone_number",
            "national_id",
            "address",
            "city",
            "emergency_contact_name",
            "emergency_contact_phone",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # ✅ Role choices kutoka auth_group
        if "role" in self.fields:
            self.fields["role"].queryset = Group.objects.all().order_by("name")
            self.fields["role"].required = False
            try:
                self.fields["role"].empty_label = "-- Select role --"
            except Exception:
                pass

        # Bootstrap classes (kama ulivyokuwa)
        for name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                css_class = "form-select form-select-sm"
            else:
                css_class = "form-control form-control-sm"
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (existing + " " + css_class).strip()



class StaffAccountForm(forms.Form):
    """
    Form for login account details for a staff member.
    We will reuse email from StaffForm, so here we only ask for
    username and password.
    """
    username = forms.CharField(
        max_length=150,
        label="Username",
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput,
    )
    password2 = forms.CharField(
        label="Confirm password",
        widget=forms.PasswordInput,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            css_class = "form-control form-control-sm"
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (existing + " " + css_class).strip()

    def clean_username(self):
        username = self.cleaned_data["username"]
        User = get_user_model()
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError("This username is already taken.")
        return username

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get("password1")
        p2 = cleaned.get("password2")
        if p1 and p2 and p1 != p2:
            self.add_error("password2", "Passwords do not match.")
        return cleaned


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = [
            "patient_number",      # optional – user can override auto
            "first_name",
            "last_name",
            "other_names",
            "gender",
            "date_of_birth",
            "marital_status",
            "phone_number",
            "alt_phone_number",
            "email",
            "national_id",
            "occupation",
            "address",
            "city",
            "region",
            "country",
            "payer_type",
            "nhif_number",
            "nhif_scheme",
            "next_of_kin_name",
            "next_of_kin_relationship",
            "next_of_kin_phone",
            "status",
        ]
        widgets = {
            "patient_number": forms.TextInput(
                attrs={"class": "form-control form-control-sm", "readonly": "readonly"}
            ),
            "first_name": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "last_name": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "other_names": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "gender": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
            "date_of_birth": forms.DateInput(
                attrs={"class": "form-control form-control-sm", "type": "date"}
            ),
            "marital_status": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
            "phone_number": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "alt_phone_number": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "national_id": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "occupation": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "address": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "city": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "region": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "country": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),

            # >>> NEW: payer_type select (Cash / NHIF)
            "payer_type": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),

            "next_of_kin_name": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "next_of_kin_relationship": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "next_of_kin_phone": forms.TextInput(
                attrs={"class": "form-control form-control-sm"}
            ),
            "status": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
        }


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make patient_number editable only on existing records if you want
        if self.instance and self.instance.pk:
            self.fields["patient_number"].widget.attrs.pop("readonly", None)



# -------------------------
# CLINIC CONFIG FORMS
# -------------------------

class ClinicForm(forms.ModelForm):
    class Meta:
        model = Clinic
        # 🔹 Sasa tunajumuisha consultation_fee pia
        fields = ["name", "code", "description", "consultation_fee", "is_active"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. General OPD, Diabetic Clinic",
            }),
            "code": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. GEN-OPD, DIAB-CLINIC",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 3,
                "placeholder": "Short description of what this clinic handles...",
            }),
            "consultation_fee": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "step": "0.01",
                "min": "0",
                "placeholder": "e.g. 10000",
            }),
            "is_active": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
        }


from django import forms
from django.core.exceptions import ValidationError
from django.forms.models import BaseInlineFormSet, inlineformset_factory
from .models import ClinicField, ClinicFieldOption

class ClinicFieldForm(forms.ModelForm):
    class Meta:
        model = ClinicField
        exclude = ("clinic",)
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "label": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "field_type": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "help_text": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "order": forms.NumberInput(attrs={"class": "form-control form-control-sm", "style": "max-width:100px;"}),
            "required": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "show_in_summary": forms.CheckboxInput(attrs={"class": "form-check-input"}),

            # advanced widgets
            "placeholder": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "default_value": forms.TextInput(attrs={"class": "form-control form-control-sm"}),

            "text_max_length": forms.NumberInput(attrs={"class": "form-control form-control-sm", "style": "max-width:140px;"}),
            "text_pattern": forms.TextInput(attrs={"class": "form-control form-control-sm"}),

            "textarea_rows": forms.NumberInput(attrs={"class": "form-control form-control-sm", "style": "max-width:140px;"}),

            "min_value": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.01"}),
            "max_value": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.01"}),
            "step": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.0001"}),
            "unit": forms.TextInput(attrs={"class": "form-control form-control-sm"}),

            "min_date": forms.DateInput(attrs={"class": "form-control form-control-sm", "type": "date"}),
            "max_date": forms.DateInput(attrs={"class": "form-control form-control-sm", "type": "date"}),

            "allow_other": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "other_label": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
        }

    def clean(self):
        cleaned = super().clean()
        ft = cleaned.get("field_type")

        # ✅ sanitize settings ambazo hazihusiki na type (optional but clean)
        if ft not in (ClinicField.FIELD_TEXT,):
            cleaned["text_max_length"] = None
            cleaned["text_pattern"] = ""
        if ft not in (ClinicField.FIELD_TEXTAREA,):
            cleaned["textarea_rows"] = None
        if ft not in (ClinicField.FIELD_INTEGER, ClinicField.FIELD_DECIMAL):
            cleaned["min_value"] = None
            cleaned["max_value"] = None
            cleaned["step"] = None
            cleaned["unit"] = ""
        if ft not in (ClinicField.FIELD_DATE,):
            cleaned["min_date"] = None
            cleaned["max_date"] = None
        if ft not in (ClinicField.FIELD_SELECT, ClinicField.FIELD_MULTIPLE):
            cleaned["allow_other"] = False
            cleaned["other_label"] = ""

        return cleaned


class ClinicFieldOptionForm(forms.ModelForm):
    class Meta:
        model = ClinicFieldOption
        fields = ["label", "value", "order"]
        widgets = {
            "label": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "value": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "order": forms.NumberInput(attrs={"class": "form-control form-control-sm", "style": "max-width:80px;"}),
        }


class BaseClinicFieldOptionFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        if any(self.errors):
            return

        # field_type ipo kwenye POST (form ya ClinicField)
        field_type = self.data.get("field_type") or getattr(self.instance, "field_type", None)
        needs = field_type in (ClinicField.FIELD_SELECT, ClinicField.FIELD_MULTIPLE)

        active_forms = []
        for f in self.forms:
            if not hasattr(f, "cleaned_data"):
                continue
            if f.cleaned_data.get("DELETE"):
                continue
            label = (f.cleaned_data.get("label") or "").strip()
            value = (f.cleaned_data.get("value") or "").strip()
            if label or value:
                active_forms.append((label, value))

        if needs and len(active_forms) == 0:
            raise ValidationError("This field type needs at least one option. Add option(s) below.")

        # ✅ duplicates check
        seen = set()
        for label, value in active_forms:
            key = (value.lower() if value else label.lower())
            if key in seen:
                raise ValidationError("Duplicate options detected (same label/value). Please make them unique.")
            seen.add(key)


ClinicFieldOptionFormSet = inlineformset_factory(
    ClinicField,
    ClinicFieldOption,
    form=ClinicFieldOptionForm,
    formset=BaseClinicFieldOptionFormSet,
    extra=1,
    can_delete=True,
)

# -------------------------
# OPD VISIT FORM (DYNAMIC)
# -------------------------

from django import forms
from django.core.validators import RegexValidator

from .models import OutpatientVisit, ClinicField, VisitDynamicValue

class OutpatientVisitForm(forms.ModelForm):
    consultation_amount = forms.DecimalField(
        max_digits=12,
        decimal_places=2,
        required=False,
        label="Consultation amount",
        help_text="Default comes from clinic, you can adjust per visit.",
        widget=forms.NumberInput(
            attrs={
                "class": "form-control form-control-sm",
                "step": "0.01",
                "min": "0",
            }
        ),
    )

    class Meta:
        model = OutpatientVisit
        fields = [
            "patient",
            "visit_date",
            "arrival_time",
            "status",
            "chief_complaint",
            "is_emergency",
            "triage_nurse",
            "doctor",
            "diagnosis_summary",
            "clinical_notes",
        ]
        widgets = {
            "patient": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "visit_date": forms.DateInput(attrs={"class": "form-control form-control-sm", "type": "date"}),
            "arrival_time": forms.TimeInput(attrs={"class": "form-control form-control-sm", "type": "time"}),
            "status": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "chief_complaint": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "is_emergency": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "triage_nurse": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "doctor": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "diagnosis_summary": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 2}),
            "clinical_notes": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        self.clinic = kwargs.pop("clinic", None)
        self.consultation_locked = kwargs.pop("consultation_locked", False)
        super().__init__(*args, **kwargs)

        default_fee = None
        if self.clinic and getattr(self.clinic, "consultation_fee", None) is not None and not getattr(self.instance, "pk", None):
            default_fee = self.clinic.consultation_fee

        if "consultation_amount" in self.initial:
            self.fields["consultation_amount"].initial = self.initial.get("consultation_amount")
        else:
            self.fields["consultation_amount"].initial = default_fee

        if self.consultation_locked:
            self.fields["consultation_amount"].disabled = True
            self.fields["consultation_amount"].help_text = "Locked because the consultation invoice is already paid."
            


class OphthalmologyExamForm(forms.ModelForm):
    class Meta:
        model = OphthalmologyExam
        exclude = ["visit", "created_at", "updated_at"]
        widgets = {
            "history_present_illness": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 3}),
            "ocular_history": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 2}),
            "medical_history": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 2}),
            "medication_history": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 2}),
            "allergy_history": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 2}),
            "family_history": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 2}),
            "social_history": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 2}),
            "auto_refraction_od": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "auto_refraction_os": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "subjective_sphere_od": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.25"}),
            "subjective_sphere_os": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.25"}),
            "subjective_cyl_od": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.25"}),
            "subjective_cyl_os": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.25"}),
            "subjective_axis_od": forms.NumberInput(attrs={"class": "form-control form-control-sm", "min": "0", "max": "180"}),
            "subjective_axis_os": forms.NumberInput(attrs={"class": "form-control form-control-sm", "min": "0", "max": "180"}),
            "add_power": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.25"}),
            "iop_od": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.1"}),
            "iop_os": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.1"}),
            "slit_lamp_notes": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 3}),
            "posterior_segment_notes": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 3}),
            "investigation_notes": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 3}),
            "primary_diagnosis": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "secondary_diagnosis": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "management_notes": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 3}),
            "referred_to": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "review_date": forms.DateInput(attrs={"class": "form-control form-control-sm", "type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.Select):
                widget.attrs.setdefault("class", "form-select form-select-sm")
            elif isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault("class", "form-check-input")
            elif isinstance(widget, forms.Textarea):
                widget.attrs.setdefault("class", "form-control form-control-sm")
            elif isinstance(widget, forms.DateInput):
                widget.attrs.setdefault("class", "form-control form-control-sm")
            elif isinstance(widget, forms.NumberInput):
                widget.attrs.setdefault("class", "form-control form-control-sm")
            elif isinstance(widget, forms.TextInput):
                widget.attrs.setdefault("class", "form-control form-control-sm")


class OutpatientVisitTriageForm(forms.ModelForm):
    """
    Fomu spesho ya TRIAGE:
    - triage_nurse
    - is_emergency
    - vitals zote
    """

    class Meta:
        model = OutpatientVisit
        fields = [
            "triage_nurse",
            "is_emergency",
            "height_cm",
            "weight_kg",
            "temperature_c",
            "pulse_rate",
            "respiratory_rate",
            "bp_systolic",
            "bp_diastolic",
            "spo2",
            "rbs_mmol_l",
            "doctor",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # triage nurse
        if "triage_nurse" in self.fields:
            self.fields["triage_nurse"].widget.attrs.setdefault(
                "class", "form-select form-select-sm"
            )
            self.fields["triage_nurse"].empty_label = "Select triage nurse"

        # emergency flag
        if "is_emergency" in self.fields:
            self.fields["is_emergency"].widget.attrs.setdefault(
                "class", "form-check-input"
            )

        # vitals – ziwe input ndogo
        for name in [
            "height_cm",
            "weight_kg",
            "temperature_c",
            "pulse_rate",
            "respiratory_rate",
            "bp_systolic",
            "bp_diastolic",
            "spo2",
            "rbs_mmol_l",
            "doctor",
        ]:
            if name in self.fields:
                self.fields[name].widget.attrs.setdefault(
                    "class", "form-control form-control-sm"
                )
                # optional placeholder kidogo
                self.fields[name].widget.attrs.setdefault(
                    "placeholder", name.replace("_", " ").upper()
                )


class OutpatientVisitClinicalForm(forms.ModelForm):
    """
    Fomu ya ku–edit Clinical notes na Diagnosis summary ya OPD visit.
    """

    class Meta:
        model = OutpatientVisit
        fields = [
            "diagnosis_summary",
            "clinical_notes",
        ]
        widgets = {
            "diagnosis_summary": forms.TextInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "placeholder": "Short diagnosis summary (e.g. 'Severe malaria, dehydration')",
                }
            ),
            "clinical_notes": forms.Textarea(
                attrs={
                    "class": "form-control form-control-sm",
                    "rows": 5,
                    "placeholder": "Detailed clinical notes, exam findings, assessment and plan...",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Just in case unataka kubadilisha labels
        self.fields["diagnosis_summary"].label = "Diagnosis summary"
        self.fields["clinical_notes"].label = "Clinical notes"


# -------------------------
# IPD / WARD FORMS
# -------------------------

class WardForm(forms.ModelForm):
    class Meta:
        model = Ward
        fields = [
            "name",
            "code",
            "ward_type",
            "gender",
            "floor",
            "block",
            "capacity",
            "description",
            "is_active",
        ]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. Male Surgical Ward",
            }),
            "code": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. surg-male-1",
            }),
            "ward_type": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "gender": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "floor": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. 2nd floor",
            }),
            "block": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. Block A",
            }),
            "capacity": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "min": 0,
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 3,
                "placeholder": "Short description of this ward...",
            }),
            "is_active": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
        }


class BedForm(forms.ModelForm):
    """
    Ward tuna-set kwenye view (BedForm haitachagua ward hapa).
    """

    class Meta:
        model = Bed
        exclude = ("ward",)
        widgets = {
            "number": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. 1, 2A, 10B",
            }),
            "label": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Optional label e.g. Bed 1A",
            }),
            "bed_type": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "status": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "is_active": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
            "notes": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Optional notes, e.g. near window",
            }),
        }


# -------------------------
# IPD / ADMISSION FORM
# -------------------------

class InpatientAdmissionForm(forms.ModelForm):
    # EXTRA: deposit ya admission (si field ya model)
    deposit_amount = forms.DecimalField(
        max_digits=12,
        decimal_places=2,
        required=False,
        label="Deposit amount",
        help_text="Default comes from ward, you can adjust per admission.",
        widget=forms.NumberInput(
            attrs={
                "class": "form-control form-control-sm",
                "step": "0.01",
                "min": "0",
            }
        ),
    )

    class Meta:
        model = InpatientAdmission
        fields = [
            "patient",
            "ward",
            "bed",
            "admission_date",
            "admission_time",
            "admission_type",
            "is_emergency",
            "admission_reason",
            "diagnosis_on_admission",
            "attending_doctor",
            "primary_nurse",
            # deposit_amount haiji hapa kwa sababu si model field
        ]
        widgets = {
            "patient": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "ward": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "bed": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "admission_date": forms.DateInput(attrs={
                "class": "form-control form-control-sm",
                "type": "date",
            }),
            "admission_time": forms.TimeInput(attrs={
                "class": "form-control form-control-sm",
                "type": "time",
            }),
            "admission_type": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "is_emergency": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
            "admission_reason": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Short reason, e.g. Severe malaria",
            }),
            "diagnosis_on_admission": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 3,
            }),
            "attending_doctor": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "primary_nurse": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # filter beds to active by default (unaweza kuongezea AVAILABLE tu ukitaka)
        self.fields["bed"].queryset = Bed.objects.filter(
            is_active=True,
        ).order_by("ward__name", "number")

        # --------- DEFAULT YA DEPOSIT KUTOKA WARD (UNBOUND FORM PEKE YAKE) ---------
        # wakati wa GET (form haijajazwa bado), jaribu kuchukua ward na kuweka default deposit
        if not self.is_bound:
            ward_value = (
                self.initial.get("ward")
                or getattr(self.instance, "ward", None)
            )

            ward_obj = None
            if ward_value:
                # kama ni object tayari
                if hasattr(ward_value, "pk"):
                    ward_obj = ward_value
                else:
                    # kama ni pk (int/str) – fetch
                    try:
                        ward_obj = Ward.objects.get(pk=ward_value)
                    except Ward.DoesNotExist:
                        ward_obj = None

            if ward_obj and getattr(ward_obj, "default_deposit_amount", None) is not None:
                # usi-override kama mtu ameweka initial nyingine tayari
                if not self.fields["deposit_amount"].initial:
                    self.fields["deposit_amount"].initial = ward_obj.default_deposit_amount

    def clean(self):
        cleaned = super().clean()
        ward = cleaned.get("ward")
        bed = cleaned.get("bed")

        if bed:
            # lazima bed iwe ndani ya ward hiyo hiyo
            if ward and bed.ward != ward:
                self.add_error("bed", "Selected bed does not belong to the chosen ward.")

            # lazima bed iwe haijajaa
            if bed.status != Bed.STATUS_AVAILABLE:
                self.add_error("bed", "This bed is not available.")

        return cleaned


# -------------------------
# LABORATORY FORMS
# -------------------------

class LabTestForm(forms.ModelForm):
    class Meta:
        model = LabTest
        fields = [
            "code",
            "name",
            "category",
            "sample_type",
            "default_unit",
            "reference_range",
            "tat_minutes",
            "price",
            "description",
            "is_active",
        ]
        widgets = {
            "code": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. FBC, RBS",
            }),
            "name": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. Full Blood Count",
            }),
            "category": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "sample_type": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "default_unit": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. g/dL, mmol/L",
            }),
            "reference_range": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. 4.0 – 11.0",
            }),
            "tat_minutes": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
            }),
            "price": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "step": "0.01",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 2,
            }),
            "is_active": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
        }


class LabOrderCreateForm(forms.ModelForm):
    """
    Form ya daktari ku-order vipimo vingi kwa mara moja.
    Kutoka clinic tuna-pass ?visit=<id> na form ina pre-fill patient/clinic/visit.
    """
    tests = forms.ModelMultipleChoiceField(
        queryset=LabTest.objects.none(),
        widget=forms.SelectMultiple(attrs={
            "class": "form-select form-select-sm",
            "size": "8",
        }),
        required=True,
        help_text="Hold Ctrl (or Cmd) to select multiple tests.",
    )

    class Meta:
        model = LabOrder
        fields = [
            "patient",
            "clinic",
            "visit",
            "priority",
            "provisional_diagnosis",
            "clinical_notes",
        ]
        widgets = {
            "patient": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "clinic": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "visit": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "priority": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "provisional_diagnosis": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Working diagnosis",
            }),
            "clinical_notes": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 3,
                "placeholder": "Relevant clinical info for lab...",
            }),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        # active tests only
        self.fields["tests"].queryset = LabTest.objects.filter(
            is_active=True
        ).order_by("category", "name")


class LabOrderItemResultForm(forms.ModelForm):
    """
    Form ya kuingiza matokeo kwa kila test ndani ya order.
    Inatumika ndani ya inline formset (LabOrderItemResultFormSet).
    """
    class Meta:
        model = LabOrderItem
        fields = [
            "status",
            "result_value",
            "unit",
            "result_text",
            "result_flag",
            "reference_range",
            "result_date",
            "remarks",
        ]
        widgets = {
            "status": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "result_value": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "step": "0.01",
            }),
            "unit": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
            }),
            "result_text": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 2,
            }),
            "result_flag": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "reference_range": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
            }),
            "result_date": forms.DateTimeInput(attrs={
                "class": "form-control form-control-sm",
                "type": "datetime-local",
            }),
            "remarks": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 2,
            }),
        }


LabOrderItemResultFormSet = inlineformset_factory(
    LabOrder,
    LabOrderItem,
    form=LabOrderItemResultForm,
    extra=0,
    can_delete=False,
)


# =========================
# PHARMACY FORMS
# =========================

class StoreForm(forms.ModelForm):
    class Meta:
        model = Store
        fields = ["code", "name", "store_type", "description", "is_active"]
        widgets = {
            "code": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. MAIN, PHARM-OPD",
            }),
            "name": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. Main Store, OPD Pharmacy",
            }),
            "store_type": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 2,
            }),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
        
class DrugForm(forms.ModelForm):
    class Meta:
        model = Drug
        fields = [
            "code",
            "name",
            "generic_name",
            "strength",
            "form",
            "route",
            "atc_code",
            "unit",
            "pack_size",
            "price",  # ✅ NEW: selling price per unit
            "min_stock_level",
            "max_stock_level",
            "reorder_level",
            "is_controlled",
            "is_active",
            "description",
        ]
        widgets = {
            "code": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Drug code, e.g. AMOX500TAB",
            }),
            "name": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Brand name",
            }),
            "generic_name": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Generic name (optional)",
            }),
            "strength": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. 500 mg",
            }),
            "form": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "route": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "atc_code": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Optional ATC code",
            }),
            "unit": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. tablet, mL",
            }),
            "pack_size": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "min": 1,
            }),
            "price": forms.NumberInput(attrs={  # ✅ NEW
                "class": "form-control form-control-sm",
                "placeholder": "Selling price per unit",
                "step": "0.01",
                "min": "0",
            }),
            "min_stock_level": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "min": 0,
            }),
            "max_stock_level": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "min": 0,
            }),
            "reorder_level": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "min": 0,
            }),
            "is_controlled": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "description": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 3,
                "placeholder": "Notes / description (optional)",
            }),
        }

# class DrugForm(forms.ModelForm):
#     class Meta:
#         model = Drug
#         fields = [
#             "code",
#             "name",
#             "generic_name",
#             "strength",
#             "form",
#             "route",
#             "atc_code",
#             "unit",
#             "pack_size",
#             "min_stock_level",
#             "max_stock_level",
#             "reorder_level",
#             "is_controlled",
#             "is_active",
#             "description",
#         ]
#         widgets = {
#             "code": forms.TextInput(attrs={
#                 "class": "form-control form-control-sm",
#                 "placeholder": "Drug code, e.g. AMOX500TAB",
#             }),
#             "name": forms.TextInput(attrs={
#                 "class": "form-control form-control-sm",
#                 "placeholder": "Brand name",
#             }),
#             "generic_name": forms.TextInput(attrs={
#                 "class": "form-control form-control-sm",
#                 "placeholder": "Generic name (optional)",
#             }),
#             "strength": forms.TextInput(attrs={
#                 "class": "form-control form-control-sm",
#                 "placeholder": "e.g. 500 mg",
#             }),
#             "form": forms.Select(attrs={"class": "form-select form-select-sm"}),
#             "route": forms.Select(attrs={"class": "form-select form-select-sm"}),
#             "atc_code": forms.TextInput(attrs={
#                 "class": "form-control form-control-sm",
#                 "placeholder": "Optional ATC code",
#             }),
#             "unit": forms.TextInput(attrs={
#                 "class": "form-control form-control-sm",
#                 "placeholder": "e.g. tablet, mL",
#             }),
#             "pack_size": forms.NumberInput(attrs={
#                 "class": "form-control form-control-sm",
#             }),
#             "min_stock_level": forms.NumberInput(attrs={
#                 "class": "form-control form-control-sm",
#             }),
#             "max_stock_level": forms.NumberInput(attrs={
#                 "class": "form-control form-control-sm",
#             }),
#             "reorder_level": forms.NumberInput(attrs={
#                 "class": "form-control form-control-sm",
#             }),
#             "is_controlled": forms.CheckboxInput(attrs={"class": "form-check-input"}),
#             "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
#             "description": forms.Textarea(attrs={
#                 "class": "form-control form-control-sm",
#                 "rows": 3,
#             }),
#         }


class StockBatchForm(forms.ModelForm):
    class Meta:
        model = StockBatch
        fields = [
            "drug",
            "store",
            "batch_no",
            "expiry_date",
            "quantity",
            "unit_cost",
            "is_active",
        ]
        widgets = {
            "drug": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "store": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "batch_no": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Batch / lot no.",
            }),
            "expiry_date": forms.DateInput(attrs={
                "class": "form-control form-control-sm",
                "type": "date",
            }),
            "quantity": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
            }),
            "unit_cost": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "step": "0.01",
            }),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        # patient, visit, clinic, ordered_by tunaziset kwenye view
        fields = ["priority", "indication", "notes"]
        widgets = {
            "priority": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "indication": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Diagnosis / indication (optional)...",
            }),
            "notes": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 3,
                "placeholder": "Prescription notes to pharmacy (optional)...",
            }),
        }


class PrescriptionItemForm(forms.ModelForm):
    class Meta:
        model = PrescriptionItem
        fields = [
            "drug",
            "dose",
            "frequency",
            "route",
            "duration_days",
            "quantity_prescribed",
            "instructions",
        ]
        widgets = {
            "drug": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "dose": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. 500 mg",
            }),
            "frequency": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. TDS, BID, 1x3",
            }),
            "route": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "duration_days": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
            }),
            "quantity_prescribed": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
            }),
            "instructions": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. After meals",
            }),
        }


PrescriptionItemFormSet = inlineformset_factory(
    Prescription,
    PrescriptionItem,
    form=PrescriptionItemForm,
    extra=3,
    can_delete=True,
)


# -------------------------
# PHARMACY – DISPENSE FORM
# -------------------------

class PrescriptionDispenseItemForm(forms.ModelForm):
    """
    Form ya pharmacy kwa ajili ya kuingiza:
    - quantity_dispensed (kiasi kilichotolewa)
    - status ya item (PENDING, DISPENSED, n.k.)
    - instructions za pharmacy (optional)
    """

    class Meta:
        model = PrescriptionItem
        fields = ["quantity_dispensed", "status", "instructions"]
        widgets = {
            "quantity_dispensed": forms.NumberInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "step": "0.01",
                    "min": "0",
                }
            ),
            "status": forms.Select(
                attrs={
                    "class": "form-select form-select-sm",
                }
            ),
            "instructions": forms.TextInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "placeholder": "Pharmacy instructions (optional)...",
                }
            ),
        }


PrescriptionDispenseFormSet = inlineformset_factory(
    Prescription,
    PrescriptionItem,
    form=PrescriptionDispenseItemForm,
    extra=0,
    can_delete=False,
)

class VisitPrescriptionForm(forms.ModelForm):
    """
    Prescription form inayotumika ndani ya OPD visit.
    Hapa hatumuachi user achague tena patient/clinic/visit.
    """

    class Meta:
        model = Prescription
        fields = ["priority", "indication", "notes"]
        widgets = {
            "priority": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
            "indication": forms.TextInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "placeholder": "Diagnosis / indication...",
                }
            ),
            "notes": forms.Textarea(
                attrs={
                    "class": "form-control form-control-sm",
                    "rows": 2,
                    "placeholder": "Notes to pharmacy (optional)...",
                }
            ),
        }

class ImagingOrderForm(forms.ModelForm):
    class Meta:
        model = ImagingOrder
        fields = ["priority", "clinical_indication", "notes_to_radiology"]
        widgets = {
            "priority": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
            "clinical_indication": forms.TextInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "placeholder": "Clinical indication / suspected diagnosis...",
                }
            ),
            "notes_to_radiology": forms.Textarea(
                attrs={
                    "class": "form-control form-control-sm",
                    "rows": 2,
                    "placeholder": "Additional instructions to imaging department (optional)...",
                }
            ),
        }


class ImagingOrderItemRequestForm(forms.ModelForm):
    """
    Form ya ku–request imaging tests (clinic side).
    """

    class Meta:
        model = ImagingOrderItem
        fields = ["test", "body_side", "additional_details"]
        widgets = {
            "test": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
            "body_side": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
            "additional_details": forms.TextInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "placeholder": "Extra details e.g. 'query fracture'...",
                }
            ),
        }


ImagingOrderItemFormSet = inlineformset_factory(
    ImagingOrder,
    ImagingOrderItem,
    form=ImagingOrderItemRequestForm,
    extra=3,
    can_delete=True,
)


class ImagingOrderItemReportForm(forms.ModelForm):
    """
    Radiology side – kuandika findings na impression.
    """

    class Meta:
        model = ImagingOrderItem
        fields = ["findings", "impression", "recommendations", "status"]
        widgets = {
            "findings": forms.Textarea(
                attrs={
                    "class": "form-control form-control-sm",
                    "rows": 4,
                    "placeholder": "Detailed findings (objective description)...",
                }
            ),
            "impression": forms.Textarea(
                attrs={
                    "class": "form-control form-control-sm",
                    "rows": 3,
                    "placeholder": "Impression / conclusion...",
                }
            ),
            "recommendations": forms.Textarea(
                attrs={
                    "class": "form-control form-control-sm",
                    "rows": 2,
                    "placeholder": "Management / follow-up suggestions (optional)...",
                }
            ),
            "status": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
        }


ImagingOrderReportFormSet = inlineformset_factory(
    ImagingOrder,
    ImagingOrderItem,
    form=ImagingOrderItemReportForm,
    extra=0,
    can_delete=False,
)

# -------------------------
# IMAGING TEST FORM
# -------------------------

class ImagingTestForm(forms.ModelForm):
    class Meta:
        model = ImagingTest
        fields = ["code", "name", "modality", "body_part", "price", "description", "is_active"]
        widgets = {
            "code": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "name": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "modality": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "body_part": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "price": forms.NumberInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "step": "0.01",
                    "min": "0",
                    "placeholder": "e.g. 15000",
                }
            ),
            "description": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 3}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class BillingPaymentForm(forms.ModelForm):
    class Meta:
        model = BillingPayment
        fields = ["method", "amount", "reference", "notes"]
        widgets = {
            "method": forms.Select(
                attrs={"class": "form-select form-select-sm"}
            ),
            "amount": forms.NumberInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "step": "0.01",
                    "min": "0",
                }
            ),
            "reference": forms.TextInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "placeholder": "Receipt / NHIF auth / Txn ID",
                }
            ),
            "notes": forms.Textarea(
                attrs={
                    "class": "form-control form-control-sm",
                    "rows": 2,
                }
            ),
        }


class InvoiceFilterForm(forms.Form):
    status = forms.ChoiceField(
        required=False,
        choices=[("", "All statuses")] + list(BillingInvoice.STATUS_CHOICES),
        widget=forms.Select(attrs={"class": "form-select form-select-sm"}),
    )
    source = forms.ChoiceField(
        required=False,
        choices=[("", "All sources")] + list(BillingInvoice.SOURCE_CHOICES),
        widget=forms.Select(attrs={"class": "form-select form-select-sm"}),
    )
    payer_type = forms.ChoiceField(
        required=False,
        choices=[("", "All payers")] + list(BillingInvoice.PAYER_CHOICES),
        widget=forms.Select(attrs={"class": "form-select form-select-sm"}),
    )
    date_from = forms.DateField(
        required=False,
        widget=forms.DateInput(
            attrs={"type": "date", "class": "form-control form-control-sm"}
        ),
    )
    date_to = forms.DateField(
        required=False,
        widget=forms.DateInput(
            attrs={"type": "date", "class": "form-control form-control-sm"}
        ),
    )


class BillingPaymentForm(forms.ModelForm):
    class Meta:
        model = BillingPayment
        fields = ["amount", "method", "reference", "notes", "payment_date"]

        widgets = {
            "amount": forms.NumberInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "step": "0.01",
                    "min": "0",
                }
            ),
            "method": forms.Select(
                attrs={
                    "class": "form-select form-select-sm",
                }
            ),
            "reference": forms.TextInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "placeholder": "Receipt / Txn ref (optional)",
                }
            ),
            "notes": forms.Textarea(
                attrs={
                    "class": "form-control form-control-sm",
                    "rows": 2,
                    "placeholder": "Payment notes (optional)",
                }
            ),
            "payment_date": forms.DateTimeInput(
                attrs={
                    "class": "form-control form-control-sm",
                    "type": "datetime-local",
                }
            ),
        }

class SurgeryOrderForm(forms.ModelForm):
    class Meta:
        model = SurgeryOrder
        fields = [
            "patient",          # kwa from-admission unaweza ku-hide / readonly
            "priority",
            "scheduled_date",
            "scheduled_time",
            "theatre",
            "indications",
            "notes",
        ]
        widgets = {
            "patient": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "priority": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "scheduled_date": forms.DateInput(attrs={
                "class": "form-control form-control-sm",
                "type": "date",
            }),
            "scheduled_time": forms.TimeInput(attrs={
                "class": "form-control form-control-sm",
                "type": "time",
            }),
            "theatre": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. Theatre 1",
            }),
            "indications": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 2,
            }),
            "notes": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 2,
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # unaweza ku-filter patient kama unataka, for now tunawaacha wote


class SurgeryOrderItemForm(forms.ModelForm):
    class Meta:
        model = SurgeryOrderItem
        fields = ["procedure", "quantity", "notes"]
        widgets = {
            "procedure": forms.Select(attrs={
                "class": "form-select form-select-sm",
            }),
            "quantity": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "step": "0.5",
                "min": "0",
            }),
            "notes": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Optional notes, e.g. Left side",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["procedure"].queryset = SurgeryProcedure.objects.filter(
            is_active=True
        ).order_by("code")


SurgeryOrderItemFormSet = inlineformset_factory(
    SurgeryOrder,
    SurgeryOrderItem,
    form=SurgeryOrderItemForm,
    extra=1,
    can_delete=True,
)


class SurgeryProcedureForm(forms.ModelForm):
    class Meta:
        model = SurgeryProcedure
        fields = ["code", "name", "description", "default_price", "is_active"]
        widgets = {
            "code": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. ORTHO-LEG-001",
            }),
            "name": forms.TextInput(attrs={
                "class": "form-control form-control-sm",
                "placeholder": "e.g. Open reduction of fractured leg",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control form-control-sm",
                "rows": 3,
                "placeholder": "Optional notes / typical indications...",
            }),
            "default_price": forms.NumberInput(attrs={
                "class": "form-control form-control-sm",
                "step": "0.01",
            }),
            "is_active": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),
        }


class InsuranceProviderForm(forms.ModelForm):
    class Meta:
        model = InsuranceProvider
        fields = ["name", "code", "phone", "email", "address", "is_active", "notes"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "code": forms.TextInput(attrs={"class": "form-control form-control-sm", "placeholder": "e.g. NHIF"}),
            "phone": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "email": forms.EmailInput(attrs={"class": "form-control form-control-sm"}),
            "address": forms.TextInput(attrs={"class": "form-control form-control-sm"}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "notes": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 3}),
        }


class InsuranceClaimUpdateForm(forms.ModelForm):
    class Meta:
        model = InsuranceClaim
        fields = ["status", "amount_approved", "amount_paid", "notes"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-select form-select-sm"}),
            "amount_approved": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.01"}),
            "amount_paid": forms.NumberInput(attrs={"class": "form-control form-control-sm", "step": "0.01"}),
            "notes": forms.Textarea(attrs={"class": "form-control form-control-sm", "rows": 3}),
        }


class HospitalProfileForm(forms.ModelForm):
    class Meta:
        model = HospitalProfile
        fields = ["name", "short_name", "slogan", "address", "phone", "email", "website", "logo"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            if name == "logo":
                field.widget.attrs.update({"class": "form-control"})
            else:
                field.widget.attrs.update({"class": "form-control"})

class SystemPreferenceForm(forms.ModelForm):
    class Meta:
        model = SystemPreference
        fields = [
            "currency_code",
            "invoice_prefix",
            "allow_partial_payments",
            "require_payment_before_clinical",
            "enable_nhif_claims",
            "low_stock_threshold",
            "sms_enabled",
            "sms_send_on_patient_registration",
            "sms_send_on_payment_received",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            if field.widget.__class__.__name__ == "CheckboxInput":
                field.widget.attrs.update({"class": "form-check-input"})
            else:
                field.widget.attrs.update({"class": "form-control"})
                
# class SystemPreferenceForm(forms.ModelForm):
#     class Meta:
#         model = SystemPreference
#         fields = [
#             "currency_code",
#             "invoice_prefix",
#             "allow_partial_payments",
#             "require_payment_before_clinical",
#             "enable_nhif_claims",
#             "low_stock_threshold",
#         ]

#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)

#         for name, field in self.fields.items():
#             if field.widget.__class__.__name__ == "CheckboxInput":
#                 field.widget.attrs.update({"class": "form-check-input"})
#             else:
#                 field.widget.attrs.update({"class": "form-control"})
                
class BackupCreateForm(forms.Form):
    backup_type = forms.ChoiceField(
        choices=BackupRecord.TYPE_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"})
    )
    title = forms.CharField(
        required=False,
        max_length=200,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Optional title e.g. Before monthly close",
            }
        ),
    )
    notes = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Optional note...",
            }
        ),
    )

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            if field.widget.__class__.__name__ == "CheckboxInput":
                field.widget.attrs.update({"class": "form-check-input"})
            else:
                field.widget.attrs.update({"class": "form-control"})



class RoleForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "e.g. Receptionist, Doctor, Pharmacist"
            })
        }
        

class ManualSmsForm(forms.Form):
    RECIPIENT_NUMBER = "NUMBER"
    RECIPIENT_STAFF = "STAFF"
    RECIPIENT_PATIENT = "PATIENT"

    RECIPIENT_CHOICES = [
        (RECIPIENT_NUMBER, "Tuma kwa namba ya simu"),
        (RECIPIENT_STAFF, "Chagua user / staff"),
        (RECIPIENT_PATIENT, "Chagua patient"),
    ]

    recipient_type = forms.ChoiceField(
        choices=RECIPIENT_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"})
    )
    phone_number = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Mfano: 0712345678 au +255712345678"}
        )
    )
    staff = forms.ModelChoiceField(
        required=False,
        queryset=Staff.objects.filter(user__isnull=False).order_by("first_name", "last_name"),
        widget=forms.Select(attrs={"class": "form-select"})
    )
    patient = forms.ModelChoiceField(
        required=False,
        queryset=Patient.objects.filter(is_deleted=False).order_by("first_name", "last_name"),
        widget=forms.Select(attrs={"class": "form-select"})
    )
    message = forms.CharField(
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Andika ujumbe hapa kwa Kiswahili...",
            }
        )
    )

    def clean(self):
        cleaned = super().clean()
        recipient_type = cleaned.get("recipient_type")
        phone_number = (cleaned.get("phone_number") or "").strip()
        staff = cleaned.get("staff")
        patient = cleaned.get("patient")

        if recipient_type == self.RECIPIENT_NUMBER:
            if not phone_number:
                self.add_error("phone_number", "Weka namba ya simu.")
        elif recipient_type == self.RECIPIENT_STAFF:
            if not staff:
                self.add_error("staff", "Chagua staff / user.")
            elif not getattr(staff, "phone_number", ""):
                self.add_error("staff", "Staff huyu hana namba ya simu.")
        elif recipient_type == self.RECIPIENT_PATIENT:
            if not patient:
                self.add_error("patient", "Chagua patient.")
            elif not getattr(patient, "phone_number", ""):
                self.add_error("patient", "Patient huyu hana namba ya simu.")

        return cleaned

class ForgotPasswordSMSRequestForm(forms.Form):
    email = forms.EmailField(
        label="Account email",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "you@example.com",
            }
        ),
    )


class ForgotPasswordSMSVerifyForm(forms.Form):
    email = forms.EmailField(
        label="Account email",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "you@example.com",
            }
        ),
    )
    code = forms.CharField(
        max_length=6,
        label="Verification code",
        widget=forms.TextInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Enter 6-digit code",
                "maxlength": "6",
            }
        ),
    )
    new_password1 = forms.CharField(
        label="New password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "••••••••",
            }
        ),
    )
    new_password2 = forms.CharField(
        label="Confirm new password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "••••••••",
            }
        ),
    )

    def clean_code(self):
        code = (self.cleaned_data.get("code") or "").strip()
        if not code.isdigit() or len(code) != 6:
            raise forms.ValidationError("Enter a valid 6-digit code.")
        return code

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get("new_password1")
        p2 = cleaned.get("new_password2")

        if p1 and p2 and p1 != p2:
            self.add_error("new_password2", "Passwords do not match.")

        return cleaned
    
from django import forms
from django.contrib.auth.password_validation import validate_password


class ChangePasswordForm(forms.Form):
    old_password = forms.CharField(
        label="Current password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Enter current password",
            }
        ),
    )
    new_password1 = forms.CharField(
        label="New password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Enter new password",
            }
        ),
    )
    new_password2 = forms.CharField(
        label="Confirm new password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Confirm new password",
            }
        ),
    )

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_old_password(self):
        old_password = self.cleaned_data.get("old_password")
        if not self.user.check_password(old_password):
            raise forms.ValidationError("Current password is incorrect.")
        return old_password

    def clean(self):
        cleaned = super().clean()
        new_password1 = cleaned.get("new_password1")
        new_password2 = cleaned.get("new_password2")

        if new_password1 and new_password2 and new_password1 != new_password2:
            self.add_error("new_password2", "New passwords do not match.")

        if new_password1:
            validate_password(new_password1, self.user)

        return cleaned