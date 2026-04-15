# patient_create opd_visit_create opd_visit_create opd_visit_update
# invoice_add_payment billing_report
from django.contrib.auth.models import User, auth
from . models import *
from . forms import *
from django.contrib import messages
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .forms import PatientForm
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import get_user_model
from .forms import StaffForm, StaffAccountForm
from django.contrib.auth import authenticate, login, logout
from .models import Staff, Department, StaffRole
from django.utils import timezone
from django.db.models import Q, Count, Case, When, IntegerField, DecimalField, Value
from django.contrib.auth import update_session_auth_hash
from .forms import ChangePasswordForm
from django.db.models import Count, Sum, IntegerField, DecimalField, Value
from django.db.models.functions import Coalesce
from django.contrib.auth.decorators import permission_required

from django.contrib.auth import get_user_model
from django.utils import timezone
from django.db.models import Q

from .models import PasswordResetSMSCode, Staff, SmsMessageLog
from .forms import ForgotPasswordSMSRequestForm, ForgotPasswordSMSVerifyForm
from .sms_service import send_sms_message, build_password_reset_sms_message

from .models import Clinic, OutpatientVisit, Patient
from .forms import ClinicForm, OutpatientVisitForm
from .models import Clinic, ClinicField, OutpatientVisit
from .models import Ward, Bed
from .forms import WardForm, BedForm
from .models import Ward, Bed, InpatientAdmission
from .forms import WardForm, BedForm, InpatientAdmissionForm
import datetime
from django.db.models import Sum
from datetime import timedelta, date
from decimal import Decimal
from django.db.models.functions import Coalesce

from .models import OphthalmologyExam
from .forms import OphthalmologyExamForm

from .models import BillingInvoice, BillingPayment
from .forms import BillingPaymentForm
from django.views.decorators.http import require_POST
from django.db import transaction

import re
import json
from decimal import Decimal
from datetime import timedelta

from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, get_object_or_404

from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.db.models.functions import Coalesce
from django.core.exceptions import FieldDoesNotExist
from django.utils import timezone

from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404

from .models import HospitalProfile, SystemPreference, Department, Clinic
from .forms import HospitalProfileForm, SystemPreferenceForm, DepartmentForm

from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import Group, Permission
from django.db.models import Q

from django.db.models import Q
from django.utils.dateparse import parse_date

from django.http import FileResponse, HttpResponse
from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test

from .forms import (
    HospitalProfileForm,
    SystemPreferenceForm,
    DepartmentForm,
    RoleForm,
    BackupCreateForm,
)

from .models import (
    HospitalProfile,
    SystemPreference,
    Department,
    Clinic,
    BackupRecord,
)

from .backup_utils import create_backup_record, restore_backup_record

# views.py (ongeza hizi imports juu)
import csv
from io import BytesIO
from django.http import HttpResponse
from django.utils import timezone
from django.db.models import Q
from django.contrib.auth.decorators import login_required, permission_required

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from docx import Document

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from .models import Patient  # hakikisha model yako inaitwa Patient

import csv
from io import BytesIO
from datetime import datetime

from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.utils import timezone

from .models import OutpatientVisit, Clinic  # hakikisha majina haya ndiyo yako



from .models import (
    # ... models zako nyingine ...
    Store,
    Drug,
    StockBatch,
    StockMovement,
    Prescription,
    PrescriptionItem,
    OutpatientVisit,
    ImagingOrder,
    ImagingOrderItem,
    ImagingTest,
    BillingInvoice,
    BillingInvoiceItem,
    BillingPayment,
    Clinic,
    Staff,
    LabOrder,
    LabOrderItem,
    InpatientAdmission,
    Bed,
    SurgeryOrder,
    SurgeryProcedure,
    OutpatientVisit,
    InpatientAdmission,
    BillingInvoice,
    SurgeryOrder,
    SurgeryProcedure,
    InsuranceProvider,
    InsuranceClaim,
)
from .forms import (
    # ...
    StoreForm,
    DrugForm,
    StockBatchForm,
    PrescriptionForm,
    PrescriptionItemFormSet,
    PrescriptionDispenseFormSet,
    ClinicForm,
    ClinicFieldForm,
    ClinicFieldOptionFormSet,
    OutpatientVisitForm,
    ImagingOrderForm,
    ImagingOrderItemFormSet,
    ImagingOrderReportFormSet,
    ImagingTestForm,
    BillingPaymentForm,
    InvoiceFilterForm,
    LabOrderCreateForm,
    InpatientAdmissionForm,
    SurgeryOrderForm,
    SurgeryOrderItemFormSet,
    SurgeryProcedureForm,
    InsuranceProviderForm,
    InsuranceClaimUpdateForm,
)

from .models import SmsMessageLog
from .forms import ManualSmsForm
from .sms_service import (
    send_sms_message,
    build_patient_registration_message,
    build_payment_message,
)


def signup(request):
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password == password2:
            if MyUser.objects.filter(email=email).exists():
                messages.info(request, f"Email {email} Already Taken")
                return redirect('signup')
            elif MyUser.objects.filter(username=username).exists():
                messages.info(request, f"Username {username} Already Taken")
                return redirect('signup')
            else:
                user = MyUser.objects.create_user(username=username, email=email, password=password)
                user.save()
                messages.info(request, 'Registered succesefull.')
                return redirect('signin')
        else:
            messages.info(request, 'The Two Passwords Not Matching')
            return redirect('signup')

    else:
        return render(request, 'web/signup.html')

def signin(request):
    
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = auth.authenticate(email=email, password=password)

        if user is not None:
            auth.login(request, user)
            messages.info(request, 'Loged in succesefull.')
            return redirect('home')
        else:
            messages.info(request, 'Username or password is incorrect')
            return redirect('signin')

    else:
        return render(request, 'web/signin.html')
    
def login_view(request):
    """
    Login page: uses email + password for MyUser.
    Assumes you have an auth backend that accepts email=... in authenticate().
    """
    if request.user.is_authenticated:
        return redirect("web:home")

    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        # If your backend uses username=email, badilisha hapa kuwa username=email
        user = authenticate(request, email=email, password=password)

        if user is not None and user.is_active:
            login(request, user)
            messages.success(request, "Logged in successfully.")
            # support ?next=/something
            next_url = request.GET.get("next")
            if next_url:
                return redirect(next_url)
            return redirect("web:home")
        else:
            messages.error(request, "Invalid email or password.")

    return render(request, "web/login.html")


@login_required(login_url="web:login")
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("web:login")



def _has_field(model, field_name: str) -> bool:
    try:
        model._meta.get_field(field_name)
        return True
    except FieldDoesNotExist:
        return False


@login_required(login_url="web:login")
def home(request):
    today = timezone.localdate()
    week_start = today - timedelta(days=6)  # last 7 days

    # -------------------------
    # PATIENT STATS
    # -------------------------
    total_patients = Patient.objects.filter(is_deleted=False).count()

    # jaribu field zinazowezekana kwenye Patient
    patient_date_field = None
    for f in ["created_at", "registered_at", "date_registered", "created_on"]:
        if _has_field(Patient, f):
            patient_date_field = f
            break

    new_patients_today = 0
    if patient_date_field:
        field_obj = Patient._meta.get_field(patient_date_field)
        if field_obj.get_internal_type() == "DateField":
            new_patients_today = Patient.objects.filter(
                is_deleted=False,
                **{patient_date_field: today},
            ).count()
        else:
            new_patients_today = Patient.objects.filter(
                is_deleted=False,
                **{f"{patient_date_field}__date": today},
            ).count()

    # -------------------------
    # VISITS (OPD/IPD)
    # -------------------------
    today_opd = OutpatientVisit.objects.filter(visit_date=today).count()

    admitted_status = getattr(InpatientAdmission, "STATUS_ADMITTED", "ADMITTED")
    today_ipd = InpatientAdmission.objects.filter(
        admission_date=today,
        status=admitted_status,
    ).count()

    today_visits = today_opd + today_ipd

    admitted_patients = InpatientAdmission.objects.filter(status=admitted_status).count()

    # -------------------------
    # BED OCCUPANCY
    # -------------------------
    bed_qs = Bed.objects.all()
    if _has_field(Bed, "is_active"):
        bed_qs = bed_qs.filter(is_active=True)

    bed_blocked = getattr(Bed, "STATUS_BLOCKED", None)
    if bed_blocked:
        bed_qs = bed_qs.exclude(status=bed_blocked)

    total_beds = bed_qs.count()

    bed_occupied = getattr(Bed, "STATUS_OCCUPIED", "OCCUPIED")
    occupied_beds = bed_qs.filter(status=bed_occupied).count()

    bed_occupancy = 0
    if total_beds > 0:
        bed_occupancy = int(round((occupied_beds / total_beds) * 100))
        
    # -------------------------
    # REVENUE (PAYMENTS)
    # BillingPayment.payment_date ni DateTimeField
    # -------------------------
    today_revenue = (
        BillingPayment.objects.filter(payment_date__date=today, is_void=False)
        .aggregate(total=Coalesce(Sum("amount"), Decimal("0.00")))["total"]
    )

    week_revenue = (
        BillingPayment.objects.filter(
            payment_date__date__gte=week_start,
            payment_date__date__lte=today,
            is_void=False,
        )
        .aggregate(total=Coalesce(Sum("amount"), Decimal("0.00")))["total"]
    )
    # # -------------------------
    # # REVENUE (PAYMENTS)
    # # BillingPayment: payment_date ni DateField kwako
    # # -------------------------
    # today_revenue = (
    #     BillingPayment.objects.filter(payment_date=today, is_void=False)
    #     .aggregate(total=Coalesce(Sum("amount"), Decimal("0.00")))["total"]
    # )

    # week_revenue = (
    #     BillingPayment.objects.filter(payment_date__gte=week_start, payment_date__lte=today, is_void=False)
    #     .aggregate(total=Coalesce(Sum("amount"), Decimal("0.00")))["total"]
    # )

    # -------------------------
    # VISITS CHART (LAST 7 DAYS)
    # -------------------------
    visits_counts = dict(
        OutpatientVisit.objects.filter(visit_date__gte=week_start, visit_date__lte=today)
        .values_list("visit_date")
        .annotate(c=Count("id"))
        .values_list("visit_date", "c")
    )

    chart_labels = []
    chart_data = []
    for i in range(7):
        d = week_start + timedelta(days=i)
        chart_labels.append(d.strftime("%a"))  # Mon, Tue, ...
        chart_data.append(int(visits_counts.get(d, 0)))

    # -------------------------
    # TOP DIAGNOSIS (THIS MONTH)
    # (inategemea OutpatientVisit ina field diagnosis_summary)
    # -------------------------
    top_diagnosis = []
    if _has_field(OutpatientVisit, "diagnosis_summary"):
        month_start = today.replace(day=1)
        diag_texts = (
            OutpatientVisit.objects.filter(visit_date__gte=month_start, visit_date__lte=today)
            .exclude(diagnosis_summary__isnull=True)
            .exclude(diagnosis_summary__exact="")
            .values_list("diagnosis_summary", flat=True)
        )

        counter = {}
        for txt in diag_texts:
            # split by comma/newline/;/|
            parts = [p.strip() for p in re.split(r"[,\n;/|]+", txt) if p.strip()]
            for p in parts:
                key = p[:120]  # safe truncate
                counter[key] = counter.get(key, 0) + 1

        # top 5
        top_diagnosis = [
            {"name": name, "count": count}
            for name, count in sorted(counter.items(), key=lambda x: x[1], reverse=True)[:5]
        ]

    # -------------------------
    # PENDING COUNTS
    # -------------------------
    lab_pending_statuses = []
    for key in ["STATUS_PENDING", "STATUS_ORDERED", "STATUS_IN_PROGRESS"]:
        v = getattr(LabOrder, key, None)
        if v:
            lab_pending_statuses.append(v)
    if not lab_pending_statuses:
        lab_pending_statuses = ["PENDING", "ORDERED", "IN_PROGRESS"]

    pending_lab_orders = LabOrder.objects.filter(status__in=lab_pending_statuses).count()

    imaging_pending_statuses = []
    for key in ["STATUS_PENDING", "STATUS_SCHEDULED", "STATUS_IN_PROGRESS"]:
        v = getattr(ImagingOrder, key, None)
        if v:
            imaging_pending_statuses.append(v)
    if not imaging_pending_statuses:
        imaging_pending_statuses = ["PENDING", "SCHEDULED", "IN_PROGRESS"]

    pending_imaging_orders = ImagingOrder.objects.filter(status__in=imaging_pending_statuses).count()

    pres_pending = getattr(Prescription, "STATUS_PENDING", "PENDING")
    pres_partial = getattr(Prescription, "STATUS_PARTIAL", "PARTIAL")
    pending_prescriptions = Prescription.objects.filter(status__in=[pres_pending, pres_partial]).count()

    pending_claims = 0  # (weka hapa ukishaweka NHIFClaims model)

    # -------------------------
    # RECENT VISITS (FOR YOUR TEMPLATE)
    # -------------------------
    recent_qs = (
        OutpatientVisit.objects.select_related("patient", "clinic")
        .order_by("-visit_date", "-id")[:10]
    )

    recent_visits = []
    for v in recent_qs:
        p = v.patient
        clinic = v.clinic

        # patient display
        full_name = " ".join([x for x in [getattr(p, "first_name", ""), getattr(p, "last_name", "")] if x]).strip()
        if not full_name:
            full_name = str(p)

        patient_no = getattr(p, "patient_number", None) or getattr(p, "patient_id", None) or str(p.pk)

        # doctor display (kama field ipo)
        doc_obj = getattr(v, "doctor", None) or getattr(v, "attending_doctor", None)
        if doc_obj:
            doctor_name = getattr(doc_obj, "get_full_name", None)
            doctor_name = doctor_name() if callable(doctor_name) else str(doc_obj)
        else:
            doctor_name = "—"

        # time display (arrival_time > created_at)
        t = getattr(v, "arrival_time", None)
        if t:
            time_display = t.strftime("%H:%M")
        else:
            created_at = getattr(v, "created_at", None)
            time_display = created_at.strftime("%H:%M") if created_at else "—"

        status_val = str(getattr(v, "status", "")).lower() or "open"

        recent_visits.append({
            "patient_name": full_name,
            "patient_id": patient_no,
            "clinic_name": getattr(clinic, "name", str(clinic)),
            "doctor_name": doctor_name,
            "time_display": time_display,
            "status": status_val,  # template yako inalinganisha "open"/"closed"
        })

    # appointments model hujaonyesha — tuache empty kwa sasa
    upcoming_appointments = []

    context = {
        "total_patients": total_patients,
        "new_patients_today": new_patients_today,

        "today_visits": today_visits,
        "today_opd": today_opd,
        "today_ipd": today_ipd,

        "admitted_patients": admitted_patients,
        "bed_occupancy": bed_occupancy,

        "today_revenue": today_revenue,
        "week_revenue": week_revenue,

        "visits_chart_label": f"{week_start.strftime('%d %b')} - {today.strftime('%d %b %Y')}",
        "visits_chart": {"labels": chart_labels, "data": chart_data},

        "top_diagnosis": top_diagnosis,

        "pending_lab_orders": pending_lab_orders,
        "pending_imaging_orders": pending_imaging_orders,
        "pending_prescriptions": pending_prescriptions,
        "pending_claims": pending_claims,

        "recent_visits": recent_visits,
        "upcoming_appointments": upcoming_appointments,
    }
    return render(request, "web/home.html", context)


@login_required(login_url="web:login")
@permission_required("web.staff_list", raise_exception=True)
def staff_list(request):
    staff_qs = Staff.objects.select_related("department", "role").all()

    q = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")
    department_id = request.GET.get("department", "")
    role_id = request.GET.get("role", "")

    if q:
        staff_qs = staff_qs.filter(
            Q(first_name__icontains=q)
            | Q(last_name__icontains=q)
            | Q(employee_id__icontains=q)
            | Q(email__icontains=q)
            | Q(phone_number__icontains=q)
        )

    if status:
        staff_qs = staff_qs.filter(status=status)

    if department_id:
        staff_qs = staff_qs.filter(department_id=department_id)

    if role_id:
        staff_qs = staff_qs.filter(role_id=role_id)

    staff_qs = staff_qs.order_by("last_name", "first_name")

    context = {
        "staff_list": staff_qs,
        "q": q,
        "status_filter": status,
        "department_filter": department_id,
        "role_filter": role_id,
        "departments": Department.objects.all().order_by("name"),
        "roles": StaffRole.objects.all().order_by("name"),
        "staff_status_choices": Staff.Status.choices,
    }
    return render(request, "web/staff_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.staff_create", raise_exception=True)
def staff_create(request):
    User = get_user_model()

    if request.method == "POST":
        staff_form = StaffForm(request.POST)
        account_form = StaffAccountForm(request.POST)

        if staff_form.is_valid() and account_form.is_valid():
            # 1. Get cleaned data
            staff_email = staff_form.cleaned_data["email"]
            username = account_form.cleaned_data["username"]
            password = account_form.cleaned_data["password1"]

            # 2. Double-check email not used already (for MyUser)
            if User.objects.filter(email__iexact=staff_email).exists():
                staff_form.add_error(
                    "email", "This email is already used for another account."
                )
            else:
                # 3. Create MyUser account
                user = User(
                    email=staff_email,
                    username=username,
                    is_active=True,
                    is_staff=True,      # ana access ya staff
                    is_admin=False,
                    is_superuser=False,
                )
                user.set_password(password)
                user.save()

                # ✅ 3.1 Assign ONE role/group to this user (AFTER user.save())
                role_group = account_form.cleaned_data.get("role_group")  # Group object
                if role_group:
                    user.groups.set([role_group])   # role moja tu
                else:
                    user.groups.clear()             # optional: kama hutaki abaki na roles

                # 4. Create Staff profile linked to this user
                staff = staff_form.save(commit=False)
                staff.user = user
                staff.save()

                messages.success(
                    request,
                    "Staff member and login account created successfully.",
                )
                return redirect("web:staff_detail", pk=staff.pk)
    else:
        staff_form = StaffForm()
        account_form = StaffAccountForm()

    return render(
        request,
        "web/staff_form.html",
        {
            "form": staff_form,
            "account_form": account_form,
            "mode": "create",
        },
    )


@login_required(login_url="web:login")
@permission_required("web.staff_update", raise_exception=True)
def staff_update(request, pk):
    staff = get_object_or_404(Staff, pk=pk)

    if request.method == "POST":
        form = StaffForm(request.POST, instance=staff)
        if form.is_valid():
            form.save()
            messages.success(request, "Staff member updated successfully.")
            return redirect("web:staff_detail", pk=staff.pk)
    else:
        form = StaffForm(instance=staff)

    return render(
        request,
        "web/staff_form.html",
        {"form": form, "mode": "edit", "staff": staff},
    )

@login_required(login_url="web:login")
@permission_required("web.staff_detail", raise_exception=True)
def staff_detail(request, pk):
    staff = get_object_or_404(
        Staff.objects.select_related("department", "role"), pk=pk
    )
    return render(request, "web/staff_detail.html", {"staff": staff})

@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_list(request):
    q = request.GET.get("q", "").strip()
    gender_filter = request.GET.get("gender", "")
    status_filter = request.GET.get("status", "")
    payer_type_filter = request.GET.get("payer_type", "")  # NEW

    patients = Patient.objects.filter(is_deleted=False)

    if q:
        patients = patients.filter(
            Q(patient_number__icontains=q)
            | Q(first_name__icontains=q)
            | Q(last_name__icontains=q)
            | Q(other_names__icontains=q)
            | Q(phone_number__icontains=q)
            | Q(alt_phone_number__icontains=q)
            | Q(email__icontains=q)
            | Q(national_id__icontains=q)
            | Q(nhif_number__icontains=q)  # NEW: search by NHIF
        )

    if gender_filter:
        patients = patients.filter(gender=gender_filter)

    if status_filter:
        patients = patients.filter(status=status_filter)

    if payer_type_filter:
        patients = patients.filter(payer_type=payer_type_filter)

    context = {
        "patients": patients,
        "q": q,
        "gender_filter": gender_filter,
        "status_filter": status_filter,
        "payer_type_filter": payer_type_filter,          # NEW
        "gender_choices": Patient.Gender.choices,
        "patient_status_choices": Patient.Status.choices,
        "payer_type_choices": Patient.PayerType.choices, # NEW
        "total_patients": Patient.objects.filter(is_deleted=False).count(),
        "active_patients": Patient.objects.filter(
            is_deleted=False, status=Patient.Status.ACTIVE
        ).count(),
        # stats kwa payer
        "cash_patients": Patient.objects.filter(
            is_deleted=False, payer_type=Patient.PayerType.CASH
        ).count(),
        "nhif_patients": Patient.objects.filter(
            is_deleted=False, payer_type=Patient.PayerType.NHIF
        ).count(),
    }
    return render(request, "web/patient_list.html", context)

@login_required(login_url="web:login")
@permission_required("web.patient_create", raise_exception=True)
def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save()

            prefs = SystemPreference.get_solo()
            if (
                prefs.sms_enabled
                and prefs.sms_send_on_patient_registration
                and patient.phone_number
            ):
                send_sms_message(
                    phone_number=patient.phone_number,
                    message=build_patient_registration_message(patient),
                    source=SmsMessageLog.SOURCE_PATIENT_REG,
                    recipient_type=SmsMessageLog.RECIPIENT_PATIENT,
                    patient=patient,
                    sent_by=request.user,
                )

            messages.success(request, "Patient registered successfully.")
            return redirect("web:patient_detail", pk=patient.pk)
    else:
        form = PatientForm()

    context = {
        "form": form,
        "mode": "create",
    }
    return render(request, "web/patient_form.html", context)

# @login_required(login_url="web:login")
# @permission_required("web.patient_create", raise_exception=True)
# def patient_create(request):
#     if request.method == "POST":
#         form = PatientForm(request.POST)
#         if form.is_valid():
#             patient = form.save()
#             messages.success(request, "Patient registered successfully.")
#             return redirect("web:patient_detail", pk=patient.pk)
#     else:
#         form = PatientForm()

#     context = {
#         "form": form,
#         "mode": "create",
#     }
#     return render(request, "web/patient_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.patient_update", raise_exception=True)
def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk, is_deleted=False)

    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, "Patient details updated successfully.")
            return redirect("web:patient_detail", pk=patient.pk)
    else:
        form = PatientForm(instance=patient)

    context = {
        "form": form,
        "mode": "update",
        "patient": patient,
    }
    return render(request, "web/patient_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.patient_detail", raise_exception=True)
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk, is_deleted=False)

    # Hapa baadaye tuta-attach visits, bills, lab orders, etc.
    context = {
        "patient": patient,
    }
    return render(request, "web/patient_detail.html", context)


@login_required(login_url="web:login")
@permission_required("web.patient_delete", raise_exception=True)
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk, is_deleted=False)

    if request.method == "POST":
        patient.is_deleted = True
        if patient.status == Patient.Status.ACTIVE:
            patient.status = Patient.Status.INACTIVE
        patient.save()
        messages.success(request, "Patient record deleted (soft delete).")
        return redirect("web:patient_list")

    context = {
        "patient": patient,
    }
    return render(request, "web/patient_confirm_delete.html", context)






# -------------------------
# CLINICS CONFIG
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.clinic_list", raise_exception=True)
def clinic_list(request):
    q = request.GET.get("q", "").strip()
    status_filter = request.GET.get("status", "")

    clinics = Clinic.objects.all()

    if q:
        clinics = clinics.filter(
            Q(name__icontains=q)
            | Q(code__icontains=q)
            | Q(description__icontains=q)
        )

    if status_filter == "active":
        clinics = clinics.filter(is_active=True)
    elif status_filter == "inactive":
        clinics = clinics.filter(is_active=False)

    clinics = clinics.order_by("name")

    context = {
        "clinics": clinics,
        "q": q,
        "status_filter": status_filter,
    }
    return render(request, "web/clinic_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.clinic_create", raise_exception=True)
def clinic_create(request):
    if request.method == "POST":
        form = ClinicForm(request.POST)
        if form.is_valid():
            clinic = form.save()
            messages.success(request, "Clinic created successfully.")
            return redirect("web:clinic_detail", clinic.pk)
    else:
        form = ClinicForm()

    context = {
        "form": form,
        "mode": "create",
    }
    return render(request, "web/clinic_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.clinic_update", raise_exception=True)
def clinic_update(request, pk):
    clinic = get_object_or_404(Clinic, pk=pk)

    if request.method == "POST":
        form = ClinicForm(request.POST, instance=clinic)
        if form.is_valid():
            form.save()
            messages.success(request, "Clinic updated successfully.")
            return redirect("web:clinic_detail", clinic.pk)
    else:
        form = ClinicForm(instance=clinic)

    context = {
        "clinic": clinic,
        "form": form,
        "mode": "update",
    }
    return render(request, "web/clinic_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.clinic_detail", raise_exception=True)
def clinic_detail(request, pk):
    clinic = get_object_or_404(Clinic, pk=pk)
    fields = clinic.fields.all().order_by("order", "name")

    context = {
        "clinic": clinic,
        "fields": fields,
    }
    return render(request, "web/clinic_detail.html", context)


@login_required(login_url="web:login")
@permission_required("web.clinic_delete", raise_exception=True)
def clinic_delete(request, pk):
    """
    Soft delete: tuna-disable clinic badala ya kufuta kabisa.
    Kama unataka kufuta kabisa, badili kwenda clinic.delete().
    """
    clinic = get_object_or_404(Clinic, pk=pk)

    if request.method == "POST":
        clinic.is_active = False
        clinic.save()
        messages.success(request, "Clinic has been deactivated.")
        return redirect("web:clinic_list")

    context = {
        "clinic": clinic,
    }
    return render(request, "web/clinic_confirm_delete.html", context)


# -------------------------
# CLINIC FIELD CONFIG
# -------------------------

from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Clinic, ClinicField
from .forms import ClinicFieldForm, ClinicFieldOptionFormSet


@login_required(login_url="web:login")
@permission_required("web.clinic_field_create", raise_exception=True)
def clinic_field_create(request, clinic_pk):
    clinic = get_object_or_404(Clinic, pk=clinic_pk)
    field = ClinicField(clinic=clinic)

    if request.method == "POST":
        form = ClinicFieldForm(request.POST, instance=field)
        formset = ClinicFieldOptionFormSet(
            request.POST,
            instance=field,
            prefix="options",
        )

        if form.is_valid() and formset.is_valid():
            field = form.save(commit=False)
            field.clinic = clinic
            field.save()

            formset.instance = field
            formset.save()

            # ✅ if not SELECT/MULTIPLE, delete options (keep DB clean)
            if field.field_type not in (ClinicField.FIELD_SELECT, ClinicField.FIELD_MULTIPLE):
                field.options.all().delete()

            messages.success(request, "Clinic field created successfully.")
            return redirect("web:clinic_detail", clinic.pk)
    else:
        form = ClinicFieldForm(instance=field)
        formset = ClinicFieldOptionFormSet(
            instance=field,
            prefix="options",
        )

    context = {
        "clinic": clinic,
        "form": form,
        "formset": formset,
        "mode": "create",
    }
    return render(request, "web/clinic_field_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.clinic_field_update", raise_exception=True)
def clinic_field_update(request, clinic_pk, field_pk):
    clinic = get_object_or_404(Clinic, pk=clinic_pk)
    field = get_object_or_404(ClinicField, pk=field_pk, clinic=clinic)

    if request.method == "POST":
        form = ClinicFieldForm(request.POST, instance=field)
        formset = ClinicFieldOptionFormSet(
            request.POST,
            instance=field,
            prefix="options",
        )

        if form.is_valid() and formset.is_valid():
            field = form.save()
            formset.save()

            # ✅ if not SELECT/MULTIPLE, delete options
            if field.field_type not in (ClinicField.FIELD_SELECT, ClinicField.FIELD_MULTIPLE):
                field.options.all().delete()

            messages.success(request, "Clinic field updated successfully.")
            return redirect("web:clinic_detail", clinic.pk)
    else:
        form = ClinicFieldForm(instance=field)
        formset = ClinicFieldOptionFormSet(
            instance=field,
            prefix="options",
        )

    context = {
        "clinic": clinic,
        "field": field,
        "form": form,
        "formset": formset,
        "mode": "update",
    }
    return render(request, "web/clinic_field_form.html", context)


# @login_required(login_url="web:login")
# @permission_required("web.clinic_field_create", raise_exception=True)
# def clinic_field_create(request, clinic_pk):
#     clinic = get_object_or_404(Clinic, pk=clinic_pk)
#     field = ClinicField(clinic=clinic)

#     if request.method == "POST":
#         form = ClinicFieldForm(request.POST, instance=field)
#         formset = ClinicFieldOptionFormSet(
#             request.POST,
#             instance=field,
#             prefix="options",
#         )

#         if form.is_valid() and formset.is_valid():
#             field = form.save(commit=False)
#             field.clinic = clinic
#             field.save()
#             formset.instance = field
#             formset.save()

#             messages.success(request, "Clinic field created successfully.")
#             return redirect("web:clinic_detail", clinic.pk)
#     else:
#         form = ClinicFieldForm(instance=field)
#         formset = ClinicFieldOptionFormSet(
#             instance=field,
#             prefix="options",
#         )

#     context = {
#         "clinic": clinic,
#         "form": form,
#         "formset": formset,
#         "mode": "create",
#     }
#     return render(request, "web/clinic_field_form.html", context)


# @login_required(login_url="web:login")
# @permission_required("web.clinic_field_update", raise_exception=True)
# def clinic_field_update(request, clinic_pk, field_pk):
#     clinic = get_object_or_404(Clinic, pk=clinic_pk)
#     field = get_object_or_404(ClinicField, pk=field_pk, clinic=clinic)

#     if request.method == "POST":
#         form = ClinicFieldForm(request.POST, instance=field)
#         formset = ClinicFieldOptionFormSet(
#             request.POST,
#             instance=field,
#             prefix="options",
#         )

#         if form.is_valid() and formset.is_valid():
#             form.save()
#             formset.save()
#             messages.success(request, "Clinic field updated successfully.")
#             return redirect("web:clinic_detail", clinic.pk)
#     else:
#         form = ClinicFieldForm(instance=field)
#         formset = ClinicFieldOptionFormSet(
#             instance=field,
#             prefix="options",
#         )

#     context = {
#         "clinic": clinic,
#         "field": field,
#         "form": form,
#         "formset": formset,
#         "mode": "update",
#     }
#     return render(request, "web/clinic_field_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.clinic_field_delete", raise_exception=True)
def clinic_field_delete(request, clinic_pk, field_pk):
    clinic = get_object_or_404(Clinic, pk=clinic_pk)
    field = get_object_or_404(ClinicField, pk=field_pk, clinic=clinic)

    if request.method == "POST":
        field.delete()
        messages.success(request, "Clinic field deleted.")
        return redirect("web:clinic_detail", clinic.pk)

    context = {
        "clinic": clinic,
        "field": field,
    }
    return render(request, "web/clinic_field_confirm_delete.html", context)

from django import forms
from django.core.validators import RegexValidator

def clinicfield_to_formfield(cf):
    common = dict(label=cf.label, required=cf.required, help_text=cf.help_text)

    if cf.field_type == cf.FIELD_TEXT:
        validators = []
        if cf.text_pattern:
            validators.append(RegexValidator(regex=cf.text_pattern, message="Invalid format."))
        return forms.CharField(
            max_length=cf.text_max_length or 255,
            validators=validators,
            widget=forms.TextInput(attrs={"placeholder": cf.placeholder, "class": "form-control form-control-sm"}),
            initial=cf.default_value or None,
            **common
        )

    if cf.field_type == cf.FIELD_TEXTAREA:
        rows = cf.textarea_rows or 3
        return forms.CharField(
            widget=forms.Textarea(attrs={"rows": rows, "placeholder": cf.placeholder, "class": "form-control form-control-sm"}),
            initial=cf.default_value or None,
            **common
        )

    if cf.field_type in (cf.FIELD_INTEGER, cf.FIELD_DECIMAL):
        attrs = {"class": "form-control form-control-sm"}
        if cf.step:
            attrs["step"] = str(cf.step)
        return (forms.IntegerField if cf.field_type == cf.FIELD_INTEGER else forms.DecimalField)(
            min_value=int(cf.min_value) if (cf.min_value is not None and cf.field_type == cf.FIELD_INTEGER) else cf.min_value,
            max_value=int(cf.max_value) if (cf.max_value is not None and cf.field_type == cf.FIELD_INTEGER) else cf.max_value,
            widget=forms.NumberInput(attrs=attrs),
            initial=cf.default_value or None,
            **common
        )

    if cf.field_type == cf.FIELD_DATE:
        attrs = {"type": "date", "class": "form-control form-control-sm"}
        if cf.min_date: attrs["min"] = cf.min_date.isoformat()
        if cf.max_date: attrs["max"] = cf.max_date.isoformat()
        return forms.DateField(widget=forms.DateInput(attrs=attrs), initial=cf.default_value or None, **common)

    if cf.field_type == cf.FIELD_CHECKBOX:
        return forms.BooleanField(required=False, initial=(cf.default_value.lower() in ["1","true","yes","on"]), **common)

    if cf.field_type in (cf.FIELD_SELECT, cf.FIELD_MULTIPLE):
        choices = [(o.value, o.label) for o in cf.options.all().order_by("order", "id")]
        if cf.allow_other:
            choices.append(("__other__", cf.other_label or "Other"))
        FieldClass = forms.MultipleChoiceField if cf.field_type == cf.FIELD_MULTIPLE else forms.ChoiceField
        WidgetClass = forms.SelectMultiple if cf.field_type == cf.FIELD_MULTIPLE else forms.Select
        return FieldClass(
            choices=choices,
            widget=WidgetClass(attrs={"class": "form-select form-select-sm"}),
            initial=cf.default_value or None,
            **common
        )

    return forms.CharField(widget=forms.TextInput(attrs={"class": "form-control form-control-sm"}), **common)

# -------------------------
# OPD VISITS (QUEUES + FORMS)
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.opd_visit_list", raise_exception=True)
def opd_visit_list(request):
    """
    Global OPD list – unaweza kuchuja kwa clinic, status, tarehe na search.
    """
    clinic_id = request.GET.get("clinic")
    status_filter = request.GET.get("status", "")
    date_str = request.GET.get("date", "")
    q = request.GET.get("q", "").strip()

    visits = OutpatientVisit.objects.select_related("clinic", "patient")

    if clinic_id:
        visits = visits.filter(clinic_id=clinic_id)

    if status_filter:
        visits = visits.filter(status=status_filter)

    if date_str:
        try:
            date = timezone.datetime.strptime(date_str, "%Y-%m-%d").date()
            visits = visits.filter(visit_date=date)
        except ValueError:
            pass

    if q:
        # Kwa usalama, tuna-search ID ya patient na chief complaint
        visits = visits.filter(
            Q(chief_complaint__icontains=q)
            | Q(patient__pk__icontains=q)
        )

    visits = visits.order_by("-visit_date", "-id")

    context = {
        "visits": visits,
        "clinics": Clinic.objects.filter(is_active=True).order_by("name"),
        "status_choices": OutpatientVisit.STATUS_CHOICES,
        "clinic_filter": clinic_id,
        "status_filter": status_filter,
        "date_filter": date_str,
        "q": q,
    }
    return render(request, "web/visit_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.opd_today_queue", raise_exception=True)
def opd_today_queue(request, clinic_pk):
    """
    Queue ya leo ya clinic husika (kwa daktari / nurse).
    """
    clinic = get_object_or_404(Clinic, pk=clinic_pk, is_active=True)
    today = timezone.localdate()

    visits = (
        OutpatientVisit.objects.select_related("patient")
        .filter(clinic=clinic, visit_date=today)
        .order_by("arrival_time", "id")
    )

    context = {
        "clinic": clinic,
        "visits": visits,
        "today": today,
    }
    return render(request, "web/visit_queue_today.html", context)

@login_required(login_url="web:login")
@permission_required("web.visit_register", raise_exception=True)
def visit_register(request):
    """
    Step 1: user anachagua clinic.
    Baada ya kuchagua, tuna-redirect kwenda OPD visit create ya hiyo clinic.
    """
    clinics = Clinic.objects.filter(is_active=True).order_by("name")

    # Kama hospital ina clinic moja tu, mpeleke moja kwa moja kwenye form
    if clinics.count() == 1:
        clinic = clinics.first()
        return redirect("web:opd_visit_create", clinic_pk=clinic.pk)

    # Kama kuna ?clinic=ID kwenye URL, mpeleke moja kwa moja
    clinic_id = request.GET.get("clinic")
    if clinic_id:
        return redirect("web:opd_visit_create", clinic_pk=clinic_id)

    context = {
        "clinics": clinics,
    }
    return render(request, "web/visit_register_select_clinic.html", context)

@login_required(login_url="web:login")
@permission_required("web.visit_register", raise_exception=True)
def opd_visit_create(request, clinic_pk):
    clinic = get_object_or_404(Clinic, pk=clinic_pk, is_active=True)
    can_exam = request.user.has_perm("web.clinic_examination")

    if request.method == "POST":
        form = OutpatientVisitForm(
            request.POST,
            clinic=clinic,
            consultation_locked=False,
        )
        eye_form = OphthalmologyExamForm(request.POST)

        form_valid = form.is_valid()
        eye_form_valid = eye_form.is_valid() if can_exam else True

        if form_valid and eye_form_valid:
            visit = form.save(commit=False)
            visit.clinic = clinic
            visit.created_by = request.user

            patient = visit.patient
            patient_payer = getattr(patient, "payer_type", None)

            if patient_payer == BillingInvoice.PAYER_NHIF:
                payer_type = BillingInvoice.PAYER_NHIF
            else:
                payer_type = BillingInvoice.PAYER_CASH

            if hasattr(visit, "can_see_doctor"):
                visit.can_see_doctor = False

            visit.save()

            if can_exam:
                eye_exam = eye_form.save(commit=False)
                eye_exam.visit = visit
                eye_exam.save()

            consultation_fee = form.cleaned_data.get("consultation_amount")
            if consultation_fee in [None, ""]:
                consultation_fee = getattr(clinic, "consultation_fee", Decimal("0.00"))

            if not isinstance(consultation_fee, Decimal):
                try:
                    consultation_fee = Decimal(str(consultation_fee))
                except Exception:
                    consultation_fee = Decimal("0.00")

            invoice = BillingInvoice.create_for_opd_visit(
                visit=visit,
                created_by=request.user,
                amount=consultation_fee,
                payer_type=payer_type,
            )

            if invoice.total_amount > 0:
                if payer_type == BillingInvoice.PAYER_NHIF:
                    messages.success(
                        request,
                        "Eye clinic visit recorded. Please process NHIF authorization/payment before continuing."
                    )
                else:
                    messages.success(
                        request,
                        "Eye clinic visit recorded. Please complete the consultation payment before continuing."
                    )
                return redirect("web:invoice_detail", invoice.pk)

            if hasattr(visit, "can_see_doctor"):
                visit.can_see_doctor = True
                visit.save(update_fields=["can_see_doctor", "updated_at"])

            messages.success(request, "Eye clinic visit recorded successfully.")
            return redirect("web:opd_visit_detail", visit.pk)
    else:
        form = OutpatientVisitForm(
            clinic=clinic,
            consultation_locked=False,
            initial={"visit_date": timezone.localdate()},
        )
        eye_form = OphthalmologyExamForm()

    context = {
        "clinic": clinic,
        "form": form,
        "eye_form": eye_form,
        "mode": "create",
        "can_clinic_examination": can_exam,
        "consultation_locked": False,
    }
    return render(request, "web/visit_form.html", context)

# @login_required(login_url="web:login")
# @permission_required("web.opd_visit_create", raise_exception=True)
# def opd_visit_create(request, clinic_pk):
#     clinic = get_object_or_404(Clinic, pk=clinic_pk, is_active=True)

#     if request.method == "POST":
#         form = OutpatientVisitForm(request.POST, clinic=clinic)
#         eye_form = OphthalmologyExamForm(request.POST)

#         if form.is_valid() and eye_form.is_valid():
#             visit = form.save(commit=False)
#             visit.clinic = clinic
#             visit.created_by = request.user

#             patient = visit.patient
#             patient_payer = getattr(patient, "payer_type", None)

#             if patient_payer == BillingInvoice.PAYER_NHIF:
#                 payer_type = BillingInvoice.PAYER_NHIF
#             else:
#                 payer_type = BillingInvoice.PAYER_CASH

#             if hasattr(visit, "can_see_doctor"):
#                 visit.can_see_doctor = False

#             visit.save()

#             eye_exam = eye_form.save(commit=False)
#             eye_exam.visit = visit
#             eye_exam.save()

#             consultation_fee = form.cleaned_data.get("consultation_amount")
#             if consultation_fee in [None, ""]:
#                 consultation_fee = getattr(clinic, "consultation_fee", Decimal("0.00"))

#             if not isinstance(consultation_fee, Decimal):
#                 try:
#                     consultation_fee = Decimal(str(consultation_fee))
#                 except Exception:
#                     consultation_fee = Decimal("0.00")

#             invoice = BillingInvoice.create_for_opd_visit(
#                 visit=visit,
#                 created_by=request.user,
#                 amount=consultation_fee,
#                 payer_type=payer_type,
#             )

#             if invoice.total_amount > 0:
#                 if payer_type == BillingInvoice.PAYER_NHIF:
#                     messages.success(
#                         request,
#                         "Eye clinic visit recorded. Please process NHIF authorization/payment before continuing."
#                     )
#                 else:
#                     messages.success(
#                         request,
#                         "Eye clinic visit recorded. Please complete the consultation payment before continuing."
#                     )
#                 return redirect("web:invoice_detail", invoice.pk)
#             else:
#                 if hasattr(visit, "can_see_doctor"):
#                     visit.can_see_doctor = True
#                     visit.save(update_fields=["can_see_doctor", "updated_at"])

#                 messages.success(
#                     request,
#                     "Eye clinic visit recorded successfully."
#                 )
#                 return redirect("web:opd_visit_detail", visit.pk)
#     else:
#         form = OutpatientVisitForm(
#             clinic=clinic,
#             initial={"visit_date": timezone.localdate()},
#         )
#         eye_form = OphthalmologyExamForm()

#     context = {
#         "clinic": clinic,
#         "form": form,
#         "eye_form": eye_form,
#         "mode": "create",
#     }
#     return render(request, "web/visit_form.html", context)



@login_required(login_url="web:login")
@permission_required("web.visit_register", raise_exception=True)
def opd_visit_update(request, pk):
    visit = get_object_or_404(OutpatientVisit, pk=pk)
    clinic = visit.clinic
    eye_exam_instance = getattr(visit, "eye_exam", None)
    can_exam = request.user.has_perm("web.clinic_examination")

    consult_invoice = (
        BillingInvoice.objects
        .filter(opd_visit=visit)
        .exclude(status=BillingInvoice.STATUS_CANCELLED)
        .order_by("-id")
        .first()
    )

    consultation_locked = bool(
        consult_invoice and consult_invoice.status == BillingInvoice.STATUS_PAID
    )

    if request.method == "POST":
        form = OutpatientVisitForm(
            request.POST,
            instance=visit,
            clinic=clinic,
            consultation_locked=consultation_locked,
        )
        eye_form = OphthalmologyExamForm(request.POST, instance=eye_exam_instance)

        form_valid = form.is_valid()
        eye_form_valid = eye_form.is_valid() if can_exam else True

        if form_valid and eye_form_valid:
            visit = form.save()

            if can_exam:
                eye_exam = eye_form.save(commit=False)
                eye_exam.visit = visit
                eye_exam.save()

            messages.success(request, "Eye clinic visit updated successfully.")
            return redirect("web:opd_visit_detail", visit.pk)
    else:
        form = OutpatientVisitForm(
            instance=visit,
            clinic=clinic,
            consultation_locked=consultation_locked,
        )
        eye_form = OphthalmologyExamForm(instance=eye_exam_instance)

    context = {
        "visit": visit,
        "clinic": clinic,
        "form": form,
        "eye_form": eye_form,
        "mode": "update",
        "can_clinic_examination": can_exam,
        "consultation_locked": consultation_locked,
    }
    return render(request, "web/visit_form.html", context)



@login_required(login_url="web:login")
@permission_required("web.opd_visit_delete", raise_exception=True)
def opd_visit_delete(request, pk):
    visit = get_object_or_404(OutpatientVisit, pk=pk)

    if request.method == "POST":
        clinic_id = visit.clinic_id
        visit.delete()
        messages.success(request, "OPD visit deleted.")
        return redirect("web:opd_visit_list")

    context = {
        "visit": visit,
    }
    return render(request, "web/visit_confirm_delete.html", context)


@login_required(login_url="web:login")
@permission_required("web.opd_visit_triage_edit", raise_exception=True)
def opd_visit_triage_edit(request, pk):
    """
    Fomu maalum ya kujaza / ku-update:
    - doctor
    - triage nurse
    - emergency
    - vitals
    """
    visit = get_object_or_404(OutpatientVisit, pk=pk)

    if request.method == "POST":
        form = OutpatientVisitTriageForm(request.POST, instance=visit)
        if form.is_valid():
            form.save()  # hapa updated_at pia itaboreshwa auto_now=True
            messages.success(request, "Triage & vitals updated successfully.")
            return redirect("web:opd_visit_detail", visit.pk)
    else:
        form = OutpatientVisitTriageForm(instance=visit)

    context = {
        "visit": visit,
        "form": form,
        "mode": "update",
    }
    return render(request, "web/visit_triage_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.opd_visit_triage_clear", raise_exception=True)
def opd_visit_triage_clear(request, pk):
    """
    Kusafisha taarifa za triage & vitals za visit hii.
    """
    visit = get_object_or_404(OutpatientVisit, pk=pk)

    if request.method == "POST":
        visit.doctor = None
        visit.triage_nurse = None
        visit.is_emergency = False
        visit.height_cm = None
        visit.weight_kg = None
        visit.temperature_c = None
        visit.pulse_rate = None
        visit.respiratory_rate = None
        visit.bp_systolic = None
        visit.bp_diastolic = None
        visit.spo2 = None
        visit.rbs_mmol_l = None
        visit.save()

        messages.success(request, "Triage & vitals cleared successfully.")
        return redirect("web:opd_visit_detail", visit.pk)

    context = {"visit": visit}
    return render(request, "web/visit_triage_confirm_clear.html", context)

@login_required(login_url="web:login")
@permission_required("web.opd_visit_clinical_edit", raise_exception=True)
def opd_visit_clinical_edit(request, pk):
    """
    Ku–edit diagnosis_summary na clinical_notes kwa OPD visit husika.
    Baada ya kusave, inarudisha user kwenye visit_detail page.
    """
    visit = get_object_or_404(
        OutpatientVisit.objects.select_related("clinic", "patient"),
        pk=pk,
    )

    if request.method == "POST":
        form = OutpatientVisitClinicalForm(request.POST, instance=visit)
        if form.is_valid():
            form.save()  # updated_at pia itaboreshwa hapa
            messages.success(request, "Clinical notes updated successfully.")
            return redirect("web:opd_visit_detail", visit.pk)
    else:
        form = OutpatientVisitClinicalForm(instance=visit)

    context = {
        "visit": visit,
        "form": form,
    }
    return render(request, "web/visit_clinical.html", context)


@login_required(login_url="web:login")
@permission_required("web.opd_visit_detail", raise_exception=True)
def opd_visit_detail(request, pk):
    visit = get_object_or_404(
        OutpatientVisit.objects.select_related("clinic", "patient"),
        pk=pk,
    )

    dynamic_values = (
        visit.dynamic_values.select_related("field")
        .order_by("field__order", "field__name")
    )

    lab_orders = (
        visit.lab_orders
        .select_related("patient")
        .prefetch_related("items__test")
        .order_by("-created_at")
    )

    imaging_orders = (
        visit.imaging_orders
        .select_related("patient")
        .prefetch_related("items__test")
        .order_by("-created_at")
    )

    prescriptions = (
        Prescription.objects
        .filter(visit=visit)
        .prefetch_related("items__drug")
        .order_by("-created_at")
    )

    # 🔴 Surgery orders (tunategemea OutpatientVisit ina related_name='surgery_orders')
    surgery_orders = (
        visit.surgery_orders
        .select_related("patient")
        .prefetch_related("items__procedure")
        .order_by("-created_at")
    )

    consult_invoice = (
        BillingInvoice.objects
        .filter(opd_visit=visit, source=BillingInvoice.SOURCE_OPD)
        .order_by("-created_at")
        .first()
    )

    # ✅ Admission request linked to this visit
    admission = getattr(visit, "admission_request", None)
    eye_exam = getattr(visit, "eye_exam", None)

    # Deposit invoice kama ipo (SOURCE_ADMISSION_DEPOSIT)
    deposit_invoice = None
    if admission:
        deposit_invoice = (
            BillingInvoice.objects
            .filter(
                admission=admission,
                source=BillingInvoice.SOURCE_ADMISSION_DEPOSIT,
            )
            .order_by("-created_at")
            .first()
        )

    context = {
        "visit": visit,
        "clinic": visit.clinic,
        "dynamic_values": dynamic_values,
        "lab_orders": lab_orders,
        "imaging_orders": imaging_orders,
        "prescriptions": prescriptions,
        "surgery_orders": surgery_orders,
        "consult_invoice": consult_invoice,
        "admission": admission,
        "deposit_invoice": deposit_invoice,
        "eye_exam": eye_exam,
    }
    return render(request, "web/visit_detail.html", context)



# -------------------------
# IPD / WARDS
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.ward_list", raise_exception=True)
def ward_list(request):
    q = request.GET.get("q", "").strip()
    status_filter = request.GET.get("status", "")

    wards = Ward.objects.all().prefetch_related("beds")

    if q:
        wards = wards.filter(
            Q(name__icontains=q)
            | Q(code__icontains=q)
            | Q(description__icontains=q)
        )

    if status_filter == "active":
        wards = wards.filter(is_active=True)
    elif status_filter == "inactive":
        wards = wards.filter(is_active=False)

    wards = wards.order_by("name")

    context = {
        "wards": wards,
        "q": q,
        "status_filter": status_filter,
    }
    return render(request, "web/ward_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.ward_create", raise_exception=True)
def ward_create(request):
    if request.method == "POST":
        form = WardForm(request.POST)
        if form.is_valid():
            ward = form.save()
            messages.success(request, "Ward created successfully.")
            return redirect("web:ward_detail", ward.pk)
    else:
        form = WardForm()

    context = {
        "form": form,
        "mode": "create",
    }
    return render(request, "web/ward_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.ward_update", raise_exception=True)
def ward_update(request, pk):
    ward = get_object_or_404(Ward, pk=pk)

    if request.method == "POST":
        form = WardForm(request.POST, instance=ward)
        if form.is_valid():
            form.save()
            messages.success(request, "Ward updated successfully.")
            return redirect("web:ward_detail", ward.pk)
    else:
        form = WardForm(instance=ward)

    context = {
        "ward": ward,
        "form": form,
        "mode": "update",
    }
    return render(request, "web/ward_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.ward_detail", raise_exception=True)
def ward_detail(request, pk):
    ward = get_object_or_404(Ward, pk=pk)
    beds = ward.beds.all().order_by("number")

    context = {
        "ward": ward,
        "beds": beds,
    }
    return render(request, "web/ward_detail.html", context)


@login_required(login_url="web:login")
@permission_required("web.ward_delete", raise_exception=True)
def ward_delete(request, pk):
    """
    Soft delete – tuna-deactivate ward na beds zake.
    """
    ward = get_object_or_404(Ward, pk=pk)

    if request.method == "POST":
        ward.is_active = False
        ward.save(update_fields=["is_active"])
        ward.beds.update(is_active=False)
        messages.success(request, "Ward has been deactivated.")
        return redirect("web:ward_list")

    context = {
        "ward": ward,
    }
    return render(request, "web/ward_confirm_delete.html", context)


# -------------------------
# BEDS
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.bed_create", raise_exception=True)
def bed_create(request, ward_pk):
    ward = get_object_or_404(Ward, pk=ward_pk)

    if request.method == "POST":
        form = BedForm(request.POST)
        if form.is_valid():
            bed = form.save(commit=False)
            bed.ward = ward
            bed.save()
            messages.success(request, "Bed created successfully.")
            return redirect("web:ward_detail", ward.pk)
    else:
        form = BedForm()

    context = {
        "ward": ward,
        "form": form,
        "mode": "create",
    }
    return render(request, "web/bed_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.bed_update", raise_exception=True)
def bed_update(request, pk):
    bed = get_object_or_404(Bed, pk=pk)
    ward = bed.ward

    if request.method == "POST":
        form = BedForm(request.POST, instance=bed)
        if form.is_valid():
            form.save()
            messages.success(request, "Bed updated successfully.")
            return redirect("web:ward_detail", ward.pk)
    else:
        form = BedForm(instance=bed)

    context = {
        "ward": ward,
        "bed": bed,
        "form": form,
        "mode": "update",
    }
    return render(request, "web/bed_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.bed_delete", raise_exception=True)
def bed_delete(request, pk):
    bed = get_object_or_404(Bed, pk=pk)
    ward = bed.ward

    if request.method == "POST":
        # soft delete
        bed.is_active = False
        bed.status = Bed.STATUS_BLOCKED
        bed.save(update_fields=["is_active", "status"])
        messages.success(request, "Bed has been blocked/deactivated.")
        return redirect("web:ward_detail", ward.pk)

    context = {
        "ward": ward,
        "bed": bed,
    }
    return render(request, "web/bed_confirm_delete.html", context)

# -------------------------
# IPD / ADMISSIONS
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.admission_list", raise_exception=True)
def admission_list(request):
    """
    Orodha ya wagonjwa waliolazwa / waliowahi kulazwa.
    """
    ward_id = request.GET.get("ward")
    status_filter = request.GET.get("status", "ADMITTED")
    date_str = request.GET.get("date", "")
    q = request.GET.get("q", "").strip()

    admissions = (
        InpatientAdmission.objects
        .select_related("patient", "ward", "bed", "attending_doctor")
    )

    if ward_id:
        admissions = admissions.filter(ward_id=ward_id)

    if status_filter:
        admissions = admissions.filter(status=status_filter)

    if date_str:
        try:
            d = timezone.datetime.strptime(date_str, "%Y-%m-%d").date()
            admissions = admissions.filter(admission_date=d)
        except ValueError:
            pass

    if q:
        # Search by patient pk / name (assume patient model ina fields muhimu)
        admissions = admissions.filter(
            Q(patient__first_name__icontains=q)
            | Q(patient__last_name__icontains=q)
            | Q(patient__pk__icontains=q)
        )

    admissions = admissions.order_by("-admission_date", "-admission_time", "-pk")

    context = {
        "admissions": admissions,
        "wards": Ward.objects.filter(is_active=True).order_by("name"),
        "ward_filter": ward_id,
        "status_filter": status_filter,
        "date_filter": date_str,
        "q": q,
        "status_choices": InpatientAdmission.STATUS_CHOICES,
    }
    return render(request, "web/admission_list.html", context)

# views.py
@login_required(login_url="web:login")
@permission_required("web.admission_create", raise_exception=True)
def admission_create(request):
    initial = {
        "admission_date": timezone.localdate(),
        "admission_time": timezone.localtime().time().replace(microsecond=0),
    }

    patient_id = request.GET.get("patient")
    ward_id = request.GET.get("ward")

    if patient_id:
        initial["patient"] = patient_id
    if ward_id:
        initial["ward"] = ward_id

    if request.method == "POST":
        form = InpatientAdmissionForm(request.POST)
        if form.is_valid():
            admission = form.save(commit=False)

            # ✅ sasa create = REQUESTED tu (no invoice)
            admission.status = InpatientAdmission.STATUS_REQUESTED
            admission.created_by = request.user
            admission.save()
            form.save_m2m()

            messages.success(request, "Admission request saved. Complete details in update to admit and create deposit invoice.")
            return redirect("web:admission_update", admission.pk)
    else:
        form = InpatientAdmissionForm(initial=initial)

    return render(request, "web/admission_form.html", {"form": form, "mode": "create"})


@login_required(login_url="web:login")
@permission_required("web.admission_update", raise_exception=True)
def admission_update(request, pk):
    admission = get_object_or_404(InpatientAdmission, pk=pk)
    old_bed_id = admission.bed_id
    old_status = admission.status

    if request.method == "POST":
        form = InpatientAdmissionForm(request.POST, instance=admission)
        if form.is_valid():
            admission = form.save(commit=False)

            # ✅ ukishamalizia update, tunam-set ADMITTED (kama alikuwa REQUESTED)
            if old_status == InpatientAdmission.STATUS_REQUESTED:
                admission.status = InpatientAdmission.STATUS_ADMITTED

            admission.save()
            form.save_m2m()

            # ✅ bed status handling
            if admission.status == InpatientAdmission.STATUS_DISCHARGED:
                # discharge -> bed becomes available
                if admission.bed_id:
                    Bed.objects.filter(pk=admission.bed_id).update(status=Bed.STATUS_AVAILABLE)

            else:
                # admitted/active -> occupy bed if set
                if old_bed_id and old_bed_id != admission.bed_id:
                    Bed.objects.filter(pk=old_bed_id).update(status=Bed.STATUS_AVAILABLE)

                if admission.bed_id:
                    Bed.objects.filter(pk=admission.bed_id).update(status=Bed.STATUS_OCCUPIED)

            # ✅ CREATE DEPOSIT INVOICE HERE (only once)
            # (hakikisha una SOURCE_ADMISSION_DEPOSIT na create_for_admission_deposit method)
            already_has_deposit_invoice = BillingInvoice.objects.filter(
                admission=admission,
                source=BillingInvoice.SOURCE_IPD,
            ).exists()

            if (admission.status == InpatientAdmission.STATUS_ADMITTED) and (not already_has_deposit_invoice):
                # payer type from patient
                patient_payer = getattr(admission.patient, "payer_type", None)
                payer_type = BillingInvoice.PAYER_NHIF if patient_payer == BillingInvoice.PAYER_NHIF else BillingInvoice.PAYER_CASH

                # deposit amount: form -> ward.default_deposit_amount -> 0
                deposit_amount = form.cleaned_data.get("deposit_amount")
                if deposit_amount in [None, ""]:
                    deposit_amount = getattr(admission.ward, "default_deposit_amount", Decimal("0.00")) if admission.ward else Decimal("0.00")

                try:
                    deposit_amount = Decimal(str(deposit_amount or "0.00"))
                except Exception:
                    deposit_amount = Decimal("0.00")

                invoice = BillingInvoice.create_for_admission_deposit(
                    admission=admission,
                    created_by=request.user,
                    amount=deposit_amount,
                    payer_type=payer_type,
                )

                if invoice.total_amount > 0:
                    messages.success(request, "Admission updated. Deposit invoice created. Please proceed to billing.")
                    return redirect("web:invoice_detail", invoice.pk)

            messages.success(request, "Admission updated successfully.")
            return redirect("web:admission_detail", admission.pk)
    else:
        form = InpatientAdmissionForm(instance=admission)

    return render(request, "web/admission_form.html", {"admission": admission, "form": form, "mode": "update"})




@login_required(login_url="web:login")
@permission_required("web.request_admission_from_visit", raise_exception=True)
@require_POST
def request_admission_from_visit(request, pk):
    visit = get_object_or_404(
        OutpatientVisit.objects.select_related("clinic", "patient"),
        pk=pk,
    )

    # (Optional) kama unataka admission request iruhusiwe tu baada ya consult payment kuwa PAID
    consult_invoice = (
        BillingInvoice.objects
        .filter(opd_visit=visit, source=BillingInvoice.SOURCE_OPD)
        .order_by("-created_at")
        .first()
    )
    if not consult_invoice or consult_invoice.status != "PAID":
        messages.warning(request, "Consultation payment pending. Complete payment before requesting admission.")
        return redirect("web:opd_visit_detail", visit.pk)

    admission, created = InpatientAdmission.objects.get_or_create(
        opd_visit=visit,
        defaults={
            "patient": visit.patient,
            "status": InpatientAdmission.STATUS_REQUESTED,
            "created_by": request.user,
            "admission_date": timezone.localdate(),
            "admission_time": timezone.localtime().time().replace(microsecond=0),
        },
    )

    if created:
        messages.success(request, "Admission requested successfully. Now complete admission details from admission update.")
    else:
        messages.info(request, "Admission request already exists for this visit.")

    return redirect("web:opd_visit_detail", visit.pk)


@login_required(login_url="web:login")
@permission_required("web.admission_detail", raise_exception=True)
def admission_detail(request, pk):
    admission = get_object_or_404(
        InpatientAdmission.objects.select_related(
            "patient", "ward", "bed", "attending_doctor", "primary_nurse"
        ),
        pk=pk,
    )

    # Deposit invoice ya admission hii (SOURCE_IPD)
    deposit_invoice = (
        admission.billing_invoices
        .filter(source=BillingInvoice.SOURCE_IPD)
        .order_by("-created_at")
        .first()
    )

    context = {
        "admission": admission,
        "deposit_invoice": deposit_invoice,
    }
    return render(request, "web/admission_detail.html", context)



@login_required(login_url="web:login")
@permission_required("web.admission_discharge", raise_exception=True)
def admission_discharge(request, pk):
    """
    Kutoka kwa mgonjwa (discharge) – frees the bed.
    """
    admission = get_object_or_404(InpatientAdmission, pk=pk)

    if request.method == "POST":
        if admission.status != InpatientAdmission.STATUS_ADMITTED:
            messages.warning(request, "This admission is not currently active.")
            return redirect("web:admission_detail", admission.pk)

        now = timezone.localtime()
        admission.status = InpatientAdmission.STATUS_DISCHARGED
        if not admission.discharge_date:
            admission.discharge_date = now.date()
        if not admission.discharge_time:
            admission.discharge_time = now.time().replace(microsecond=0)
        admission.save()

        # Free the bed
        if admission.bed:
            admission.bed.status = Bed.STATUS_AVAILABLE
            admission.bed.save(update_fields=["status"])

        messages.success(request, "Patient discharged successfully.")
        return redirect("web:admission_detail", admission.pk)

    context = {
        "admission": admission,
    }
    return render(request, "web/admission_discharge_confirm.html", context)

@login_required(login_url="web:login")
@permission_required("web.admission_discharged_list", raise_exception=True)
def admission_discharged_list(request):
    """
    Orodha ya admissions zote ambazo zimesha-discharge (history).
    Ina filters: search, ward, date range.
    """
    from .models import InpatientAdmission, Ward  # kwa uhakika

    q = request.GET.get("q", "").strip()
    ward_id = request.GET.get("ward", "")
    date_from_str = request.GET.get("from", "")
    date_to_str = request.GET.get("to", "")

    # Admissions zote zenye status DISCHARGED au zenye discharge_date
    admissions = InpatientAdmission.objects.select_related("patient", "ward", "bed").filter(
        status=InpatientAdmission.STATUS_DISCHARGED  # hakikisha constant hii ipo kwenye model
    )

    # Filter kwa ward
    if ward_id:
        admissions = admissions.filter(ward_id=ward_id)

    # Date range (discharge_date)
    if date_from_str:
        try:
            date_from = datetime.datetime.strptime(date_from_str, "%Y-%m-%d").date()
            admissions = admissions.filter(discharge_date__gte=date_from)
        except ValueError:
            pass

    if date_to_str:
        try:
            date_to = datetime.datetime.strptime(date_to_str, "%Y-%m-%d").date()
            admissions = admissions.filter(discharge_date__lte=date_to)
        except ValueError:
            pass

    # Search (tunatumia id tu kwa usalama, unaweza kupanua kulingana na fields za Patient)
    if q:
        admissions = admissions.filter(
            Q(id__icontains=q) | Q(patient__pk__icontains=q)
        )

    admissions = admissions.order_by("-discharge_date", "-discharge_time", "-pk")

    context = {
        "admissions": admissions,
        "wards": Ward.objects.filter(is_active=True).order_by("name"),
        "ward_filter": ward_id,
        "q": q,
        "from_filter": date_from_str,
        "to_filter": date_to_str,
    }
    return render(request, "web/admission_discharged_list.html", context)

# -------------------------
# LABORATORY – ORDERS
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.lab_order_list", raise_exception=True)
def lab_order_list(request):
    status = request.GET.get("status", "")
    date_str = request.GET.get("date", "")
    q = request.GET.get("q", "").strip()

    orders = LabOrder.objects.select_related(
        "patient",
        "clinic",
        "visit",
        "ordering_clinician",
    ).prefetch_related("items__test")

    if status:
        orders = orders.filter(status=status)

    if date_str:
        try:
            d = timezone.datetime.strptime(date_str, "%Y-%m-%d").date()
            orders = orders.filter(created_at__date=d)
        except ValueError:
            pass

    if q:
        orders = orders.filter(
            Q(patient__first_name__icontains=q)
            | Q(patient__last_name__icontains=q)
            | Q(patient__patient_id__icontains=q)
        )

    orders = orders.order_by("-created_at")

    context = {
        "orders": orders,
        "status_choices": LabOrder.STATUS_CHOICES,
        "status_filter": status,
        "date_filter": date_str,
        "q": q,
    }
    return render(request, "web/order_list.html", context)

@login_required(login_url="web:login")
@permission_required("web.lab_order_create", raise_exception=True)
def lab_order_create(request):
    from .models import OutpatientVisit  # avoid circular import

    initial = {}
    visit_obj = None

    visit_id = request.GET.get("visit")
    if visit_id:
        visit_obj = get_object_or_404(
            OutpatientVisit.objects.select_related("patient", "clinic"),
            pk=visit_id,
        )
        initial["patient"] = visit_obj.patient
        initial["clinic"] = visit_obj.clinic
        initial["visit"] = visit_obj

        # ✅ GATE: lazima consultation invoice iwe PAID (si PARTIAL)
        has_paid_consult = BillingInvoice.objects.filter(
            opd_visit=visit_obj,
            source=BillingInvoice.SOURCE_OPD,
            status=BillingInvoice.STATUS_PAID,
        ).exists()

        if not has_paid_consult:
            messages.warning(
                request,
                "Consultation fee ya visit hii haijalipwa bado. "
                "Tafadhali kamilisha malipo ya consultation kabla ya kuagiza vipimo."
            )
            invoice = BillingInvoice.objects.filter(
                opd_visit=visit_obj,
                source=BillingInvoice.SOURCE_OPD,
            ).order_by("-created_at").first()

            if invoice:
                return redirect("web:invoice_detail", invoice.pk)
            return redirect("web:opd_visit_detail", visit_obj.pk)

    if request.method == "POST":
        form = LabOrderCreateForm(request.POST, user=request.user)
        if form.is_valid():
            order = form.save(commit=False)
            order.created_by = request.user

            # default ordering clinician
            if not order.ordering_clinician:
                try:
                    staff = Staff.objects.get(user=request.user)
                    order.ordering_clinician = staff
                except Staff.DoesNotExist:
                    pass

            order.save()

            tests = form.cleaned_data["tests"]
            for test in tests:
                LabOrderItem.objects.create(
                    order=order,
                    test=test,
                    status=LabOrderItem.STATUS_ORDERED,
                    unit=test.default_unit,
                    reference_range=test.reference_range,
                )

            # ✅ BILLING: create invoice (UNPAID) & redirect to invoice_detail for payment
            payer_type = getattr(order.patient, "payer_type", None) or BillingInvoice.PAYER_CASH

            # (optional safety) avoid duplicates
            invoice = BillingInvoice.objects.filter(
                lab_order=order,
                source=BillingInvoice.SOURCE_LAB,
            ).order_by("-created_at").first()

            if not invoice:
                invoice = BillingInvoice.create_for_lab_order(
                    order=order,
                    created_by=request.user,
                    payer_type=payer_type,
                )

            messages.success(
                request,
                "Lab order created successfully. Sasa kamilisha malipo ya invoice ya vipimo."
            )
            return redirect("web:invoice_detail", invoice.pk)
    else:
        form = LabOrderCreateForm(user=request.user, initial=initial)

    context = {
        "form": form,
        "mode": "create",
        "origin_visit": visit_obj,
    }
    return render(request, "web/order_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.lab_order_detail", raise_exception=True)
def lab_order_detail(request, pk):
    order = get_object_or_404(
        LabOrder.objects.select_related(
            "patient",
            "clinic",
            "visit",
            "ordering_clinician",
        ).prefetch_related("items__test", "items__performed_by"),
        pk=pk,
    )

    # ✅ pata invoice ya LAB ya order hii (latest)
    lab_invoice = (
        BillingInvoice.objects
        .filter(lab_order=order, source=BillingInvoice.SOURCE_LAB)
        .order_by("-created_at")
        .first()
    )

    # ✅ paid condition
    is_lab_paid = bool(lab_invoice and lab_invoice.status == BillingInvoice.STATUS_PAID)

    context = {
        "order": order,
        "lab_invoice": lab_invoice,
        "is_lab_paid": is_lab_paid,
    }
    return render(request, "web/order_detail.html", context)


@login_required(login_url="web:login")
@permission_required("web.lab_order_results", raise_exception=True)
def lab_order_results(request, pk):
    order = get_object_or_404(
        LabOrder.objects.select_related("patient", "clinic", "visit").prefetch_related("items__test"),
        pk=pk,
    )

    # ✅ GATE: lazima invoice ya LAB iwe PAID
    lab_invoice = (
        BillingInvoice.objects
        .filter(lab_order=order, source=BillingInvoice.SOURCE_LAB)
        .order_by("-created_at")
        .first()
    )
    is_lab_paid = bool(lab_invoice and lab_invoice.status == BillingInvoice.STATUS_PAID)

    if not is_lab_paid:
        messages.error(
            request,
            "Huwezi kuingiza/ku-update results mpaka invoice ya maabara ilipwe kwanza."
        )
        if lab_invoice:
            return redirect("web:invoice_detail", lab_invoice.pk)
        return redirect("web:lab_order_detail", order.pk)

    # ✅ (optional) unaweza pia kuzuia ku-edit order cancelled
    if order.status == LabOrder.STATUS_CANCELLED:
        messages.warning(request, "Order hii ime-cancelled, huwezi kuingiza results.")
        return redirect("web:lab_order_detail", order.pk)

    if request.method == "POST":
        formset = LabOrderItemResultFormSet(request.POST, instance=order)
        if formset.is_valid():
            items = formset.save(commit=False)

            # Save updated items
            for item in items:
                # auto-set performed_by when progress/completed
                if item.status in [LabOrderItem.STATUS_IN_PROGRESS, LabOrderItem.STATUS_COMPLETED]:
                    if not item.performed_by_id:
                        try:
                            staff = Staff.objects.get(user=request.user)
                            item.performed_by = staff
                        except Staff.DoesNotExist:
                            pass

                # auto-set result_date when result entered
                if (item.result_value is not None or item.result_text) and not item.result_date:
                    item.result_date = timezone.now()

                item.save()

            # If formset deletes are enabled, handle them safely
            if hasattr(formset, "deleted_objects"):
                for obj in formset.deleted_objects:
                    obj.delete()

            # ✅ update order status automatically based on remaining items status
            if order.items.filter(
                status__in=[LabOrderItem.STATUS_ORDERED, LabOrderItem.STATUS_IN_PROGRESS]
            ).exists():
                order.status = LabOrder.STATUS_IN_PROGRESS
            else:
                order.status = LabOrder.STATUS_COMPLETED

            order.save(update_fields=["status", "updated_at"])

            messages.success(request, "Lab results updated successfully.")
            return redirect("web:lab_order_detail", order.pk)
    else:
        formset = LabOrderItemResultFormSet(instance=order)

    context = {
        "order": order,
        "formset": formset,
        "lab_invoice": lab_invoice,
        "is_lab_paid": is_lab_paid,
    }
    return render(request, "web/order_results_form.html", context)

# -------------------------
# LABORATORY – TEST CATALOG
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.lab_test_list", raise_exception=True)
def lab_test_list(request):
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    active = request.GET.get("active", "")

    tests = LabTest.objects.all()

    if q:
        tests = tests.filter(
            Q(code__icontains=q)
            | Q(name__icontains=q)
            | Q(description__icontains=q)
        )

    if category:
        tests = tests.filter(category=category)

    if active == "active":
        tests = tests.filter(is_active=True)
    elif active == "inactive":
        tests = tests.filter(is_active=False)

    tests = tests.order_by("category", "name")

    context = {
        "tests": tests,
        "q": q,
        "category_filter": category,
        "active_filter": active,
        "category_choices": LabTest.CATEGORY_CHOICES,
    }
    return render(request, "web/test_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.lab_test_create", raise_exception=True)
def lab_test_create(request):
    if request.method == "POST":
        form = LabTestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Lab test created successfully.")
            return redirect("web:lab_test_list")
    else:
        form = LabTestForm()

    return render(request, "web/test_form.html", {"form": form, "mode": "create"})


@login_required(login_url="web:login")
@permission_required("web.lab_test_update", raise_exception=True)
def lab_test_update(request, pk):
    test = get_object_or_404(LabTest, pk=pk)

    if request.method == "POST":
        form = LabTestForm(request.POST, instance=test)
        if form.is_valid():
            form.save()
            messages.success(request, "Lab test updated successfully.")
            return redirect("web:lab_test_list")
    else:
        form = LabTestForm(instance=test)

    context = {"form": form, "mode": "update", "test": test}
    return render(request, "web/test_form.html", context)

# =========================
# PHARMACY / STORE VIEWS
# =========================

@login_required(login_url="web:login")
@permission_required("web.pharmacy_dashboard", raise_exception=True)
def pharmacy_dashboard(request):
    """
    Muhtasari wa pharmacy:
    - Pending prescriptions
    - Top 10 drugs na stock (kwa sasa simple total from batches)
    """
    pending_count = Prescription.objects.filter(
        status__in=[Prescription.STATUS_PENDING, Prescription.STATUS_PARTIAL]
    ).count()

    active_drugs = Drug.objects.filter(is_active=True)

    # Simple stock: sum of batches per drug
    drug_stock = (
        StockBatch.objects.filter(is_active=True)
        .values("drug__id", "drug__name", "drug__strength", "drug__unit")
        .annotate(total_qty=Sum("quantity"))
        .order_by("drug__name")[:10]
    )

    context = {
        "pending_count": pending_count,
        "active_drugs": active_drugs.count(),
        "drug_stock": drug_stock,
    }
    return render(request, "web/dashboard.html", context)

@login_required(login_url="web:login")
@permission_required("web.drug_list", raise_exception=True)
def drug_list(request):
    q = request.GET.get("q", "").strip()
    only_active = request.GET.get("active", "1")  # default show active

    drugs = Drug.objects.all()
    if q:
        drugs = drugs.filter(
            models.Q(name__icontains=q)
            | models.Q(generic_name__icontains=q)
            | models.Q(code__icontains=q)
        )
    if only_active == "1":
        drugs = drugs.filter(is_active=True)

    drugs = drugs.order_by("name")

    context = {
        "drugs": drugs,
        "q": q,
        "only_active": only_active,
    }
    return render(request, "web/drug_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.drug_create", raise_exception=True)
def drug_create(request):
    if request.method == "POST":
        form = DrugForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Drug created successfully.")
            return redirect("web:drug_list")
    else:
        form = DrugForm()

    context = {
        "form": form,
        "mode": "create",
    }
    return render(request, "web/drug_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.drug_update", raise_exception=True)
def drug_update(request, pk):
    drug = get_object_or_404(Drug, pk=pk)

    if request.method == "POST":
        form = DrugForm(request.POST, instance=drug)
        if form.is_valid():
            form.save()
            messages.success(request, "Drug updated successfully.")
            return redirect("web:drug_list")
    else:
        form = DrugForm(instance=drug)

    context = {
        "form": form,
        "drug": drug,
        "mode": "update",
    }
    return render(request, "web/drug_form.html", context)

@login_required(login_url="web:login")
@permission_required("web.store_list", raise_exception=True)
def store_list(request):
    stores = Store.objects.all().order_by("store_type", "name")
    context = {"stores": stores}
    return render(request, "web/store_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.store_create", raise_exception=True)
def store_create(request):
    if request.method == "POST":
        form = StoreForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Store created successfully.")
            return redirect("web:store_list")
    else:
        form = StoreForm()

    context = {
        "form": form,
        "mode": "create",
    }
    return render(request, "web/store_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.store_update", raise_exception=True)
def store_update(request, pk):
    store = get_object_or_404(Store, pk=pk)

    if request.method == "POST":
        form = StoreForm(request.POST, instance=store)
        if form.is_valid():
            form.save()
            messages.success(request, "Store updated successfully.")
            return redirect("web:store_list")
    else:
        form = StoreForm(instance=store)

    context = {
        "form": form,
        "store": store,
        "mode": "update",
    }
    return render(request, "web/store_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.stock_batch_create", raise_exception=True)
def stock_batch_create(request):
    if request.method == "POST":
        form = StockBatchForm(request.POST)
        if form.is_valid():
            batch = form.save()

            # stock movement (receipt)
            StockMovement.objects.create(
                drug=batch.drug,
                store=batch.store,
                batch=batch,
                movement_type=StockMovement.MOVE_RECEIPT,
                quantity=batch.quantity,
                reference="Opening / receipt",
                created_by=request.user,
            )

            messages.success(request, "Stock batch recorded successfully.")
            return redirect("web:pharmacy_dashboard")
    else:
        form = StockBatchForm()

    context = {
        "form": form,
        "mode": "create",
    }
    return render(request, "web/stock_batch_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.stock_batch_update", raise_exception=True)
def stock_batch_update(request, pk):
    batch = get_object_or_404(StockBatch, pk=pk)

    if request.method == "POST":
        old_qty = batch.quantity
        form = StockBatchForm(request.POST, instance=batch)
        if form.is_valid():
            batch = form.save()

            diff = batch.quantity - old_qty
            if diff != 0:
                StockMovement.objects.create(
                    drug=batch.drug,
                    store=batch.store,
                    batch=batch,
                    movement_type=StockMovement.MOVE_ADJUSTMENT,
                    quantity=diff,
                    reference="Manual adjustment from batch edit",
                    created_by=request.user,
                )

            messages.success(request, "Stock batch updated successfully.")
            return redirect("web:pharmacy_dashboard")
    else:
        form = StockBatchForm(instance=batch)

    context = {
        "form": form,
        "batch": batch,
        "mode": "update",
    }
    return render(request, "web/stock_batch_form.html", context)

@login_required(login_url="web:login")
@permission_required("web.prescription_create_from_visit", raise_exception=True)
def prescription_create_from_visit(request, visit_pk):
    visit = get_object_or_404(
        OutpatientVisit.objects.select_related("patient", "clinic"),
        pk=visit_pk,
    )
    patient = visit.patient

    # --- GATE: hakikisha consultation imelipwa kabla ya kuandika dawa ---
    consult_paid = BillingInvoice.objects.filter(
        opd_visit=visit,
        source=BillingInvoice.SOURCE_OPD,
        status__in=[BillingInvoice.STATUS_PARTIAL, BillingInvoice.STATUS_PAID],
    ).exists()

    if not consult_paid:
        messages.warning(
            request,
            "Consultation fee ya visit hii haijalipwa bado. Tafadhali kamilisha malipo kabla ya kuandika dawa."
        )
        invoice = BillingInvoice.objects.filter(
            opd_visit=visit,
            source=BillingInvoice.SOURCE_OPD,
        ).first()
        if invoice:
            return redirect("web:invoice_detail", invoice.pk)
        return redirect("web:opd_visit_detail", visit.pk)

    # default priority – kama constant haipo, tumia "ROUTINE"
    default_priority = getattr(Prescription, "PRIORITY_ROUTINE", "ROUTINE")

    if request.method == "POST":
        form = PrescriptionForm(request.POST)
        formset = PrescriptionItemFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            prescription = form.save(commit=False)
            prescription.patient = patient
            prescription.visit = visit
            prescription.clinic = visit.clinic

            if hasattr(request.user, "staff"):
                prescription.ordered_by = request.user.staff

            if not prescription.priority:
                prescription.priority = default_priority

            prescription.status = Prescription.STATUS_PENDING
            prescription.save()

            formset.instance = prescription
            formset.save()

            # BILLING: tengeneza invoice ya dawa kulingana na prescription items
            BillingInvoice.create_for_prescription(
                prescription=prescription,
                created_by=request.user,
                payer_type=BillingInvoice.PAYER_CASH,  # au NHIF
            )

            # auto-status baada ya items
            if hasattr(prescription, "recalc_status_from_items"):
                prescription.recalc_status_from_items(commit=True)

            messages.success(request, "Prescription created, invoice added and sent to pharmacy.")
            return redirect("web:opd_visit_detail", visit.pk)
    else:
        form = PrescriptionForm(
            initial={
                "priority": default_priority,
                "indication": visit.chief_complaint or "",
            }
        )
        formset = PrescriptionItemFormSet()

    context = {
        "visit": visit,
        "patient": patient,
        "clinic": visit.clinic,
        "form": form,
        "formset": formset,
        "mode": "create",
    }
    return render(request, "web/prescription_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.prescription_queue", raise_exception=True)
def prescription_queue(request):
    status_filter = request.GET.get("status", "pending")

    prescriptions = Prescription.objects.select_related("patient", "clinic", "visit") \
        .annotate(items_count=Count("items"))

    if status_filter == "pending":
        prescriptions = prescriptions.filter(status__in=[Prescription.STATUS_PENDING, Prescription.STATUS_PARTIAL])
    elif status_filter == "completed":
        prescriptions = prescriptions.filter(status=Prescription.STATUS_DISPENSED)
    elif status_filter == "cancelled":
        prescriptions = prescriptions.filter(status=Prescription.STATUS_CANCELLED)

    prescriptions = prescriptions.order_by(
        Case(
            When(priority="URGENT", then=0),
            default=1,
            output_field=IntegerField(),
        ),
        "-created_at",
    )

    context = {
        "prescriptions": prescriptions,
        "status_filter": status_filter,
    }
    return render(request, "web/prescription_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.prescription_detail", raise_exception=True)
def prescription_detail(request, pk):
    prescription = get_object_or_404(
        Prescription.objects.select_related("patient", "clinic", "visit"),
        pk=pk,
    )

    items = prescription.items.select_related("drug")

    invoice = BillingInvoice.objects.filter(
        prescription=prescription,
        source=BillingInvoice.SOURCE_PHARMACY,
    ).order_by("-created_at").first()

    is_paid = False
    if invoice:
        is_paid = invoice.status in [BillingInvoice.STATUS_PARTIAL, BillingInvoice.STATUS_PAID]

    billing_locked = not is_paid  # kama haijalipwa => lock

    context = {
        "prescription": prescription,
        "items": items,
        "invoice": invoice,
        "billing_locked": billing_locked,
        "is_paid": is_paid,
    }
    return render(request, "web/prescription_detail.html", context)



@login_required(login_url="web:login")
@permission_required("web.prescription_dispense", raise_exception=True)
def prescription_dispense(request, pk):
    prescription = get_object_or_404(Prescription, pk=pk)

    if prescription.status == Prescription.STATUS_CANCELLED:
        messages.warning(request, "This prescription has been cancelled, cannot dispense.")
        return redirect("web:prescription_detail", prescription.pk)

    invoice_qs = BillingInvoice.objects.filter(
        prescription=prescription,
        source=BillingInvoice.SOURCE_PHARMACY,
    ).order_by("-created_at")

    invoice = invoice_qs.first()
    is_paid = invoice_qs.filter(
        status__in=[BillingInvoice.STATUS_PARTIAL, BillingInvoice.STATUS_PAID]
    ).exists()

    billing_locked = not is_paid

    # ikiwa kuna POST lakini invoice haijalipwa => zuia kabisa
    if request.method == "POST" and billing_locked:
        messages.warning(
            request,
            "Prescription hii haijalipwa bado. Tafadhali kamilisha malipo kwenye invoice kabla ya kutoa dawa."
        )
        if invoice:
            return redirect("web:invoice_detail", invoice.pk)
        return redirect("web:prescription_detail", prescription.pk)

    formset_class = PrescriptionDispenseFormSet

    if request.method == "POST":
        formset = formset_class(request.POST, instance=prescription)

        if formset.is_valid():
            items = formset.save(commit=False)
            existing_ids = set(prescription.items.values_list("id", flat=True))

            for item in items:
                if item.pk is None or item.pk in existing_ids:
                    if item.quantity_dispensed is None:
                        item.quantity_dispensed = 0
                    item.auto_set_status()
                    item.save()

            formset.save_m2m()
            prescription.recalc_status_from_items(commit=True)

            messages.success(request, "Dispensing recorded and status updated successfully.")
            return redirect("web:prescription_detail", prescription.pk)
    else:
        formset = formset_class(instance=prescription)

    # ✅ disable all fields when locked
    if billing_locked:
        for f in formset.forms:
            for _, field in f.fields.items():
                field.disabled = True

    context = {
        "prescription": prescription,
        "formset": formset,
        "invoice": invoice,
        "billing_locked": billing_locked,
        "is_paid": is_paid,
    }
    return render(request, "web/prescription_dispense.html", context)


@login_required(login_url="web:login")
@permission_required("web.imaging_order_create_from_visit", raise_exception=True)
def imaging_order_create_from_visit(request, visit_pk):
    visit = get_object_or_404(
        OutpatientVisit.objects.select_related("patient", "clinic"),
        pk=visit_pk,
    )
    patient = visit.patient

    # ✅ BACKEND GATE: consultation must be paid before ordering imaging
    has_paid_consult = BillingInvoice.objects.filter(
        opd_visit=visit,
        source=BillingInvoice.SOURCE_OPD,
        status__in=[BillingInvoice.STATUS_PARTIAL, BillingInvoice.STATUS_PAID],
    ).exists()

    if not has_paid_consult:
        messages.warning(
            request,
            "Consultation fee ya visit hii haijalipwa bado. Tafadhali kamilisha malipo ya consultation kabla ya kuagiza imaging."
        )
        invoice = BillingInvoice.objects.filter(
            opd_visit=visit,
            source=BillingInvoice.SOURCE_OPD,
        ).order_by("-created_at").first()

        if invoice:
            return redirect("web:invoice_detail", invoice.pk)
        return redirect("web:opd_visit_detail", visit.pk)

    if request.method == "POST":
        form = ImagingOrderForm(request.POST)
        formset = ImagingOrderItemFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            order = form.save(commit=False)
            order.patient = patient
            order.visit = visit
            order.clinic = visit.clinic

            if hasattr(request.user, "staff"):
                order.ordered_by = request.user.staff

            order.status = ImagingOrder.STATUS_PENDING
            order.save()

            formset.instance = order
            formset.save()

            # ✅ BILLING: create invoice UNPAID
            inv = BillingInvoice.create_for_imaging_order(
                order=order,
                created_by=request.user,
                payer_type=getattr(patient, "payer_type", BillingInvoice.PAYER_CASH),
            )

            messages.success(
                request,
                "Imaging order created. Invoice ya Imaging imeundwa (UNPAID) – tafadhali lipa ili uendelee na report."
            )
            # unaweza kupeleka invoice moja kwa moja
            return redirect("web:invoice_detail", inv.pk)

    else:
        initial_indication = getattr(visit, "diagnosis_summary", None) or (visit.chief_complaint or "")
        form = ImagingOrderForm(
            initial={
                "priority": ImagingOrder.PRIORITY_ROUTINE,
                "clinical_indication": initial_indication,
            }
        )
        formset = ImagingOrderItemFormSet()

    context = {
        "visit": visit,
        "patient": patient,
        "clinic": visit.clinic,
        "form": form,
        "formset": formset,
        "mode": "create",
    }
    return render(request, "web/imaging_order_form.html", context)



@login_required(login_url="web:login")
@permission_required("web.imaging_worklist", raise_exception=True)
def imaging_worklist(request):
    status_filter = request.GET.get("status", "pending")

    orders = (
        ImagingOrder.objects.select_related("patient", "clinic", "visit")
        .prefetch_related("items__test")
    )

    if status_filter == "pending":
        orders = orders.filter(
            status__in=[
                ImagingOrder.STATUS_PENDING,
                ImagingOrder.STATUS_SCHEDULED,
                ImagingOrder.STATUS_IN_PROGRESS,
            ]
        )
    elif status_filter == "reported":
        orders = orders.filter(status=ImagingOrder.STATUS_REPORTED)
    elif status_filter == "cancelled":
        orders = orders.filter(status=ImagingOrder.STATUS_CANCELLED)

    orders = orders.order_by("-created_at")

    context = {
        "orders": orders,
        "status_filter": status_filter,
    }
    return render(request, "web/imaging_worklist.html", context)


@login_required(login_url="web:login")
@permission_required("web.imaging_order_detail", raise_exception=True)
def imaging_order_detail(request, pk):
    order = get_object_or_404(
        ImagingOrder.objects.select_related(
            "patient", "clinic", "visit", "ordered_by", "reported_by"
        ).prefetch_related("items__test"),
        pk=pk,
    )
    items = order.items.all()

    imaging_invoice = (
        BillingInvoice.objects
        .filter(imaging_order=order, source=BillingInvoice.SOURCE_IMAGING)
        .order_by("-created_at")
        .first()
    )
    is_imaging_paid = bool(imaging_invoice and imaging_invoice.status == BillingInvoice.STATUS_PAID)

    context = {
        "order": order,
        "items": items,
        "imaging_invoice": imaging_invoice,
        "is_imaging_paid": is_imaging_paid,
    }
    return render(request, "web/imaging_order_detail.html", context)



@login_required(login_url="web:login")
@permission_required("web.imaging_order_report", raise_exception=True)
def imaging_order_report(request, pk):
    order = get_object_or_404(ImagingOrder.objects.prefetch_related("items__test"), pk=pk)

    imaging_invoice = (
        BillingInvoice.objects
        .filter(imaging_order=order, source=BillingInvoice.SOURCE_IMAGING)
        .order_by("-created_at")
        .first()
    )
    is_imaging_paid = bool(imaging_invoice and imaging_invoice.status == BillingInvoice.STATUS_PAID)

    if not is_imaging_paid:
        messages.error(request, "Huwezi ku-edit imaging report mpaka invoice ya Imaging ilipwe kwanza.")
        if imaging_invoice:
            return redirect("web:invoice_detail", imaging_invoice.pk)
        return redirect("web:imaging_order_detail", order.pk)

    if request.method == "POST":
        formset = ImagingOrderReportFormSet(request.POST, instance=order)

        if formset.is_valid():
            items = formset.save(commit=False)

            for item in items:
                if (
                    item.status == ImagingOrderItem.STATUS_PENDING
                    and (item.findings or item.impression or item.recommendations)
                ):
                    item.status = ImagingOrderItem.STATUS_COMPLETED

                if item.status == ImagingOrderItem.STATUS_COMPLETED and item.completed_at is None:
                    item.completed_at = timezone.now()

                # ✅ performed_by (optional)
                if item.status == ImagingOrderItem.STATUS_COMPLETED and not item.performed_by_id:
                    if hasattr(request.user, "staff"):
                        item.performed_by = request.user.staff

                item.save()

            if hasattr(formset, "deleted_objects"):
                for obj in formset.deleted_objects:
                    obj.delete()

            order.recalc_status_from_items(commit=False)
            if order.status == ImagingOrder.STATUS_REPORTED:
                order.reported_datetime = order.reported_datetime or timezone.now()
                if hasattr(request.user, "staff"):
                    order.reported_by = request.user.staff
            order.save()

            messages.success(request, "Imaging report saved successfully.")
            return redirect("web:imaging_order_detail", order.pk)
    else:
        formset = ImagingOrderReportFormSet(instance=order)

    context = {
        "order": order,
        "formset": formset,
        "imaging_invoice": imaging_invoice,
        "is_imaging_paid": is_imaging_paid,
    }
    return render(request, "web/imaging_order_report.html", context)


# -------------------------
# IMAGING TEST MASTER DATA
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.imaging_test_list", raise_exception=True)
def imaging_test_list(request):
    """
    Orodha ya imaging tests zote (X-ray, US, CT, MRI, n.k.).
    Ina support search, filter kwa modality na status.
    """
    q = request.GET.get("q", "").strip()
    modality = request.GET.get("modality", "")
    status_filter = request.GET.get("status", "")

    tests = ImagingTest.objects.all()

    if q:
        tests = tests.filter(
            Q(name__icontains=q)
            | Q(code__icontains=q)
            | Q(body_part__icontains=q)
            | Q(description__icontains=q)
        )

    if modality:
        tests = tests.filter(modality=modality)

    if status_filter == "active":
        tests = tests.filter(is_active=True)
    elif status_filter == "inactive":
        tests = tests.filter(is_active=False)

    tests = tests.order_by("modality", "name")

    context = {
        "tests": tests,
        "q": q,
        "modality_filter": modality,
        "status_filter": status_filter,
    }
    return render(request, "web/imaging_test_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.imaging_test_create", raise_exception=True)
def imaging_test_create(request):
    """
    Ku-create imaging test mpya kwenye master list.
    Mfano: Chest X-ray PA, Abdominal US, CT Brain, n.k.
    """
    if request.method == "POST":
        form = ImagingTestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Imaging test created successfully.")
            return redirect("web:imaging_test_list")
    else:
        form = ImagingTestForm()

    context = {
        "form": form,
        "mode": "create",
    }
    return render(request, "web/imaging_test_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.imaging_test_update", raise_exception=True)
def imaging_test_update(request, pk):
    """
    Ku-edit imaging test iliyopo (kubadilisha jina, body part, price, n.k.).
    """
    test = get_object_or_404(ImagingTest, pk=pk)

    if request.method == "POST":
        form = ImagingTestForm(request.POST, instance=test)
        if form.is_valid():
            form.save()
            messages.success(request, "Imaging test updated successfully.")
            return redirect("web:imaging_test_list")
    else:
        form = ImagingTestForm(instance=test)

    context = {
        "test": test,
        "form": form,
        "mode": "update",
    }
    return render(request, "web/imaging_test_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.imaging_test_delete", raise_exception=True)
def imaging_test_delete(request, pk):
    """
    Soft delete / deactivate – hatufuti kabisa record, tuna-set is_active=False.
    Kama unataka kufuta kabisa unaweza kubadilisha kwenda test.delete().
    """
    test = get_object_or_404(ImagingTest, pk=pk)

    if request.method == "POST":
        test.is_active = False
        test.save(update_fields=["is_active"])
        messages.success(request, "Imaging test has been deactivated.")
        return redirect("web:imaging_test_list")

    context = {
        "test": test,
    }
    return render(request, "web/imaging_test_confirm_delete.html", context)

@login_required(login_url="web:login")
@permission_required("web.billing_dashboard", raise_exception=True)
def billing_dashboard(request):
    today = timezone.localdate()

    invoices_today = (
        BillingInvoice.objects
        .select_related("patient")
        .filter(created_at__date=today)
        .exclude(status=BillingInvoice.STATUS_CANCELLED)
        .order_by("-created_at", "-id")
    )

    payments_today = (
        BillingPayment.objects
        .filter(payment_date__date=today, is_void=False)
        .order_by("-payment_date", "-id")
    )

    open_invoices = (
        BillingInvoice.objects
        .exclude(status=BillingInvoice.STATUS_CANCELLED)
        .filter(balance__gt=0)
    )

    context = {
        "total_invoices_today": invoices_today.count(),
        "total_invoiced_today": invoices_today.aggregate(
            total=Coalesce(Sum("total_amount"), Decimal("0.00"))
        )["total"],
        "total_paid_today": payments_today.aggregate(
            total=Coalesce(Sum("amount"), Decimal("0.00"))
        )["total"],
        "unpaid_invoices_count": open_invoices.count(),
        "recent_invoices": BillingInvoice.objects.select_related("patient")
            .exclude(status=BillingInvoice.STATUS_CANCELLED)
            .order_by("-created_at", "-id")[:10],
    }
    return render(request, "web/billing_dashboard.html", context)

# @login_required(login_url="web:login")
# @permission_required("web.billing_dashboard", raise_exception=True)
# def billing_dashboard(request):
#     today = timezone.localdate()

#     invoices_today = BillingInvoice.objects.filter(created_at__date=today)

#     # FIX: paid_at haipo kwenye BillingPayment -> tumia payment_date
#     payments_today = BillingPayment.objects.filter(payment_date=today, is_void=False)

#     context = {
#         "total_invoices_today": invoices_today.count(),
#         "total_invoiced_today": invoices_today.aggregate(total=Sum("total_amount"))["total"] or 0,
#         "total_paid_today": payments_today.aggregate(total=Sum("amount"))["total"] or 0,
#         "unpaid_invoices_count": BillingInvoice.objects.filter(
#             status__in=[BillingInvoice.STATUS_UNPAID, BillingInvoice.STATUS_PARTIAL]
#         ).count(),
#         "recent_invoices": BillingInvoice.objects.select_related("patient")[:10],
#     }
#     return render(request, "web/billing_dashboard.html", context)



@login_required(login_url="web:login")
@permission_required("web.invoice_list", raise_exception=True)
def invoice_list(request):
    qs = BillingInvoice.objects.select_related("patient").all()
    form = InvoiceFilterForm(request.GET or None)

    if form.is_valid():
        status = form.cleaned_data.get("status")
        source = form.cleaned_data.get("source")
        payer_type = form.cleaned_data.get("payer_type")
        date_from = form.cleaned_data.get("date_from")
        date_to = form.cleaned_data.get("date_to")

        if status:
            qs = qs.filter(status=status)
        if source:
            qs = qs.filter(source=source)
        if payer_type:
            qs = qs.filter(payer_type=payer_type)
        if date_from:
            qs = qs.filter(created_at__date__gte=date_from)
        if date_to:
            qs = qs.filter(created_at__date__lte=date_to)

    qs = qs.order_by("-created_at")

    context = {
        "invoices": qs,
        "filter_form": form,
    }
    return render(request, "web/invoice_list.html", context)

@login_required(login_url="web:login")
@permission_required("web.invoice_detail", raise_exception=True)
def invoice_detail(request, pk):
    invoice = get_object_or_404(
        BillingInvoice.objects.select_related("patient"),
        pk=pk,
    )

    if request.method == "POST" and invoice.status != BillingInvoice.STATUS_CANCELLED:
        form = BillingPaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.invoice = invoice
            if hasattr(request.user, "staff"):
                payment.received_by = request.user.staff
            payment.save()  # will recalc invoice + possibly update visit.can_see_doctor

            # Refresh invoice from DB to get updated status/amounts after payment.save()
            invoice.refresh_from_db()

            # ✅ SEND PAYMENT SMS HERE
            prefs = SystemPreference.get_solo()
            patient = invoice.patient

            if (
                prefs.sms_enabled
                and prefs.sms_send_on_payment_received
                and patient
                and getattr(patient, "phone_number", "")
            ):
                send_sms_message(
                    phone_number=patient.phone_number,
                    message=build_payment_message(payment),
                    source=SmsMessageLog.SOURCE_PAYMENT,
                    recipient_type=SmsMessageLog.RECIPIENT_PATIENT,
                    patient=patient,
                    invoice=invoice,
                    payment=payment,
                    sent_by=request.user,
                )

            # 🔴 Kama ni OPD visit na sasa PAID => rudisha kwenye invoice_detail
            if invoice.opd_visit_id and invoice.status == BillingInvoice.STATUS_PAID:
                messages.success(
                    request,
                    "Payment recorded successfully. This visit is now cleared to proceed."
                )
                return redirect("web:invoice_detail", pk=invoice.pk)

            messages.success(request, "Payment recorded successfully.")
            return redirect("web:invoice_detail", pk=invoice.pk)
    else:
        form = BillingPaymentForm(initial={"amount": invoice.balance})

    payments = invoice.payments.select_related("received_by")
    items = invoice.items.all()

    context = {
        "invoice": invoice,
        "items": items,
        "payments": payments,
        "payment_form": form,
    }
    return render(request, "web/invoice_detail.html", context)

@login_required(login_url="web:login")
@permission_required("web.billing_report", raise_exception=True)
def billing_report(request):
    today = timezone.localdate()

    # template mpya hutumia ?range=
    # lakini link za zamani zinaweza kutumia ?period=
    range_type = request.GET.get("range", "").strip()
    legacy_period = request.GET.get("period", "").strip()

    if not range_type:
        period_map = {
            "day": "today",
            "week": "this_week",
            "month": "this_month",
            "quarter": "last_3_months",
            "half": "last_6_months",
            "year": "this_year",
        }
        range_type = period_map.get(legacy_period, "today")

    start_str = request.GET.get("start", "").strip()
    end_str = request.GET.get("end", "").strip()

    # default
    start_date = today
    end_date = today

    if range_type == "today":
        start_date = today
        end_date = today

    elif range_type == "this_week":
        start_date = today - timedelta(days=today.weekday())  # Monday
        end_date = today

    elif range_type == "this_month":
        start_date = today.replace(day=1)
        end_date = today

    elif range_type == "last_3_months":
        start_date = today - timedelta(days=90)
        end_date = today

    elif range_type == "last_6_months":
        start_date = today - timedelta(days=180)
        end_date = today

    elif range_type == "this_year":
        start_date = today.replace(month=1, day=1)
        end_date = today

    elif range_type == "custom":
        parsed_start = parse_date(start_str) if start_str else None
        parsed_end = parse_date(end_str) if end_str else None

        start_date = parsed_start or today
        end_date = parsed_end or today

        if start_date > end_date:
            start_date, end_date = end_date, start_date

    else:
        range_type = "today"
        start_date = today
        end_date = today

    invoices = (
        BillingInvoice.objects
        .select_related("patient")
        .filter(
            created_at__date__gte=start_date,
            created_at__date__lte=end_date,
        )
        .order_by("-created_at", "-id")
    )

    payments = (
        BillingPayment.objects
        .filter(
            payment_date__date__gte=start_date,
            payment_date__date__lte=end_date,
            is_void=False,
        )
        .order_by("-payment_date", "-id")
    )

    summary = invoices.aggregate(
        count=Count("id"),
        total_invoiced=Coalesce(Sum("total_amount"), Decimal("0.00")),
        total_paid_invoices=Coalesce(Sum("amount_paid"), Decimal("0.00")),
        balance=Coalesce(Sum("balance"), Decimal("0.00")),
    )

    summary["total_paid"] = (
        payments.aggregate(total=Coalesce(Sum("amount"), Decimal("0.00")))["total"]
        or Decimal("0.00")
    )

    source_breakdown = list(
        invoices.values("source")
        .annotate(
            total=Coalesce(Sum("total_amount"), Decimal("0.00")),
            paid=Coalesce(Sum("amount_paid"), Decimal("0.00")),
            balance=Coalesce(Sum("balance"), Decimal("0.00")),
        )
        .order_by("source")
    )

    payer_breakdown = list(
        invoices.values("payer_type")
        .annotate(
            total=Coalesce(Sum("total_amount"), Decimal("0.00")),
            paid=Coalesce(Sum("amount_paid"), Decimal("0.00")),
            balance=Coalesce(Sum("balance"), Decimal("0.00")),
        )
        .order_by("payer_type")
    )

    source_map = {}
    payer_map = {}

    try:
        source_map = dict(BillingInvoice._meta.get_field("source").choices)
    except Exception:
        pass

    try:
        payer_map = dict(BillingInvoice._meta.get_field("payer_type").choices)
    except Exception:
        pass

    for row in source_breakdown:
        row["source_display"] = source_map.get(row["source"], row["source"])

    for row in payer_breakdown:
        row["payer_type_display"] = payer_map.get(row["payer_type"], row["payer_type"])

    context = {
        "range_type": range_type,
        "start_date": start_date,
        "end_date": end_date,
        "summary": summary,
        "source_breakdown": source_breakdown,
        "payer_breakdown": payer_breakdown,
        "invoices": invoices[:100],
    }
    return render(request, "web/billing_report.html", context)


# ---------------- BILLING FILTERED LISTS ---------------- #

@login_required(login_url="web:login")
@permission_required("web.billing_today_invoices", raise_exception=True)
def billing_today_invoices(request):
    """
    Orodha ya invoices za leo tu.
    Inatumia template hiyo hiyo: web/invoice_list.html
    """
    today = timezone.localdate()

    qs = (
        BillingInvoice.objects
        .select_related("patient", "opd_visit", "admission")
        .order_by("-id")
    )

    # Kama una field invoice_date tumia hiyo, vinginevyo tumia created_at__date
    if hasattr(BillingInvoice, "invoice_date"):
        qs = qs.filter(invoice_date=today)
    else:
        qs = qs.filter(created_at__date=today)

    context = {
        "invoices": qs,
        "page_title": "Today's Invoices",
        "subtitle": f"Invoices for {today.strftime('%d %b %Y')}",
        "filter_mode": "today",
    }
    return render(request, "web/invoice_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.billing_cash_payments", raise_exception=True)
def billing_cash_payments(request):
    """
    Invoices zote ambazo payer_type ni CASH.
    """
    qs = (
        BillingInvoice.objects
        .select_related("patient", "opd_visit", "admission")
        .order_by("-id")
    )

    # badilisha 'payer_type' ukitumia jina lingine kwenye model
    if hasattr(BillingInvoice, "payer_type"):
        qs = qs.filter(payer_type="CASH")

    context = {
        "invoices": qs,
        "page_title": "Cash Payments",
        "subtitle": "Invoices billed as CASH",
        "filter_mode": "cash",
    }
    return render(request, "web/invoice_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.billing_insurance_payments", raise_exception=True)
def billing_insurance_payments(request):
    """
    Invoices za Insurance (NHIF n.k).
    """
    qs = (
        BillingInvoice.objects
        .select_related("patient", "opd_visit", "admission")
        .order_by("-id")
    )

    if hasattr(BillingInvoice, "payer_type"):
        qs = qs.filter(payer_type__in=["NHIF", "INSURANCE"])

    context = {
        "invoices": qs,
        "page_title": "Insurance Payments",
        "subtitle": "Invoices billed to NHIF / Insurance",
        "filter_mode": "insurance",
    }
    return render(request, "web/invoice_list.html", context)

@login_required(login_url="web:login")
@permission_required("web.invoice_add_payment", raise_exception=True)
def invoice_add_payment(request, pk):
    invoice = get_object_or_404(
        BillingInvoice.objects.select_related("patient"),
        pk=pk,
    )

    if request.method == "POST":
        form = BillingPaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.invoice = invoice

            if hasattr(request.user, "staff"):
                payment.received_by = request.user.staff

            if not payment.payment_date:
                payment.payment_date = timezone.now()

            payment.save()  # BillingPayment.save() already calls invoice.recalc_totals()

            invoice.refresh_from_db()

            prefs = SystemPreference.get_solo()
            patient = invoice.patient

            if (
                prefs.sms_enabled
                and prefs.sms_send_on_payment_received
                and patient
                and getattr(patient, "phone_number", "")
            ):
                send_sms_message(
                    phone_number=patient.phone_number,
                    message=build_payment_message(payment),
                    source=SmsMessageLog.SOURCE_PAYMENT,
                    recipient_type=SmsMessageLog.RECIPIENT_PATIENT,
                    patient=patient,
                    invoice=invoice,
                    payment=payment,
                    sent_by=request.user,
                )

            messages.success(request, "Payment recorded successfully.")
            return redirect("web:invoice_detail", invoice.pk)
    else:
        form = BillingPaymentForm(
            initial={
                "payment_date": timezone.now().strftime("%Y-%m-%dT%H:%M"),
                "amount": invoice.balance if hasattr(invoice, "balance") else None,
            }
        )

    context = {
        "invoice": invoice,
        "form": form,
    }
    return render(request, "web/invoice_add_payment.html", context)

# @login_required(login_url="web:login")
# @permission_required("web.invoice_add_payment", raise_exception=True)
# def invoice_add_payment(request, pk):
#     """
#     Cashier / accounts ana-record payment ya invoice.
#     Ina-update pia amount_paid na balance ya invoice.
#     """
#     invoice = get_object_or_404(
#         BillingInvoice.objects.select_related("patient"),
#         pk=pk,
#     )

#     if request.method == "POST":
#         form = BillingPaymentForm(request.POST)
#         if form.is_valid():
#             payment = form.save(commit=False)
#             payment.invoice = invoice
#             payment.received_by = request.user.staff
#             # payment.created_by = request.user
#             # default payment_date kama haikujazwa
#             if not payment.payment_date:
#                 payment.payment_date = timezone.now()
#             payment.save()

#             # Recalc amount_paid and maybe status
#             totals = invoice.payments.aggregate(
#                 total=Coalesce(Sum("amount"), 0)
#             )
#             invoice.amount_paid = totals["total"] or 0

#             # kama total_amount <= amount_paid => PAID
#             if invoice.amount_paid >= invoice.total_amount:
#                 invoice.status = BillingInvoice.STATUS_PAID
#             elif invoice.amount_paid > 0:
#                 invoice.status = BillingInvoice.STATUS_PARTIAL
#             else:
#                 invoice.status = BillingInvoice.STATUS_UNPAID

#             # invoice.save(update_fields=["amount_paid", "status", "updated_at"])

#             # messages.success(request, "Payment recorded successfully.")
#             # return redirect("web:invoice_detail", invoice.pk)
            
#             invoice.save(update_fields=["amount_paid", "status", "updated_at"])

#             prefs = SystemPreference.get_solo()
#             patient = invoice.patient

#             if (
#                 prefs.sms_enabled
#                 and prefs.sms_send_on_payment_received
#                 and patient
#                 and getattr(patient, "phone_number", "")
#             ):
#                 send_sms_message(
#                     phone_number=patient.phone_number,
#                     message=build_payment_message(payment),
#                     source=SmsMessageLog.SOURCE_PAYMENT,
#                     recipient_type=SmsMessageLog.RECIPIENT_PATIENT,
#                     patient=patient,
#                     invoice=invoice,
#                     payment=payment,
#                     sent_by=request.user,
#                 )

#             messages.success(request, "Payment recorded successfully.")
#             return redirect("web:invoice_detail", invoice.pk)
#     else:
#         form = BillingPaymentForm(
#             initial={
#                 "payment_date": timezone.now().strftime("%Y-%m-%dT%H:%M"),
#                 "amount": invoice.balance if hasattr(invoice, "balance") else None,
#             }
#         )

#     context = {
#         "invoice": invoice,
#         "form": form,
#     }
#     return render(request, "web/invoice_add_payment.html", context)


def ensure_visit_financially_cleared(request, visit):
    """
    Block clinical actions if consultation is not paid.
    NHIF & emergencies pass automatically (based on visit.is_cleared_for_doctor).
    """
    if visit.is_cleared_for_doctor:
        return None  # OK

    # Try to find invoice for this visit
    invoice = visit.billing_invoices.order_by("-created_at").first()

    if invoice:
        messages.error(
            request,
            "Consultation payment for this visit has not been completed yet. "
            "Please settle the invoice before continuing."
        )
        return redirect("web:invoice_detail", pk=invoice.pk)

    messages.error(
        request,
        "This visit is not financially cleared yet. Please contact the billing office."
    )
    return redirect("web:billing_dashboard")


@login_required(login_url="web:login")
@permission_required("web.surgery_order_create_from_visit", raise_exception=True)
def surgery_order_create_from_visit(request, visit_pk):
    visit = get_object_or_404(
        OutpatientVisit.objects.select_related("patient", "clinic"),
        pk=visit_pk,
    )
    patient = visit.patient

    if request.method == "POST":
        form = SurgeryOrderForm(request.POST)
        formset = SurgeryOrderItemFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            order = form.save(commit=False)
            # override patient, visit, admission kutoka context
            order.patient = patient
            order.visit = visit
            order.admission = None
            order.status = SurgeryOrder.STATUS_REQUESTED
            if hasattr(request.user, "staff"):
                order.created_by = request.user.staff
            order.save()

            formset.instance = order
            formset.save()

            # --- BILLING: tengeneza invoice ya surgery ---
            payer_type = getattr(patient, "payer_type", BillingInvoice.PAYER_CASH)

            invoice = BillingInvoice.create_for_surgery_order(
                order=order,
                created_by=request.user,
                payer_type=payer_type,
            )

            messages.success(
                request,
                "Surgery order created and billing invoice generated."
            )
            return redirect("web:invoice_detail", invoice.pk)
    else:
        form = SurgeryOrderForm(
            initial={
                "patient": patient.pk,
                "scheduled_date": timezone.localdate(),
            }
        )
        formset = SurgeryOrderItemFormSet()

    context = {
        "mode": "create",
        "visit": visit,
        "admission": None,
        "form": form,
        "formset": formset,
    }
    return render(request, "web/surgery_order_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.surgery_order_create_from_admission", raise_exception=True)
def surgery_order_create_from_admission(request, admission_pk):
    admission = get_object_or_404(
        InpatientAdmission.objects.select_related("patient", "ward", "bed"),
        pk=admission_pk,
    )
    patient = admission.patient

    if request.method == "POST":
        form = SurgeryOrderForm(request.POST)
        formset = SurgeryOrderItemFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            order = form.save(commit=False)
            order.patient = patient
            order.visit = None
            order.admission = admission
            order.status = SurgeryOrder.STATUS_REQUESTED
            if hasattr(request.user, "staff"):
                order.created_by = request.user.staff
            order.save()

            formset.instance = order
            formset.save()

            payer_type = getattr(patient, "payer_type", BillingInvoice.PAYER_CASH)

            invoice = BillingInvoice.create_for_surgery_order(
                order=order,
                created_by=request.user,
                payer_type=payer_type,
            )

            messages.success(
                request,
                "Surgery order created and billing invoice generated."
            )
            return redirect("web:invoice_detail", invoice.pk)
    else:
        form = SurgeryOrderForm(
            initial={
                "patient": patient.pk,
                "scheduled_date": timezone.localdate(),
                "priority": SurgeryOrder.PRIORITY_ROUTINE,
            }
        )
        formset = SurgeryOrderItemFormSet()

    context = {
        "mode": "create",
        "visit": None,
        "admission": admission,
        "form": form,
        "formset": formset,
    }
    return render(request, "web/surgery_order_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.surgery_order_detail", raise_exception=True)
def surgery_order_detail(request, pk):
    """
    Surgery order details + invoice status.
    + (NEW) Update surgery order status via POST (permission-guarded).
    """
    order = get_object_or_404(
        SurgeryOrder.objects.select_related("patient", "visit", "admission"),
        pk=pk,
    )

    invoice = (
        BillingInvoice.objects
        .filter(surgery_order=order, source=BillingInvoice.SOURCE_SURGERY)
        .order_by("-created_at")
        .first()
    )

    # ---------------------------
    # ✅ ACTION: Generate invoice
    # ---------------------------
    if request.method == "POST" and "generate_invoice" in request.POST:
        if not request.user.has_perm("web.invoice_detail"):
            messages.error(request, "You don't have permission to generate/view invoices.")
            return redirect("web:surgery_order_detail", order.pk)

        if not invoice:
            invoice = BillingInvoice.create_for_surgery_order(
                order,
                created_by=request.user,
            )
            messages.success(request, "Invoice for surgery generated.")
        else:
            messages.info(request, "Invoice already exists for this surgery order.")

        return redirect("web:surgery_order_detail", order.pk)

    # ---------------------------
    # ✅ ACTION: Update status
    # ---------------------------
    if request.method == "POST" and "update_status" in request.POST:
        if not request.user.has_perm("web.surgery_order_update_status"):
            messages.error(request, "Access denied. You don’t have permission to update surgery order status.")
            return redirect("web:surgery_order_detail", order.pk)

        new_status = request.POST.get("status", "").strip().upper()

        allowed_statuses = {"REQUESTED", "SCHEDULED", "COMPLETED", "CANCELLED"}
        if new_status not in allowed_statuses:
            messages.error(request, "Invalid status selected.")
            return redirect("web:surgery_order_detail", order.pk)

        # ✅ Optional rule (hospital logic): usi-complete bila invoice PAID
        # (kama hutaki hii rule, comment block hii)
        if new_status == "COMPLETED" and invoice and invoice.status != "PAID":
            messages.error(request, "Cannot mark as COMPLETED while invoice is not PAID.")
            return redirect("web:surgery_order_detail", order.pk)

        if order.status == new_status:
            messages.info(request, "Status is already set to the selected value.")
            return redirect("web:surgery_order_detail", order.pk)

        with transaction.atomic():
            order.status = new_status
            order.save(update_fields=["status"])

        messages.success(request, f"Surgery order status updated to {new_status}.")
        return redirect("web:surgery_order_detail", order.pk)

    context = {
        "order": order,
        "patient": order.patient,
        "visit": order.visit,
        "invoice": invoice,
        # ✅ for template dropdown
        "status_choices": [
            ("REQUESTED", "Requested"),
            ("SCHEDULED", "Scheduled"),
            ("COMPLETED", "Completed"),
            ("CANCELLED", "Cancelled"),
        ],
    }
    return render(request, "web/surgery_order_detail.html", context)


# @login_required(login_url="web:login")
# @permission_required("web.surgery_order_detail", raise_exception=True)
# def surgery_order_detail(request, pk):
#     """
#     Maelezo ya surgery order + status ya invoice (Paid / Unpaid).
#     """
#     order = get_object_or_404(
#         SurgeryOrder.objects.select_related("patient", "visit", "admission"),
#         pk=pk,
#     )

#     invoice = (
#         BillingInvoice.objects
#         .filter(surgery_order=order, source=BillingInvoice.SOURCE_SURGERY)
#         .order_by("-created_at")
#         .first()
#     )

#     # kama unataka button ya "Generate invoice" kwenye hii page
#     if request.method == "POST" and "generate_invoice" in request.POST:
#         if not invoice:
#             invoice = BillingInvoice.create_for_surgery_order(
#                 order,
#                 created_by=request.user,
#             )
#             messages.success(request, "Invoice for surgery generated.")
#             return redirect("web:surgery_order_detail", order.pk)

#     context = {
#         "order": order,
#         "patient": order.patient,
#         "visit": order.visit,
#         "invoice": invoice,
#     }
#     return render(request, "web/surgery_order_detail.html", context)

@login_required(login_url="web:login")
@permission_required("web.surgery_order_list", raise_exception=True)
def surgery_order_list(request):
    """
    Orodha ya surgery orders (theatre list) na filter ya status.
    """
    status = request.GET.get("status")

    orders = (
        SurgeryOrder.objects
        .select_related("patient", "visit", "admission")
        .order_by("-created_at")
    )

    valid_statuses = {
        SurgeryOrder.STATUS_REQUESTED,
        SurgeryOrder.STATUS_SCHEDULED,
        SurgeryOrder.STATUS_COMPLETED,
        SurgeryOrder.STATUS_CANCELLED,
    }

    if status in valid_statuses:
        orders = orders.filter(status=status)
    else:
        status = ""  # ku-handle "All"

    context = {
        "orders": orders,
        "filter_status": status,
    }
    return render(request, "web/surgery_order_list.html", context)



@login_required(login_url="web:login")
@permission_required("web.surgery_procedure_list", raise_exception=True)
def surgery_procedure_list(request):
    """
    Orodha ya taratibu zote za upasuaji (master list / catalogue).
    """
    procedures = SurgeryProcedure.objects.all().order_by("code")

    context = {
        "procedures": procedures,
    }
    return render(request, "web/surgery_procedure_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.surgery_procedure_create", raise_exception=True)
def surgery_procedure_create(request):
    """
    Ongeza surgery procedure mpya (mf. upasuaji wa mguu) pamoja na gharama.
    """
    if request.method == "POST":
        form = SurgeryProcedureForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Surgery procedure created successfully.")
            return redirect("web:surgery_procedure_list")
    else:
        form = SurgeryProcedureForm()

    context = {
        "form": form,
        "is_edit": False,
    }
    return render(request, "web/surgery_procedure_form.html", context)


@login_required(login_url="web:login")
@permission_required("web.surgery_procedure_update", raise_exception=True)
def surgery_procedure_update(request, pk):
    """
    Hariri surgery procedure (badilisha jina, code au bei).
    """
    procedure = get_object_or_404(SurgeryProcedure, pk=pk)

    if request.method == "POST":
        form = SurgeryProcedureForm(request.POST, instance=procedure)
        if form.is_valid():
            form.save()
            messages.success(request, "Surgery procedure updated successfully.")
            return redirect("web:surgery_procedure_list")
    else:
        form = SurgeryProcedureForm(instance=procedure)

    context = {
        "form": form,
        "is_edit": True,
        "procedure": procedure,
    }
    return render(request, "web/surgery_procedure_form.html", context)




def _staff_or_none(user):
    try:
        return Staff.objects.get(user=user)
    except Staff.DoesNotExist:
        return None


# -------------------------
# INSURANCE PROVIDERS
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.insurance_provider_list", raise_exception=True)
def insurance_provider_list(request):
    q = request.GET.get("q", "").strip()
    active = request.GET.get("active", "")

    qs = InsuranceProvider.objects.all()

    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(code__icontains=q))
    if active == "1":
        qs = qs.filter(is_active=True)
    elif active == "0":
        qs = qs.filter(is_active=False)

    qs = qs.order_by("name")

    return render(request, "web/insurance_provider_list.html", {
        "providers": qs,
        "q": q,
        "active": active,
    })


@login_required(login_url="web:login")
@permission_required("web.insurance_provider_create", raise_exception=True)
def insurance_provider_create(request):
    if request.method == "POST":
        form = InsuranceProviderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Insurance provider created.")
            return redirect("web:insurance_provider_list")
    else:
        form = InsuranceProviderForm()

    return render(request, "web/insurance_provider_form.html", {"form": form, "mode": "create"})


@login_required(login_url="web:login")
@permission_required("web.insurance_provider_update", raise_exception=True)
def insurance_provider_update(request, pk):
    provider = get_object_or_404(InsuranceProvider, pk=pk)

    if request.method == "POST":
        form = InsuranceProviderForm(request.POST, instance=provider)
        if form.is_valid():
            form.save()
            messages.success(request, "Insurance provider updated.")
            return redirect("web:insurance_provider_list")
    else:
        form = InsuranceProviderForm(instance=provider)

    return render(request, "web/insurance_provider_form.html", {"form": form, "mode": "update", "provider": provider})


# -------------------------
# CLAIMS
# -------------------------

@login_required(login_url="web:login")
@permission_required("web.claim_pending_list", raise_exception=True)
def claim_pending_list(request):
    """
    Pending = DRAFT/SUBMITTED/APPROVED (not paid yet)
    """
    q = request.GET.get("q", "").strip()

    qs = InsuranceClaim.objects.select_related("provider", "invoice", "invoice__patient").filter(
        status__in=[InsuranceClaim.STATUS_DRAFT, InsuranceClaim.STATUS_SUBMITTED, InsuranceClaim.STATUS_APPROVED]
    )

    if q:
        qs = qs.filter(
            Q(claim_number__icontains=q)
            | Q(invoice__invoice_number__icontains=q)
            | Q(invoice__patient__first_name__icontains=q)
            | Q(invoice__patient__last_name__icontains=q)
        )

    return render(request, "web/claim_list.html", {
        "claims": qs.order_by("-created_at"),
        "page_title": "Pending Claims",
        "q": q,
        "mode": "pending",
    })


@login_required(login_url="web:login")
@permission_required("web.claim_history_list", raise_exception=True)
def claim_history_list(request):
    """
    History = PAID/REJECTED/CANCELLED
    """
    q = request.GET.get("q", "").strip()

    qs = InsuranceClaim.objects.select_related("provider", "invoice", "invoice__patient").filter(
        status__in=[InsuranceClaim.STATUS_PAID, InsuranceClaim.STATUS_REJECTED, InsuranceClaim.STATUS_CANCELLED]
    )

    if q:
        qs = qs.filter(
            Q(claim_number__icontains=q)
            | Q(invoice__invoice_number__icontains=q)
            | Q(invoice__patient__first_name__icontains=q)
            | Q(invoice__patient__last_name__icontains=q)
        )

    return render(request, "web/claim_list.html", {
        "claims": qs.order_by("-created_at"),
        "page_title": "Claims History",
        "q": q,
        "mode": "history",
    })


@login_required(login_url="web:login")
@permission_required("web.claim_create_from_invoice", raise_exception=True)
def claim_create_from_invoice(request, invoice_pk):
    """
    Create a claim from an NHIF/Insurance invoice (One claim per invoice).
    """
    invoice = get_object_or_404(BillingInvoice.objects.select_related("patient"), pk=invoice_pk)

    # Gate: only for insurance invoices (NHIF)
    if getattr(invoice, "payer_type", None) != BillingInvoice.PAYER_NHIF:
        messages.error(request, "This invoice is not billed as NHIF/Insurance.")
        return redirect("web:invoice_detail", invoice.pk)

    # Ensure NHIF provider exists
    provider, _ = InsuranceProvider.objects.get_or_create(
        code="NHIF",
        defaults={"name": "NHIF", "is_active": True}
    )

    claim = InsuranceClaim.objects.filter(invoice=invoice).first()
    if claim:
        messages.info(request, "Claim already exists for this invoice.")
        return redirect("web:claim_detail", claim.pk)

    claim = InsuranceClaim.objects.create(
        provider=provider,
        invoice=invoice,
        status=InsuranceClaim.STATUS_DRAFT,
        created_by=_staff_or_none(request.user),
        amount_claimed=invoice.total_amount or Decimal("0.00"),
    )
    claim.recalc_amounts(commit=True)

    messages.success(request, "Claim created from invoice.")
    return redirect("web:claim_detail", claim.pk)


@login_required(login_url="web:login")
@permission_required("web.claim_detail", raise_exception=True)
def claim_detail(request, pk):
    claim = get_object_or_404(
        InsuranceClaim.objects.select_related("provider", "invoice", "invoice__patient"),
        pk=pk
    )

    if request.method == "POST":
        form = InsuranceClaimUpdateForm(request.POST, instance=claim)
        if form.is_valid():
            claim = form.save(commit=False)

            # timestamps
            if claim.status == InsuranceClaim.STATUS_SUBMITTED and not claim.submitted_at:
                claim.submitted_at = timezone.now()

            if claim.status in [InsuranceClaim.STATUS_APPROVED, InsuranceClaim.STATUS_REJECTED, InsuranceClaim.STATUS_PAID] and not claim.processed_at:
                claim.processed_at = timezone.now()

            claim.save()
            claim.recalc_amounts(commit=True)

            messages.success(request, "Claim updated.")
            return redirect("web:claim_detail", claim.pk)
    else:
        form = InsuranceClaimUpdateForm(instance=claim)

    return render(request, "web/claim_detail.html", {
        "claim": claim,
        "form": form,
    })

# -------------------------------------------------------------------
# REPORT HELPERS
# -------------------------------------------------------------------
def _get_period_range(period: str, today):
    """
    Returns (start_date, label).
    period: day|week|month|quarter|half|year
    """
    period = (period or "week").lower()

    if period == "day":
        return today, "Today"
    if period == "week":
        return today - timedelta(days=6), "Last 7 days"
    if period == "month":
        return today - timedelta(days=29), "Last 30 days"
    if period == "quarter":
        return today - timedelta(days=89), "Last 90 days"
    if period == "half":
        return today - timedelta(days=179), "Last 180 days"
    # year
    return today - timedelta(days=364), "Last 12 months"


def _json(obj):
    return json.dumps(obj, default=str)


# -------------------------------------------------------------------
# 1) PATIENT REPORT
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.patient_report", raise_exception=True)
def patient_report(request):
    period = request.GET.get("period", "month")
    today = timezone.localdate()
    start_date, period_label = _get_period_range(period, today)

    patients_qs = Patient.objects.filter(is_deleted=False)

    total_patients = patients_qs.count()

    # New patients (safe: if Patient has created_at or created_on)
    new_patients = None
    if hasattr(Patient, "created_at"):
        new_patients = patients_qs.filter(created_at__date__gte=start_date, created_at__date__lte=today).count()
    elif hasattr(Patient, "created_on"):
        new_patients = patients_qs.filter(created_on__date__gte=start_date, created_on__date__lte=today).count()
    else:
        new_patients = 0  # fallback

    # Gender distribution (safe)
    gender_dist = []
    if hasattr(Patient, "gender"):
        gender_dist = (
            patients_qs.values("gender")
            .annotate(count=Count("id"))
            .order_by("-count")
        )

    # Payer distribution (safe)
    payer_dist = []
    if hasattr(Patient, "payer_type"):
        payer_dist = (
            patients_qs.values("payer_type")
            .annotate(count=Count("id"))
            .order_by("-count")
        )

    # Visits trend (last 7 days) using OutpatientVisit.visit_date (you have it)
    trend_start = today - timedelta(days=6)
    visits_by_day = (
        OutpatientVisit.objects.filter(visit_date__gte=trend_start, visit_date__lte=today)
        .values("visit_date")
        .annotate(count=Count("id"))
        .order_by("visit_date")
    )
    labels = [(trend_start + timedelta(days=i)).strftime("%a") for i in range(7)]
    day_map = {v["visit_date"]: v["count"] for v in visits_by_day}
    data = [day_map.get(trend_start + timedelta(days=i), 0) for i in range(7)]

    # Top patients by OPD visits (last 30 days)
    top_patients_raw = (
        OutpatientVisit.objects.filter(visit_date__gte=today - timedelta(days=29), visit_date__lte=today)
        .values("patient_id", "patient__first_name", "patient__last_name")
        .annotate(visits=Count("id"))
        .order_by("-visits")[:10]
    )
    top_patients = []
    for row in top_patients_raw:
        full_name = f"{row.get('patient__first_name','') or ''} {row.get('patient__last_name','') or ''}".strip()
        top_patients.append({
            "patient_id": row["patient_id"],
            "patient_name": full_name or f"Patient #{row['patient_id']}",
            "visits": row["visits"],
        })

    context = {
        "period": period,
        "period_label": period_label,
        "start_date": start_date,
        "end_date": today,

        "total_patients": total_patients,
        "new_patients": new_patients,

        "gender_dist": gender_dist,
        "payer_dist": payer_dist,

        "chart_labels": _json(labels),
        "chart_data": _json(data),

        "top_patients": top_patients,
    }
    return render(request, "web/patient_report.html", context)


# -------------------------------------------------------------------
# 2) OPD REPORT
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.opd_report", raise_exception=True)
def opd_report(request):
    period = request.GET.get("period", "week")
    today = timezone.localdate()
    start_date, period_label = _get_period_range(period, today)

    visits = (
        OutpatientVisit.objects.select_related("patient", "clinic")
        .filter(visit_date__gte=start_date, visit_date__lte=today)
        .order_by("-visit_date", "-id")
    )

    total_visits = visits.count()

    # by clinic
    by_clinic = (
        visits.values("clinic__name")
        .annotate(count=Count("id"))
        .order_by("-count")
    )

    # by status (safe)
    by_status = []
    if hasattr(OutpatientVisit, "status"):
        by_status = visits.values("status").annotate(count=Count("id")).order_by("-count")

    # trend (7 days)
    trend_start = today - timedelta(days=6)
    vbd = (
        OutpatientVisit.objects.filter(visit_date__gte=trend_start, visit_date__lte=today)
        .values("visit_date").annotate(count=Count("id")).order_by("visit_date")
    )
    labels = [(trend_start + timedelta(days=i)).strftime("%a") for i in range(7)]
    m = {x["visit_date"]: x["count"] for x in vbd}
    data = [m.get(trend_start + timedelta(days=i), 0) for i in range(7)]

    recent_visits = visits[:25]

    context = {
        "period": period,
        "period_label": period_label,
        "start_date": start_date,
        "end_date": today,

        "total_visits": total_visits,
        "by_clinic": by_clinic,
        "by_status": by_status,
        "recent_visits": recent_visits,

        "chart_labels": _json(labels),
        "chart_data": _json(data),
    }
    return render(request, "web/opd_report.html", context)


# -------------------------------------------------------------------
# 3) IPD REPORT
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.ipd_report", raise_exception=True)
def ipd_report(request):
    period = request.GET.get("period", "month")
    today = timezone.localdate()
    start_date, period_label = _get_period_range(period, today)

    admissions = (
        InpatientAdmission.objects.select_related("patient", "ward", "bed")
        .filter(admission_date__gte=start_date, admission_date__lte=today)
        .order_by("-admission_date", "-id")
    )

    total_admissions = admissions.count()

    # Active admissions (safe)
    active_status = getattr(InpatientAdmission, "STATUS_ADMITTED", "ADMITTED")
    admitted_patients = InpatientAdmission.objects.filter(status=active_status).count() if hasattr(InpatientAdmission, "status") else 0

    # Bed occupancy
    total_beds = Bed.objects.filter(is_active=True).count() if hasattr(Bed, "is_active") else Bed.objects.count()
    occupied_code = getattr(Bed, "STATUS_OCCUPIED", "OCCUPIED")
    occupied_beds = Bed.objects.filter(status=occupied_code).count() if hasattr(Bed, "status") else 0
    bed_occupancy = 0
    if total_beds > 0:
        bed_occupancy = round((occupied_beds / total_beds) * 100, 1)

    by_ward = admissions.values("ward__name").annotate(count=Count("id")).order_by("-count")

    by_status = []
    if hasattr(InpatientAdmission, "status"):
        by_status = admissions.values("status").annotate(count=Count("id")).order_by("-count")

    recent_admissions = admissions[:25]

    context = {
        "period": period,
        "period_label": period_label,
        "start_date": start_date,
        "end_date": today,

        "total_admissions": total_admissions,
        "admitted_patients": admitted_patients,
        "total_beds": total_beds,
        "occupied_beds": occupied_beds,
        "bed_occupancy": bed_occupancy,

        "by_ward": by_ward,
        "by_status": by_status,
        "recent_admissions": recent_admissions,
    }
    return render(request, "web/ipd_report.html", context)


# -------------------------------------------------------------------
# 4) LAB REPORT
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.lab_report", raise_exception=True)
def lab_report(request):
    period = request.GET.get("period", "week")
    today = timezone.localdate()
    start_date, period_label = _get_period_range(period, today)

    orders = (
        LabOrder.objects.select_related("patient", "clinic", "visit")
        .filter(created_at__date__gte=start_date, created_at__date__lte=today)
        .order_by("-created_at")
    )

    total_orders = orders.count()

    by_status = []
    if hasattr(LabOrder, "status"):
        by_status = orders.values("status").annotate(count=Count("id")).order_by("-count")

    # Pending items count (safe)
    pending_items = 0
    if "LabOrderItem" in globals():
        pending_code = getattr(LabOrderItem, "STATUS_ORDERED", "ORDERED")
        pending_items = LabOrderItem.objects.filter(
            order__in=orders,
            status=pending_code
        ).count() if hasattr(LabOrderItem, "status") else 0

    # trend (7 days)
    trend_start = today - timedelta(days=6)
    vbd = (
        LabOrder.objects.filter(created_at__date__gte=trend_start, created_at__date__lte=today)
        .values("created_at__date").annotate(count=Count("id")).order_by("created_at__date")
    )
    labels = [(trend_start + timedelta(days=i)).strftime("%a") for i in range(7)]
    m = {x["created_at__date"]: x["count"] for x in vbd}
    data = [m.get(trend_start + timedelta(days=i), 0) for i in range(7)]

    context = {
        "period": period,
        "period_label": period_label,
        "start_date": start_date,
        "end_date": today,

        "total_orders": total_orders,
        "by_status": by_status,
        "pending_items": pending_items,

        "recent_orders": orders[:25],

        "chart_labels": _json(labels),
        "chart_data": _json(data),
    }
    return render(request, "web/lab_report.html", context)


# -------------------------------------------------------------------
# 5) IMAGING REPORT
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.imaging_report", raise_exception=True)
def imaging_report(request):
    period = request.GET.get("period", "week")
    today = timezone.localdate()
    start_date, period_label = _get_period_range(period, today)

    orders = (
        ImagingOrder.objects.select_related("patient", "clinic", "visit")
        .filter(created_at__date__gte=start_date, created_at__date__lte=today)
        .order_by("-created_at")
    )

    total_orders = orders.count()

    by_status = []
    if hasattr(ImagingOrder, "status"):
        by_status = orders.values("status").annotate(count=Count("id")).order_by("-count")

    trend_start = today - timedelta(days=6)
    vbd = (
        ImagingOrder.objects.filter(created_at__date__gte=trend_start, created_at__date__lte=today)
        .values("created_at__date").annotate(count=Count("id")).order_by("created_at__date")
    )
    labels = [(trend_start + timedelta(days=i)).strftime("%a") for i in range(7)]
    m = {x["created_at__date"]: x["count"] for x in vbd}
    data = [m.get(trend_start + timedelta(days=i), 0) for i in range(7)]

    context = {
        "period": period,
        "period_label": period_label,
        "start_date": start_date,
        "end_date": today,

        "total_orders": total_orders,
        "by_status": by_status,
        "recent_orders": orders[:25],

        "chart_labels": _json(labels),
        "chart_data": _json(data),
    }
    return render(request, "web/imaging_report.html", context)


# -------------------------------------------------------------------
# 6) PHARMACY REPORT
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.pharmacy_report", raise_exception=True)
def pharmacy_report(request):
    period = request.GET.get("period", "month")
    today = timezone.localdate()
    start_date, period_label = _get_period_range(period, today)

    prescriptions = (
        Prescription.objects
        .select_related("patient", "clinic", "visit")
        .filter(created_at__date__gte=start_date, created_at__date__lte=today)
        .order_by("-created_at")
    )

    total_prescriptions = prescriptions.count()

    # Breakdown by status
    by_status = []
    if hasattr(Prescription, "status"):
        by_status = (
            prescriptions.values("status")
            .annotate(count=Count("id"))
            .order_by("-count")
        )

    # -------- Top drugs (by prescribed qty) --------
    top_drugs = []

    # Detect field type so Coalesce doesn't mix Decimal + Integer
    qty_field = PrescriptionItem._meta.get_field("quantity_prescribed")

    if isinstance(qty_field, DecimalField):
        out_field = DecimalField(
            max_digits=qty_field.max_digits,
            decimal_places=qty_field.decimal_places,
        )
        zero = Value(Decimal("0.00"), output_field=out_field)
    else:
        out_field = IntegerField()
        zero = Value(0, output_field=out_field)

    top_drugs = (
        PrescriptionItem.objects
        .filter(prescription__in=prescriptions)
        .values("drug__name")
        .annotate(
            qty=Coalesce(Sum("quantity_prescribed"), zero, output_field=out_field)
        )
        .order_by("-qty")[:10]
    )

    context = {
        "period": period,
        "period_label": period_label,
        "start_date": start_date,
        "end_date": today,

        "total_prescriptions": total_prescriptions,
        "by_status": by_status,
        "top_drugs": top_drugs,
        "recent_prescriptions": prescriptions[:25],
    }
    return render(request, "web/pharmacy_report.html", context)


# -------------------------------------------------------------------
# 7) INVENTORY REPORT
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.inventory_report", raise_exception=True)
def inventory_report(request):
    q = request.GET.get("q", "").strip()

    drugs = Drug.objects.filter(is_active=True)
    if q:
        drugs = drugs.filter(Q(name__icontains=q) | Q(code__icontains=q) | Q(generic_name__icontains=q))

    # Stock: sum batches (same logic you used in pharmacy_dashboard)
    stock_rows = (
        StockBatch.objects.filter(is_active=True)
        .values("drug_id", "drug__code", "drug__name", "drug__unit", "drug__min_stock_level", "drug__reorder_level")
        .annotate(total_qty=Coalesce(Sum("quantity"), 0))
        .order_by("drug__name")
    )

    # Low stock list
    low_stock = []
    for r in stock_rows:
        reorder = r.get("drug__reorder_level") or r.get("drug__min_stock_level") or 0
        if r["total_qty"] <= reorder:
            low_stock.append(r)

    context = {
        "q": q,
        "stock_rows": stock_rows[:300],
        "low_stock": low_stock[:100],
        "low_stock_count": len(low_stock),
    }
    return render(request, "web/inventory_report.html", context)


# -------------------------------------------------------------------
# 8) SURGERY REPORT
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.surgery_report", raise_exception=True)
def surgery_report(request):
    period = request.GET.get("period", "month")
    today = timezone.localdate()
    start_date, period_label = _get_period_range(period, today)

    orders = (
        SurgeryOrder.objects.select_related("patient", "visit", "admission")
        .filter(created_at__date__gte=start_date, created_at__date__lte=today)
        .order_by("-created_at")
    )

    total_orders = orders.count()

    by_status = []
    if hasattr(SurgeryOrder, "status"):
        by_status = orders.values("status").annotate(count=Count("id")).order_by("-count")

    # Revenue from surgery invoices if you have SOURCE_SURGERY
    source_surgery = getattr(BillingInvoice, "SOURCE_SURGERY", None)
    surgery_revenue = Decimal("0.00")
    if source_surgery:
        surgery_revenue = (
            BillingInvoice.objects.filter(source=source_surgery, created_at__date__gte=start_date, created_at__date__lte=today)
            .aggregate(total=Coalesce(Sum("total_amount"), Decimal("0.00")))["total"]
        )

    context = {
        "period": period,
        "period_label": period_label,
        "start_date": start_date,
        "end_date": today,

        "total_orders": total_orders,
        "by_status": by_status,
        "surgery_revenue": surgery_revenue,
        "recent_orders": orders[:25],
    }
    return render(request, "web/surgery_report.html", context)


# -------------------------------------------------------------------
# 9) INSURANCE / CLAIMS REPORT (NHIF invoices summary)
# -------------------------------------------------------------------
@login_required(login_url="web:login")
@permission_required("web.insurance_report", raise_exception=True)
def insurance_report(request):
    period = request.GET.get("period", "month")
    today = timezone.localdate()
    start_date, period_label = _get_period_range(period, today)

    nhif_code = getattr(BillingInvoice, "PAYER_NHIF", "NHIF")

    invoices = (
        BillingInvoice.objects.select_related("patient")
        .filter(payer_type=nhif_code, created_at__date__gte=start_date, created_at__date__lte=today)
        .order_by("-created_at")
    )

    total_invoices = invoices.count()
    total_invoiced = invoices.aggregate(total=Coalesce(Sum("total_amount"), Decimal("0.00")))["total"]
    total_paid = invoices.aggregate(total=Coalesce(Sum("amount_paid"), Decimal("0.00")))["total"]
    total_balance = invoices.aggregate(total=Coalesce(Sum("balance"), Decimal("0.00")))["total"]

    by_status = invoices.values("status").annotate(count=Count("id")).order_by("-count")

    pending_invoices = invoices.filter(status__in=[
        getattr(BillingInvoice, "STATUS_UNPAID", "UNPAID"),
        getattr(BillingInvoice, "STATUS_PARTIAL", "PARTIAL"),
    ]).count()

    context = {
        "period": period,
        "period_label": period_label,
        "start_date": start_date,
        "end_date": today,

        "total_invoices": total_invoices,
        "pending_invoices": pending_invoices,
        "total_invoiced": total_invoiced,
        "total_paid": total_paid,
        "total_balance": total_balance,
        "by_status": by_status,

        "recent_invoices": invoices[:25],
    }
    return render(request, "web/insurance_report.html", context)



def staff_only(user):
    return user.is_authenticated and user.is_staff


@login_required(login_url="web:login")
@permission_required("web.hospital_profile", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def hospital_profile(request):
    profile = HospitalProfile.get_solo()

    if request.method == "POST":
        form = HospitalProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Hospital profile updated successfully.")
            return redirect("web:hospital_profile")
    else:
        form = HospitalProfileForm(instance=profile)

    return render(request, "web/settings_hospital_profile.html", {"form": form, "profile": profile})


# @login_required(login_url="web:login")
# @permission_required("web.system_preferences", raise_exception=True)
# @user_passes_test(staff_only, login_url="web:login")
# def system_preferences(request):
#     prefs = SystemPreference.get_solo()

#     if request.method == "POST":
#         form = SystemPreferenceForm(request.POST, instance=prefs)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "System preferences updated successfully.")
#             return redirect("web:system_preferences")
#     else:
#         form = SystemPreferenceForm(instance=prefs)

#     return render(request, "web/settings_preferences.html", {"form": form, "prefs": prefs})

@login_required(login_url="web:login")
@permission_required("web.system_preferences", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def system_preferences(request):
    prefs = SystemPreference.get_solo()

    if request.method == "POST":
        form = SystemPreferenceForm(request.POST, instance=prefs)
        if form.is_valid():
            form.save()
            messages.success(request, "System preferences updated successfully.")
            return redirect("web:system_preferences")
    else:
        form = SystemPreferenceForm(instance=prefs)

    backup_form = BackupCreateForm()
    backups = BackupRecord.objects.all().order_by("-created_at")

    return render(
        request,
        "web/settings_preferences.html",
        {
            "form": form,
            "prefs": prefs,
            "backup_form": backup_form,
            "backups": backups,
        },
    )


@login_required(login_url="web:login")
@permission_required("web.system_preferences", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def settings_backup_create(request):
    if request.method != "POST":
        return redirect("web:system_preferences")

    form = BackupCreateForm(request.POST)
    if not form.is_valid():
        prefs = SystemPreference.get_solo()
        settings_form = SystemPreferenceForm(instance=prefs)
        backups = BackupRecord.objects.all().order_by("-created_at")
        return render(
            request,
            "web/settings_preferences.html",
            {
                "form": settings_form,
                "prefs": prefs,
                "backup_form": form,
                "backups": backups,
            },
            status=400,
        )

    backup_type = form.cleaned_data["backup_type"]
    title = form.cleaned_data["title"]
    notes = form.cleaned_data["notes"]

    try:
        record = create_backup_record(
            backup_type=backup_type,
            created_by=request.user,
            title=title,
            notes=notes,
        )
        messages.success(
            request,
            f"{record.get_backup_type_display()} created successfully.",
        )
    except Exception as exc:
        messages.error(request, f"Backup creation failed: {exc}")

    return redirect("web:system_preferences")


@login_required(login_url="web:login")
@permission_required("web.system_preferences", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def settings_backup_download(request, pk):
    record = get_object_or_404(BackupRecord, pk=pk)

    if not record.file:
        messages.error(request, "This backup file is missing.")
        return redirect("web:system_preferences")

    return FileResponse(
        record.file.open("rb"),
        as_attachment=True,
        filename=record.suggested_download_name(),
    )


@login_required(login_url="web:login")
@permission_required("web.system_preferences", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def settings_backup_restore(request, pk):
    if request.method != "POST":
        return redirect("web:system_preferences")

    record = get_object_or_404(BackupRecord, pk=pk)

    try:
        result = restore_backup_record(record, restored_by=request.user)
    except Exception as exc:
        messages.error(request, f"Restore failed: {exc}")
        return redirect("web:system_preferences")

    if result["mode"] == "redirect":
        messages.success(request, result["message"])
        return redirect("web:system_preferences")

    # destructive restore (JSON or FULL) -> current session may be stale
    try:
        logout(request)
    except Exception:
        pass

    login_url = reverse("web:login")
    return HttpResponse(
        f"""
        <!doctype html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Restore Completed</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background: #f3f4f6;
                    padding: 40px;
                }}
                .card {{
                    max-width: 760px;
                    margin: 0 auto;
                    background: #fff;
                    border: 1px solid #ddd;
                    border-radius: 12px;
                    padding: 24px;
                }}
                a {{
                    display: inline-block;
                    margin-top: 10px;
                    text-decoration: none;
                }}
            </style>
        </head>
        <body>
            <div class="card">
                <h2>Restore completed successfully</h2>
                <p>{result["message"]}</p>
                <p>You can now sign in again.</p>
                <a href="{login_url}">Go to login</a>
            </div>
        </body>
        </html>
        """
    )


@login_required(login_url="web:login")
@permission_required("web.system_preferences", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def settings_backup_delete(request, pk):
    if request.method != "POST":
        return redirect("web:system_preferences")

    record = get_object_or_404(BackupRecord, pk=pk)

    try:
        if record.file:
            record.file.delete(save=False)
        record.delete()
        messages.success(request, "Backup deleted successfully.")
    except Exception as exc:
        messages.error(request, f"Failed to delete backup: {exc}")

    return redirect("web:system_preferences")

@login_required(login_url="web:login")
@permission_required("web.sms_center", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def sms_center(request):
    form = ManualSmsForm()

    if request.method == "POST":
        if not request.user.has_perm("web.sms_send_manual"):
            messages.error(request, "You don't have permission to send manual SMS.")
            return redirect("web:sms_center")

        form = ManualSmsForm(request.POST)
        if form.is_valid():
            recipient_type = form.cleaned_data["recipient_type"]
            phone_number = form.cleaned_data.get("phone_number")
            staff = form.cleaned_data.get("staff")
            patient = form.cleaned_data.get("patient")
            message = form.cleaned_data["message"]

            if recipient_type == ManualSmsForm.RECIPIENT_STAFF and staff:
                phone_number = staff.phone_number
                rec_type = SmsMessageLog.RECIPIENT_STAFF
            elif recipient_type == ManualSmsForm.RECIPIENT_PATIENT and patient:
                phone_number = patient.phone_number
                rec_type = SmsMessageLog.RECIPIENT_PATIENT
            else:
                rec_type = SmsMessageLog.RECIPIENT_NUMBER

            ok, log = send_sms_message(
                phone_number=phone_number,
                message=message,
                source=SmsMessageLog.SOURCE_MANUAL,
                recipient_type=rec_type,
                patient=patient,
                staff=staff,
                sent_by=request.user,
            )

            if ok:
                messages.success(request, "SMS sent successfully.")
                return redirect("web:sms_center")

            messages.error(request, f"SMS sending failed: {log.error_message or 'Unknown error'}")

    logs = SmsMessageLog.objects.select_related(
        "patient",
        "staff",
        "invoice",
        "payment",
        "sent_by",
    ).all()[:50]

    return render(
        request,
        "web/sms_center.html",
        {
            "form": form,
            "logs": logs,
        },
    )
    
    
# -----------------------------
# Departments & Services (Clinics link)
# -----------------------------

@login_required(login_url="web:login")
@permission_required("web.department_list", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def department_list(request):
    q = request.GET.get("q", "").strip()

    departments = Department.objects.all()
    if q:
        # works for common fields (name/code/description) safely
        from django.db.models import Q
        departments = departments.filter(
            Q(name__icontains=q) | Q(code__icontains=q) | Q(description__icontains=q)
        )

    departments = departments.order_by("name")

    # services (clinics) already exist in your system
    clinics = Clinic.objects.all().order_by("name")[:10]

    context = {
        "q": q,
        "departments": departments,
        "clinics_preview": clinics,
    }
    return render(request, "web/settings_department_list.html", context)


@login_required(login_url="web:login")
@permission_required("web.department_create", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def department_create(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Department created successfully.")
            return redirect("web:department_list")
    else:
        form = DepartmentForm()

    return render(request, "web/settings_department_form.html", {"form": form, "mode": "create"})


@login_required(login_url="web:login")
@permission_required("web.department_update", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            messages.success(request, "Department updated successfully.")
            return redirect("web:department_list")
    else:
        form = DepartmentForm(instance=department)

    return render(
        request,
        "web/settings_department_form.html",
        {"form": form, "mode": "update", "department": department},
    )


@login_required(login_url="web:login")
@permission_required("web.department_delete", raise_exception=True)
@user_passes_test(staff_only, login_url="web:login")
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        department.delete()
        messages.success(request, "Department deleted successfully.")
        return redirect("web:department_list")

    return render(
        request,
        "web/settings_department_confirm_delete.html",
        {"department": department},
    )


def _role_label(user):
    if user.is_superuser:
        return "System Admin"
    g = user.groups.first()
    return g.name if g else "Staff"


def _permissions_by_app():
    perms = Permission.objects.select_related("content_type").order_by(
        "content_type__app_label", "content_type__model", "name"
    )
    grouped = {}
    for p in perms:
        grouped.setdefault(p.content_type.app_label, []).append(p)
    return grouped


@login_required
@permission_required("web.role_list", raise_exception=True)
def role_list(request):
    q = (request.GET.get("q") or "").strip()
    roles = Group.objects.all().order_by("name")

    if q:
        roles = roles.filter(name__icontains=q)

    data = []
    for r in roles:
        data.append({
            "obj": r,
            "users_count": r.user_set.count(),
            "perms_count": r.permissions.count(),
        })

    context = {
        "q": q,
        "roles_data": data,
        "user_role": _role_label(request.user),

        # hizi nazo zibadilike ziendane na web.* (custom)
        "can_add_role": request.user.has_perm("web.role_create"),
        "can_change_role": request.user.has_perm("web.role_update"),
        "can_delete_role": request.user.has_perm("web.role_delete"),
    }
    return render(request, "web/role_list.html", context)


@login_required
@permission_required("web.role_create", raise_exception=True)
def role_create(request):
    from .forms import RoleForm

    perms_by_app = _permissions_by_app()

    if request.method == "POST":
        form = RoleForm(request.POST)
        selected_perm_ids = request.POST.getlist("permissions")

        if form.is_valid():
            role = form.save()
            role.permissions.set(Permission.objects.filter(id__in=selected_perm_ids))
            messages.success(request, "Role created successfully.")
            return redirect("web:role_list")
    else:
        form = RoleForm()
        selected_perm_ids = []

    context = {
        "form": form,
        "is_edit": False,
        "perms_by_app": perms_by_app,
        "selected_perm_ids": [int(x) for x in selected_perm_ids if str(x).isdigit()],
        "user_role": _role_label(request.user),
    }
    return render(request, "web/role_form.html", context)


@login_required
@permission_required("web.role_update", raise_exception=True)
def role_update(request, pk):
    from .forms import RoleForm

    role = get_object_or_404(Group, pk=pk)
    perms_by_app = _permissions_by_app()

    if request.method == "POST":
        form = RoleForm(request.POST, instance=role)
        selected_perm_ids = request.POST.getlist("permissions")

        if form.is_valid():
            role = form.save()
            role.permissions.set(Permission.objects.filter(id__in=selected_perm_ids))
            messages.success(request, "Role updated successfully.")
            return redirect("web:role_list")
    else:
        form = RoleForm(instance=role)
        selected_perm_ids = list(role.permissions.values_list("id", flat=True))

    context = {
        "form": form,
        "role": role,
        "is_edit": True,
        "perms_by_app": perms_by_app,
        "selected_perm_ids": [int(x) for x in selected_perm_ids],
        "user_role": _role_label(request.user),
    }
    return render(request, "web/role_form.html", context)


@login_required
@permission_required("web.role_delete", raise_exception=True)
def role_delete(request, pk):
    role = get_object_or_404(Group, pk=pk)

    protected_names = {"System Admin", "Admin"}
    if role.name in protected_names:
        messages.error(request, "This role is protected and cannot be deleted.")
        return redirect("web:role_list")

    if request.method == "POST":
        role.delete()
        messages.success(request, "Role deleted successfully.")
        return redirect("web:role_list")

    return render(
        request,
        "web/role_confirm_delete.html",
        {"role": role, "user_role": _role_label(request.user)}
    )


@login_required(login_url="web:login")
def about_developer(request):
    """
    About Developer page (static info). You can later connect it to DB if you want.
    """
    context = {
        "developer": {
            "full_name": "Piason Vitus Ngiliule",
            "title": "Full-Stack Developer (Django / React Native) & Founder at Worntech Solutions",
            "company": "Worntech Solutions",
            "location": "Tanzania",
            "email": "worntechinfo@gmail.com",
            "phone": "+255 710 891 288",
            "website": "https://worntechonline.shop",
            "github": "https://github.com/",
            "linkedin": "https://www.linkedin.com/",
        }
    }
    return render(request, "web/about_developer.html", context)



# ----------------------------
# Helpers: filter + safe search
# ----------------------------
def _patient_field_names():
    # concrete field names tu (avoid relations)
    return {f.name for f in Patient._meta.concrete_fields}


def _build_search_q(q_text: str):
    """
    Build Q() search safely based on existing fields in Patient model.
    """
    if not q_text:
        return Q()

    fields_to_try = [
        "patient_number",
        "first_name",
        "middle_name",
        "last_name",
        "full_name",          # kama ni field (si property) itatumika
        "phone_number",
        "phone",
        "email",
        "national_id",
        "nhif_number",
        "nhif_scheme",
    ]
    available = _patient_field_names()

    q_obj = Q()
    for fname in fields_to_try:
        if fname in available:
            q_obj |= Q(**{f"{fname}__icontains": q_text})
    return q_obj


def _filtered_patients_queryset(request):
    """
    Apply filters exactly like patient_list page.
    """
    q = (request.GET.get("q") or "").strip()
    gender = (request.GET.get("gender") or "").strip()
    status = (request.GET.get("status") or "").strip()
    payer_type = (request.GET.get("payer_type") or "").strip()

    qs = Patient.objects.all()

    if q:
        qs = qs.filter(_build_search_q(q))

    available = _patient_field_names()

    if gender and "gender" in available:
        qs = qs.filter(gender=gender)

    if status and "status" in available:
        qs = qs.filter(status=status)

    if payer_type and "payer_type" in available:
        qs = qs.filter(payer_type=payer_type)

    # order nzuri (badilisha kama unataka)
    if "registration_date" in available:
        qs = qs.order_by("-registration_date")
    elif "created_at" in available:
        qs = qs.order_by("-created_at")
    else:
        qs = qs.order_by("id")

    return qs


def _patient_row(p):
    """
    Normalize row values without breaking if some attrs missing.
    """
    def g(attr, default=""):
        val = getattr(p, attr, default)
        return default if val is None else val

    # full_name: jaribu property, kisha fallback
    full_name = ""
    if hasattr(p, "full_name"):
        try:
            full_name = str(p.full_name)
        except Exception:
            full_name = ""
    if not full_name:
        full_name = " ".join([str(x) for x in [g("first_name"), g("middle_name"), g("last_name")] if x]).strip()

    reg_dt = g("registration_date", "")
    if reg_dt:
        try:
            reg_dt = timezone.localtime(reg_dt).strftime("%d %b %Y %H:%M")
        except Exception:
            reg_dt = str(reg_dt)

    return [
        str(g("patient_number", "")),
        full_name,
        str(g("phone_number", g("phone", ""))),
        str(g("gender", "")),
        str(g("status", "")),
        str(g("payer_type", "")),
        str(g("nhif_number", "")),
        str(g("nhif_scheme", "")),
        reg_dt,
    ]


# ----------------------------
# CSV Export
# ----------------------------
@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_export_csv(request):
    qs = _filtered_patients_queryset(request)

    now = timezone.localtime(timezone.now()).strftime("%Y%m%d_%H%M")
    filename = f"patients_{now}.csv"

    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'

    # utf-8-sig helps Excel open Swahili chars nicely
    response.write("\ufeff")

    writer = csv.writer(response)
    writer.writerow([
        "Patient No.", "Name", "Phone", "Gender", "Status",
        "Payer", "NHIF No.", "NHIF Scheme", "Registered"
    ])

    for p in qs:
        writer.writerow(_patient_row(p))

    return response


# ----------------------------
# Excel Export (XLSX)
# ----------------------------
@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_export_excel(request):
    qs = _filtered_patients_queryset(request)

    wb = Workbook()
    ws = wb.active
    ws.title = "Patients"

    headers = [
        "Patient No.", "Name", "Phone", "Gender", "Status",
        "Payer", "NHIF No.", "NHIF Scheme", "Registered"
    ]
    ws.append(headers)

    # header style
    header_font = Font(bold=True)
    for col in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=col)
        cell.font = header_font
        cell.alignment = Alignment(vertical="center")

    # data
    for p in qs:
        ws.append(_patient_row(p))

    # autosize (basic)
    for col_cells in ws.columns:
        max_len = 0
        col_letter = col_cells[0].column_letter
        for cell in col_cells:
            val = "" if cell.value is None else str(cell.value)
            if len(val) > max_len:
                max_len = len(val)
        ws.column_dimensions[col_letter].width = min(max_len + 2, 45)

    # output
    now = timezone.localtime(timezone.now()).strftime("%Y%m%d_%H%M")
    filename = f"patients_{now}.xlsx"

    bio = BytesIO()
    wb.save(bio)
    bio.seek(0)

    response = HttpResponse(
        bio.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


# ----------------------------
# Word Export (DOCX)
# ----------------------------
@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_export_word(request):
    qs = _filtered_patients_queryset(request)

    doc = Document()
    doc.add_heading("Patients", level=1)

    # filters summary
    q = (request.GET.get("q") or "").strip()
    gender = (request.GET.get("gender") or "").strip()
    status = (request.GET.get("status") or "").strip()
    payer_type = (request.GET.get("payer_type") or "").strip()

    filters_line = f"Filters: q={q or '-'} | gender={gender or '-'} | status={status or '-'} | payer={payer_type or '-'}"
    doc.add_paragraph(filters_line)

    doc.add_paragraph(f"Generated: {timezone.localtime(timezone.now()).strftime('%d %b %Y %H:%M')}")

    headers = [
        "Patient No.", "Name", "Phone", "Gender", "Status",
        "Payer", "NHIF No.", "NHIF Scheme", "Registered"
    ]

    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h

    for p in qs:
        row = table.add_row().cells
        vals = _patient_row(p)
        for i, v in enumerate(vals):
            row[i].text = "" if v is None else str(v)

    bio = BytesIO()
    doc.save(bio)
    bio.seek(0)

    now = timezone.localtime(timezone.now()).strftime("%Y%m%d_%H%M")
    filename = f"patients_{now}.docx"

    response = HttpResponse(
        bio.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


# ----------------------------
# PDF Export
# ----------------------------
@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_export_pdf(request):
    qs = _filtered_patients_queryset(request)

    q = (request.GET.get("q") or "").strip()
    gender = (request.GET.get("gender") or "").strip()
    status = (request.GET.get("status") or "").strip()
    payer_type = (request.GET.get("payer_type") or "").strip()

    now = timezone.localtime(timezone.now())
    filename = f"patients_{now.strftime('%Y%m%d_%H%M')}.pdf"

    bio = BytesIO()
    doc = SimpleDocTemplate(
        bio,
        pagesize=A4,
        leftMargin=14 * mm,
        rightMargin=14 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
        title="Patients",
    )

    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("Patients", styles["Title"]))
    story.append(Paragraph(
        f"Generated: {now.strftime('%d %b %Y %H:%M')}",
        styles["Normal"]
    ))
    story.append(Paragraph(
        f"Filters: q={q or '-'} | gender={gender or '-'} | status={status or '-'} | payer={payer_type or '-'}",
        styles["Normal"]
    ))
    story.append(Spacer(1, 8))

    data = [[
        "Patient No.", "Name", "Phone", "Gender", "Status", "Payer", "NHIF No.", "Registered"
    ]]

    for p in qs:
        row = _patient_row(p)
        data.append([row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[8]])

    tbl = Table(data, repeatRows=1, colWidths=[24*mm, 55*mm, 28*mm, 16*mm, 20*mm, 18*mm, 25*mm, 26*mm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F3F5")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 9),
        ("ALIGN", (0, 0), (-1, 0), "LEFT"),

        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#D0D4D9")),
        ("FONTSIZE", (0, 1), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FAFBFC")]),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))

    story.append(tbl)
    doc.build(story)

    bio.seek(0)
    response = HttpResponse(bio.getvalue(), content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response



# -----------------------------------------
# Helpers
# -----------------------------------------
def _patients_filtered_qs(request):
    """
    Returns queryset of patients filtered by request GET params:
    q, gender, status, payer_type
    """
    q = (request.GET.get("q") or "").strip()
    gender = (request.GET.get("gender") or "").strip()
    status = (request.GET.get("status") or "").strip()
    payer_type = (request.GET.get("payer_type") or "").strip()

    qs = Patient.objects.all().order_by("-registration_date")

    if q:
        qs = qs.filter(
            Q(full_name__icontains=q)
            | Q(patient_number__icontains=q)
            | Q(phone_number__icontains=q)
            | Q(email__icontains=q)
            | Q(national_id__icontains=q)
            | Q(nhif_number__icontains=q)
        )

    if gender:
        qs = qs.filter(gender=gender)

    if status:
        qs = qs.filter(status=status)

    if payer_type:
        qs = qs.filter(payer_type=payer_type)

    return qs


def _filename(prefix, ext):
    ts = timezone.now().strftime("%Y%m%d_%H%M%S")
    return f"{prefix}_{ts}.{ext}"


def _patient_gender_label(p):
    if p.gender == "M":
        return "Male"
    if p.gender == "F":
        return "Female"
    return "Other"


# -----------------------------------------
# EXPORT: PATIENT LIST (Filtered)
# -----------------------------------------
@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_export_csv(request):
    qs = _patients_filtered_qs(request)

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{_filename("patients", "csv")}"'

    w = csv.writer(response)
    w.writerow([
        "Patient No", "Full Name", "Phone", "Gender", "Status", "Payer",
        "NHIF Number", "NHIF Scheme", "Registered"
    ])

    for p in qs:
        w.writerow([
            p.patient_number,
            p.full_name,
            p.phone_number or "",
            _patient_gender_label(p),
            p.get_status_display() if hasattr(p, "get_status_display") else (p.status or ""),
            p.payer_type or "",
            p.nhif_number or "",
            p.nhif_scheme or "",
            timezone.localtime(p.registration_date).strftime("%Y-%m-%d %H:%M") if p.registration_date else "",
        ])

    return response


@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_export_excel(request):
    # Import inside view (avoid ModuleNotFoundError at startup)
    try:
        from openpyxl import Workbook
    except Exception:
        return HttpResponse(
            "openpyxl haipo. Install: pip install openpyxl",
            status=500,
            content_type="text/plain",
        )

    qs = _patients_filtered_qs(request)

    wb = Workbook()
    ws = wb.active
    ws.title = "Patients"

    ws.append([
        "Patient No", "Full Name", "Phone", "Gender", "Status", "Payer",
        "NHIF Number", "NHIF Scheme", "Registered"
    ])

    for p in qs:
        ws.append([
            p.patient_number,
            p.full_name,
            p.phone_number or "",
            _patient_gender_label(p),
            p.get_status_display() if hasattr(p, "get_status_display") else (p.status or ""),
            p.payer_type or "",
            p.nhif_number or "",
            p.nhif_scheme or "",
            timezone.localtime(p.registration_date).strftime("%Y-%m-%d %H:%M") if p.registration_date else "",
        ])

    buf = BytesIO()
    wb.save(buf)
    buf.seek(0)

    response = HttpResponse(
        buf.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = f'attachment; filename="{_filename("patients", "xlsx")}"'
    return response


@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_export_word(request):
    # Import inside view (avoid wrong 'docx' package crash)
    try:
        from docx import Document
    except Exception:
        return HttpResponse(
            "python-docx haipo au umeinstall 'docx' mbaya. Fanya:\n"
            "pip uninstall docx -y\n"
            "pip install python-docx",
            status=500,
            content_type="text/plain",
        )

    qs = _patients_filtered_qs(request)

    doc = Document()
    doc.add_heading("Patients Export", level=1)
    doc.add_paragraph(f"Generated: {timezone.now().strftime('%Y-%m-%d %H:%M')}")

    table = doc.add_table(rows=1, cols=9)
    hdr = table.rows[0].cells
    hdr[0].text = "Patient No"
    hdr[1].text = "Full Name"
    hdr[2].text = "Phone"
    hdr[3].text = "Gender"
    hdr[4].text = "Status"
    hdr[5].text = "Payer"
    hdr[6].text = "NHIF Number"
    hdr[7].text = "NHIF Scheme"
    hdr[8].text = "Registered"

    for p in qs:
        row = table.add_row().cells
        row[0].text = str(p.patient_number or "")
        row[1].text = str(p.full_name or "")
        row[2].text = str(p.phone_number or "")
        row[3].text = str(_patient_gender_label(p))
        row[4].text = str(p.get_status_display() if hasattr(p, "get_status_display") else (p.status or ""))
        row[5].text = str(p.payer_type or "")
        row[6].text = str(p.nhif_number or "")
        row[7].text = str(p.nhif_scheme or "")
        row[8].text = str(timezone.localtime(p.registration_date).strftime("%Y-%m-%d %H:%M") if p.registration_date else "")

    buf = BytesIO()
    doc.save(buf)
    buf.seek(0)

    response = HttpResponse(
        buf.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
    response["Content-Disposition"] = f'attachment; filename="{_filename("patients", "docx")}"'
    return response


@login_required(login_url="web:login")
@permission_required("web.patient_list", raise_exception=True)
def patient_export_pdf(request):
    # Import inside view
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet
    except Exception:
        return HttpResponse(
            "reportlab haipo. Install: pip install reportlab",
            status=500,
            content_type="text/plain",
        )

    qs = _patients_filtered_qs(request)

    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("Patients Export", styles["Title"]))
    elements.append(Paragraph(f"Generated: {timezone.now().strftime('%Y-%m-%d %H:%M')}", styles["Normal"]))
    elements.append(Spacer(1, 10))

    data = [[
        "Patient No", "Name", "Phone", "Gender", "Status", "Payer", "NHIF No", "Registered"
    ]]

    for p in qs:
        data.append([
            str(p.patient_number or ""),
            str(p.full_name or ""),
            str(p.phone_number or ""),
            _patient_gender_label(p),
            str(p.get_status_display() if hasattr(p, "get_status_display") else (p.status or "")),
            str(p.payer_type or ""),
            str(p.nhif_number or ""),
            timezone.localtime(p.registration_date).strftime("%Y-%m-%d %H:%M") if p.registration_date else "",
        ])

    table = Table(data, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.whitesmoke]),
    ]))

    elements.append(table)
    doc.build(elements)

    pdf = buf.getvalue()
    buf.close()

    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{_filename("patients", "pdf")}"'
    return response


# -----------------------------------------
# EXPORT: PATIENT DETAIL (Single)
# -----------------------------------------
@login_required(login_url="web:login")
@permission_required("web.patient_view", raise_exception=True)  # kama haipo, badili kuwa web.patient_list
def patient_detail_export_csv(request, pk):
    p = get_object_or_404(Patient, pk=pk)

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{_filename(f"patient_{p.patient_number}", "csv")}"'

    w = csv.writer(response)
    w.writerow(["Field", "Value"])
    w.writerow(["Patient No", p.patient_number])
    w.writerow(["Full Name", p.full_name])
    w.writerow(["Gender", _patient_gender_label(p)])
    w.writerow(["Phone", p.phone_number or ""])
    w.writerow(["Alt Phone", p.alt_phone_number or ""])
    w.writerow(["Email", p.email or ""])
    w.writerow(["National ID", p.national_id or ""])
    w.writerow(["Occupation", p.occupation or ""])
    w.writerow(["Address", p.address or ""])
    w.writerow(["City", p.city or ""])
    w.writerow(["Region", p.region or ""])
    w.writerow(["Country", p.country or ""])
    w.writerow(["Status", p.get_status_display() if hasattr(p, "get_status_display") else (p.status or "")])
    w.writerow(["Payer Type", p.payer_type or ""])
    w.writerow(["NHIF Number", p.nhif_number or ""])
    w.writerow(["NHIF Scheme", p.nhif_scheme or ""])
    w.writerow(["Registered", timezone.localtime(p.registration_date).strftime("%Y-%m-%d %H:%M") if p.registration_date else ""])
    return response


@login_required(login_url="web:login")
@permission_required("web.patient_view", raise_exception=True)
def patient_detail_export_excel(request, pk):
    try:
        from openpyxl import Workbook
    except Exception:
        return HttpResponse("Install openpyxl: pip install openpyxl", status=500, content_type="text/plain")

    p = get_object_or_404(Patient, pk=pk)

    wb = Workbook()
    ws = wb.active
    ws.title = "Patient Details"

    ws.append(["Patient Details"])
    ws.append(["Generated", timezone.now().strftime("%Y-%m-%d %H:%M")])
    ws.append([])

    rows = [
        ("Patient No", p.patient_number),
        ("Full Name", p.full_name),
        ("Gender", _patient_gender_label(p)),
        ("Date of Birth", p.date_of_birth.strftime("%Y-%m-%d") if p.date_of_birth else ""),
        ("Marital Status", p.get_marital_status_display() if hasattr(p, "get_marital_status_display") else ""),
        ("Phone", p.phone_number or ""),
        ("Alt Phone", p.alt_phone_number or ""),
        ("Email", p.email or ""),
        ("National ID", p.national_id or ""),
        ("Occupation", p.occupation or ""),
        ("Address", p.address or ""),
        ("City", p.city or ""),
        ("Region", p.region or ""),
        ("Country", p.country or ""),
        ("Status", p.get_status_display() if hasattr(p, "get_status_display") else (p.status or "")),
        ("Payer Type", p.payer_type or ""),
        ("NHIF Number", p.nhif_number or ""),
        ("NHIF Scheme", p.nhif_scheme or ""),
        ("Registered", timezone.localtime(p.registration_date).strftime("%Y-%m-%d %H:%M") if p.registration_date else ""),
    ]

    for k, v in rows:
        ws.append([k, str(v)])

    buf = BytesIO()
    wb.save(buf)
    buf.seek(0)

    response = HttpResponse(
        buf.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = f'attachment; filename="{_filename(f"patient_{p.patient_number}", "xlsx")}"'
    return response


@login_required(login_url="web:login")
@permission_required("web.patient_view", raise_exception=True)
def patient_detail_export_word(request, pk):
    try:
        from docx import Document
    except Exception:
        return HttpResponse(
            "Fix Word export:\n"
            "pip uninstall docx -y\n"
            "pip install python-docx",
            status=500,
            content_type="text/plain",
        )

    p = get_object_or_404(Patient, pk=pk)

    doc = Document()
    doc.add_heading("Patient Summary", level=1)
    doc.add_paragraph(f"Generated: {timezone.now().strftime('%Y-%m-%d %H:%M')}")
    doc.add_paragraph(f"Patient No: {p.patient_number}")
    doc.add_paragraph(f"Full Name: {p.full_name}")

    doc.add_heading("Details", level=2)
    table = doc.add_table(rows=0, cols=2)

    def add_row(k, v):
        row = table.add_row().cells
        row[0].text = str(k)
        row[1].text = str(v if v is not None else "")

    add_row("Gender", _patient_gender_label(p))
    add_row("Date of Birth", p.date_of_birth.strftime("%Y-%m-%d") if p.date_of_birth else "")
    add_row("Phone", p.phone_number or "")
    add_row("Alt Phone", p.alt_phone_number or "")
    add_row("Email", p.email or "")
    add_row("National ID", p.national_id or "")
    add_row("Occupation", p.occupation or "")
    add_row("Address", p.address or "")
    add_row("City / Region", f"{p.city or ''}{', ' if p.city and p.region else ''}{p.region or ''}")
    add_row("Country", p.country or "")
    add_row("Status", p.get_status_display() if hasattr(p, "get_status_display") else (p.status or ""))
    add_row("Payer Type", p.payer_type or "")
    add_row("NHIF Number", p.nhif_number or "")
    add_row("NHIF Scheme", p.nhif_scheme or "")
    add_row("Registered", timezone.localtime(p.registration_date).strftime("%Y-%m-%d %H:%M") if p.registration_date else "")

    buf = BytesIO()
    doc.save(buf)
    buf.seek(0)

    response = HttpResponse(
        buf.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
    response["Content-Disposition"] = f'attachment; filename="{_filename(f"patient_{p.patient_number}", "docx")}"'
    return response


@login_required(login_url="web:login")
@permission_required("web.patient_view", raise_exception=True)
def patient_detail_export_pdf(request, pk):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib import colors
    except Exception:
        return HttpResponse("Install reportlab: pip install reportlab", status=500, content_type="text/plain")

    p = get_object_or_404(Patient, pk=pk)

    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("Patient Summary", styles["Title"]))
    elements.append(Paragraph(f"Generated: {timezone.now().strftime('%Y-%m-%d %H:%M')}", styles["Normal"]))
    elements.append(Spacer(1, 8))

    data = [
        ["Patient No", str(p.patient_number or "")],
        ["Full Name", str(p.full_name or "")],
        ["Gender", _patient_gender_label(p)],
        ["Date of Birth", p.date_of_birth.strftime("%Y-%m-%d") if p.date_of_birth else ""],
        ["Phone", str(p.phone_number or "")],
        ["Alt Phone", str(p.alt_phone_number or "")],
        ["Email", str(p.email or "")],
        ["National ID", str(p.national_id or "")],
        ["Occupation", str(p.occupation or "")],
        ["Address", str(p.address or "")],
        ["City / Region", f"{p.city or ''}{', ' if p.city and p.region else ''}{p.region or ''}"],
        ["Country", str(p.country or "")],
        ["Status", str(p.get_status_display() if hasattr(p, "get_status_display") else (p.status or ""))],
        ["Payer Type", str(p.payer_type or "")],
        ["NHIF Number", str(p.nhif_number or "")],
        ["NHIF Scheme", str(p.nhif_scheme or "")],
        ["Registered", timezone.localtime(p.registration_date).strftime("%Y-%m-%d %H:%M") if p.registration_date else ""],
    ]

    table = Table(data, colWidths=[120, 400])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
        ("BACKGROUND", (0, 0), (0, -1), colors.whitesmoke),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))

    elements.append(table)
    doc.build(elements)

    pdf = buf.getvalue()
    buf.close()

    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{_filename(f"patient_{p.patient_number}", "pdf")}"'
    return response





# ------------------------------
# Helpers
# ------------------------------
def _clean_param(val):
    """
    Huge fix: treat None/"None"/"null"/"undefined"/"" as empty.
    """
    if val is None:
        return ""
    s = str(val).strip()
    if s.lower() in ("none", "null", "undefined"):
        return ""
    return s

def _opd_visits_filtered_qs(request):
    qs = (
        OutpatientVisit.objects
        .select_related("patient", "clinic")
        .order_by("-visit_date", "-arrival_time", "-id")
    )

    q = _clean_param(request.GET.get("q", ""))
    clinic_id = _clean_param(request.GET.get("clinic", ""))
    status = _clean_param(request.GET.get("status", ""))
    date_str = _clean_param(request.GET.get("date", ""))

    # 🔎 Search
    if q:
        qs = qs.filter(
            Q(patient__patient_number__icontains=q)
            | Q(patient__first_name__icontains=q)
            | Q(patient__last_name__icontains=q)
            | Q(chief_complaint__icontains=q)
        )

    # 🏥 Clinic filter (ONLY if numeric)
    if clinic_id.isdigit():
        qs = qs.filter(clinic_id=int(clinic_id))

    # 📌 Status
    if status:
        qs = qs.filter(status=status)

    # 📅 Date
    if date_str:
        d = parse_date(date_str)
        if d:
            qs = qs.filter(visit_date=d)

    return qs



def _visit_status_label(v):
    # fallback: v.get_status_display if exists
    try:
        return v.get_status_display()
    except Exception:
        return str(v.status or "")


# ------------------------------
# PRINT (printer-friendly page)
# ------------------------------
@login_required(login_url="web:login")
@permission_required("web.opd_visit_list", raise_exception=True)
def opd_visit_list_print(request):
    """
    Printer-friendly HTML page (prints only the table area nicely).
    """
    visits = _opd_visits_filtered_qs(request)
    context = {"visits": visits}
    return render(request, "web/opd_visit_list_print.html", context)


# ------------------------------
# EXPORTS: LIST (Filtered)
# ------------------------------
@login_required(login_url="web:login")
@permission_required("web.opd_visit_list", raise_exception=True)
def opd_visit_export_csv(request):
    visits = _opd_visits_filtered_qs(request)

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{_filename("opd_visits", "csv")}"'
    w = csv.writer(response)

    w.writerow(["Visit date", "Time", "Patient", "Patient No", "Clinic", "Chief complaint", "Status"])

    for v in visits:
        w.writerow([
            str(v.visit_date or ""),
            v.arrival_time.strftime("%H:%M") if v.arrival_time else "",
            str(v.patient or ""),
            getattr(v.patient, "patient_number", "") if v.patient else "",
            getattr(v.clinic, "name", "") if v.clinic else "",
            (v.chief_complaint or ""),
            _visit_status_label(v),
        ])

    return response


@login_required(login_url="web:login")
@permission_required("web.opd_visit_list", raise_exception=True)
def opd_visit_export_excel(request):
    try:
        from openpyxl import Workbook
    except Exception:
        return HttpResponse(
            "openpyxl haipo. Install: pip install openpyxl",
            status=500,
            content_type="text/plain",
        )

    visits = _opd_visits_filtered_qs(request)

    wb = Workbook()
    ws = wb.active
    ws.title = "OPD Visits"

    ws.append(["OPD Visits Export"])
    ws.append(["Generated", timezone.now().strftime("%Y-%m-%d %H:%M")])
    ws.append([])

    ws.append(["Visit date", "Time", "Patient", "Patient No", "Clinic", "Chief complaint", "Status"])

    for v in visits:
        ws.append([
            str(v.visit_date or ""),
            v.arrival_time.strftime("%H:%M") if v.arrival_time else "",
            str(v.patient or ""),
            getattr(v.patient, "patient_number", "") if v.patient else "",
            getattr(v.clinic, "name", "") if v.clinic else "",
            (v.chief_complaint or ""),
            _visit_status_label(v),
        ])

    buf = BytesIO()
    wb.save(buf)
    buf.seek(0)

    response = HttpResponse(
        buf.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = f'attachment; filename="{_filename("opd_visits", "xlsx")}"'
    return response


@login_required(login_url="web:login")
@permission_required("web.opd_visit_list", raise_exception=True)
def opd_visit_export_word(request):
    try:
        from docx import Document
    except Exception:
        return HttpResponse(
            "python-docx haipo au umeinstall 'docx' mbaya. Fanya:\n"
            "pip uninstall docx -y\n"
            "pip install python-docx",
            status=500,
            content_type="text/plain",
        )

    visits = _opd_visits_filtered_qs(request)

    doc = Document()
    doc.add_heading("OPD Visits Export", level=1)
    doc.add_paragraph(f"Generated: {timezone.now().strftime('%Y-%m-%d %H:%M')}")

    table = doc.add_table(rows=1, cols=7)
    hdr = table.rows[0].cells
    hdr[0].text = "Visit date"
    hdr[1].text = "Time"
    hdr[2].text = "Patient"
    hdr[3].text = "Patient No"
    hdr[4].text = "Clinic"
    hdr[5].text = "Chief complaint"
    hdr[6].text = "Status"

    for v in visits:
        row = table.add_row().cells
        row[0].text = str(v.visit_date or "")
        row[1].text = v.arrival_time.strftime("%H:%M") if v.arrival_time else ""
        row[2].text = str(v.patient or "")
        row[3].text = str(getattr(v.patient, "patient_number", "") if v.patient else "")
        row[4].text = str(getattr(v.clinic, "name", "") if v.clinic else "")
        row[5].text = str(v.chief_complaint or "")
        row[6].text = str(_visit_status_label(v))

    buf = BytesIO()
    doc.save(buf)
    buf.seek(0)

    response = HttpResponse(
        buf.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
    response["Content-Disposition"] = f'attachment; filename="{_filename("opd_visits", "docx")}"'
    return response


@login_required(login_url="web:login")
@permission_required("web.opd_visit_list", raise_exception=True)
def opd_visit_export_pdf(request):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib import colors
    except Exception:
        return HttpResponse(
            "reportlab haipo. Install: pip install reportlab",
            status=500,
            content_type="text/plain",
        )

    visits = _opd_visits_filtered_qs(request)

    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("OPD Visits Export", styles["Title"]))
    elements.append(Paragraph(f"Generated: {timezone.now().strftime('%Y-%m-%d %H:%M')}", styles["Normal"]))
    elements.append(Spacer(1, 10))

    data = [[
        "Visit date", "Time", "Patient", "Patient No", "Clinic", "Complaint", "Status"
    ]]

    for v in visits:
        data.append([
            str(v.visit_date or ""),
            v.arrival_time.strftime("%H:%M") if v.arrival_time else "",
            str(v.patient or ""),
            str(getattr(v.patient, "patient_number", "") if v.patient else ""),
            str(getattr(v.clinic, "name", "") if v.clinic else ""),
            str(v.chief_complaint or ""),
            str(_visit_status_label(v)),
        ])

    table = Table(data, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.whitesmoke]),
    ]))

    elements.append(table)
    doc.build(elements)

    pdf = buf.getvalue()
    buf.close()

    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{_filename("opd_visits", "pdf")}"'
    return response



@login_required(login_url="web:login")
@permission_required("web.opd_visit_list", raise_exception=True)
def opd_visit_detail_print(request, pk):
    """
    Print-only view for OPD visit details.
    - Renders the same template but with is_print=True (auto print + hide buttons)
    """

    visit = get_object_or_404(
        OutpatientVisit.objects.select_related("patient", "clinic", "doctor", "triage_nurse"),
        pk=pk
    )

    clinic = visit.clinic

    # Safe defaults
    admission = None
    consult_invoice = None
    dynamic_values = []
    lab_orders = []
    imaging_orders = []
    surgery_orders = []
    prescriptions = []

    # ✅ Admission (if you have it)
    try:
        from .models import Admission
        admission = Admission.objects.filter(visit=visit).order_by("-id").first()
    except Exception:
        admission = None

    # ✅ Consultation invoice (if you have it)
    try:
        from .models import Invoice  # badilisha kama kwako ni BillingInvoice n.k.
        consult_invoice = Invoice.objects.filter(visit=visit).order_by("-id").first()
    except Exception:
        consult_invoice = None

    # ✅ Dynamic template values (if you have it)
    try:
        from .models import ClinicVisitFieldValue  # badilisha jina kama kwako ni tofauti
        dynamic_values = (
            ClinicVisitFieldValue.objects
            .select_related("field")
            .filter(visit=visit)
            .order_by("field__id")
        )
    except Exception:
        dynamic_values = []

    # ✅ Lab orders
    try:
        from .models import LabOrder
        lab_orders = (
            LabOrder.objects.filter(visit=visit)
            .prefetch_related("items", "items__test")
            .order_by("-created_at", "-id")
        )
    except Exception:
        lab_orders = []

    # ✅ Imaging orders
    try:
        from .models import ImagingOrder
        imaging_orders = (
            ImagingOrder.objects.filter(visit=visit)
            .prefetch_related("items", "items__test")
            .order_by("-created_at", "-id")
        )
    except Exception:
        imaging_orders = []

    # ✅ Surgery orders
    try:
        from .models import SurgeryOrder
        surgery_orders = (
            SurgeryOrder.objects.filter(visit=visit)
            .prefetch_related("items", "items__procedure")
            .order_by("-created_at", "-id")
        )
    except Exception:
        surgery_orders = []

    # ✅ Prescriptions
    try:
        from .models import Prescription
        prescriptions = (
            Prescription.objects.filter(visit=visit)
            .prefetch_related("items", "items__drug")
            .order_by("-created_at", "-id")
        )
    except Exception:
        prescriptions = []

    context = {
        "visit": visit,
        "clinic": clinic,
        "admission": admission,
        "consult_invoice": consult_invoice,
        "dynamic_values": dynamic_values,
        "lab_orders": lab_orders,
        "imaging_orders": imaging_orders,
        "surgery_orders": surgery_orders,
        "prescriptions": prescriptions,
        "is_print": True,  # ✅ important
    }

    # ✅ Use your same template
    return render(request, "web/opd_visit_detail.html", context)


@login_required(login_url="web:login")
@permission_required("web.ward_list", raise_exception=True)
def ward_list_print(request):
    """
    Print-only ward list (same filters as ward_list).
    Opens clean page and auto-prints.
    """

    q = (request.GET.get("q") or "").strip()
    status_filter = (request.GET.get("status") or "").strip()

    wards_qs = Ward.objects.all().order_by("name")

    if q:
        wards_qs = wards_qs.filter(
            Q(name__icontains=q) |
            Q(code__icontains=q) |
            Q(description__icontains=q)
        )

    if status_filter == "active":
        wards_qs = wards_qs.filter(is_active=True)
    elif status_filter == "inactive":
        wards_qs = wards_qs.filter(is_active=False)

    context = {
        "wards": wards_qs,
        "q": q,
        "status_filter": status_filter,
        "is_print": True,
    }

    # ✅ Tumia template ile ile
    return render(request, "web/ward_list.html", context)



@login_required(login_url="web:login")
@permission_required("web.ward_detail", raise_exception=True)
def ward_detail_print(request, pk):
    ward = get_object_or_404(Ward, pk=pk)

    beds = Bed.objects.filter(ward=ward).select_related("current_admission", "current_admission__patient").order_by("number")

    context = {
        "ward": ward,
        "beds": beds,
        "is_print": True,
    }
    return render(request, "web/ward_detail.html", context)



def _admission_filtered_qs(request):
    qs = InpatientAdmission.objects.select_related("patient", "ward", "bed", "attending_doctor").all()

    q = (request.GET.get("q") or "").strip()
    ward_id = (request.GET.get("ward") or "").strip()
    status = (request.GET.get("status") or "").strip()
    date_str = (request.GET.get("date") or "").strip()

    if q:
        qs = qs.filter(
            Q(patient__full_name__icontains=q) |
            Q(patient__first_name__icontains=q) |
            Q(patient__last_name__icontains=q) |
            Q(patient__pk__icontains=q)
        )

    # ✅ FIX: ignore ward=None/"None"
    if ward_id and ward_id.lower() != "none":
        if ward_id.isdigit():
            qs = qs.filter(ward_id=int(ward_id))

    if status:
        qs = qs.filter(status=status)

    if date_str:
        d = parse_date(date_str)
        if d:
            qs = qs.filter(admission_date=d)

    return qs.order_by("-admission_date", "-id")


@login_required(login_url="web:login")
@permission_required("web.admission_list", raise_exception=True)
def admission_list_print(request):
    admissions = _admission_filtered_qs(request)

    wards = Ward.objects.filter(is_active=True).order_by("name")

    q = (request.GET.get("q") or "").strip()
    ward_filter = (request.GET.get("ward") or "").strip()
    status_filter = (request.GET.get("status") or "").strip()
    date_filter = (request.GET.get("date") or "").strip()

    # For print summary
    selected_ward_name = None
    if ward_filter and ward_filter.lower() != "none" and ward_filter.isdigit():
        w = wards.filter(pk=int(ward_filter)).first()
        if w:
            selected_ward_name = w.name

    status_choices = getattr(InpatientAdmission, "STATUS_CHOICES", [])
    selected_status_label = dict(status_choices).get(status_filter) if status_filter else "All"

    context = {
        "admissions": admissions,
        "wards": wards,
        "status_choices": status_choices,

        "q": q,
        "ward_filter": ward_filter,
        "status_filter": status_filter,
        "date_filter": date_filter,

        "selected_ward_name": selected_ward_name,
        "selected_status_label": selected_status_label,

        "is_print": True,
    }
    return render(request, "web/admission_list.html", context)


@login_required(login_url="web:login")
def admission_print(request, pk):
    if not _can_view_admission(request.user):
        raise PermissionDenied

    admission = get_object_or_404(Admission, pk=pk)

    deposit_invoice = (
        Invoice.objects.filter(admission=admission, invoice_type="ADMISSION_DEPOSIT")
        .order_by("-id")
        .first()
    )

    context = {
        "admission": admission,
        "deposit_invoice": deposit_invoice,
    }
    return render(request, "web/admission_print.html", context)

def forgot_password_sms_request(request):
    if request.user.is_authenticated:
        return redirect("web:home")

    form = ForgotPasswordSMSRequestForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"].strip()

        User = get_user_model()
        user = User.objects.filter(email__iexact=email, is_active=True).first()

        # Generic success message by default
        generic_message = (
            "If that account exists and has a valid phone number, "
            "a verification code has been sent by SMS."
        )

        if not user:
            messages.success(request, generic_message)
            return redirect("web:forgot_password_sms_verify")

        staff = getattr(user, "staff_profile", None)

        if not staff or not getattr(staff, "phone_number", ""):
            messages.error(
                request,
                "This account does not have a phone number configured for SMS password reset.",
            )
            return redirect("web:forgot_password_sms")

        code_obj = PasswordResetSMSCode.issue_for_user(
            user=user,
            phone_number=staff.phone_number,
        )

        ok, log = send_sms_message(
            phone_number=staff.phone_number,
            message=build_password_reset_sms_message(code_obj.code),
            source=SmsMessageLog.SOURCE_MANUAL,
            recipient_type=SmsMessageLog.RECIPIENT_STAFF,
            staff=staff,
            sent_by=None,
        )

        if not ok:
            messages.error(
                request,
                f"Failed to send reset code by SMS: {log.error_message or 'Unknown error'}"
            )
            return redirect("web:forgot_password_sms")

        messages.success(request, generic_message)
        return redirect(f"{reverse('web:forgot_password_sms_verify')}?email={email}")

    return render(
        request,
        "web/forgot_password_sms_request.html",
        {"form": form},
    )


def forgot_password_sms_verify(request):
    if request.user.is_authenticated:
        return redirect("web:home")

    initial_email = request.GET.get("email", "").strip()
    form = ForgotPasswordSMSVerifyForm(
        request.POST or None,
        initial={"email": initial_email} if request.method == "GET" else None,
    )

    if request.method == "POST" and form.is_valid():
        email = form.cleaned_data["email"].strip()
        code = form.cleaned_data["code"].strip()
        new_password = form.cleaned_data["new_password1"]

        User = get_user_model()
        user = User.objects.filter(email__iexact=email, is_active=True).first()

        if not user:
            form.add_error("email", "Invalid account details.")
            return render(
                request,
                "web/forgot_password_sms_verify.html",
                {"form": form},
            )

        reset_obj = (
            PasswordResetSMSCode.objects
            .filter(
                user=user,
                code=code,
                used_at__isnull=True,
                expires_at__gte=timezone.now(),
            )
            .order_by("-created_at")
            .first()
        )

        if not reset_obj:
            form.add_error("code", "Invalid or expired verification code.")
            return render(
                request,
                "web/forgot_password_sms_verify.html",
                {"form": form},
            )

        user.set_password(new_password)
        user.save(update_fields=["password"])

        reset_obj.used_at = timezone.now()
        reset_obj.save(update_fields=["used_at"])

        # close any other still-active codes for this user
        PasswordResetSMSCode.objects.filter(
            user=user,
            used_at__isnull=True,
        ).exclude(pk=reset_obj.pk).update(used_at=timezone.now())

        messages.success(
            request,
            "Password updated successfully. You can now sign in with your new password.",
        )
        return redirect("web:login")

    return render(
        request,
        "web/forgot_password_sms_verify.html",
        {"form": form},
    )

@login_required(login_url="web:login")
def change_password(request):
    form = ChangePasswordForm(request.user, request.POST or None)

    if request.method == "POST" and form.is_valid():
        new_password = form.cleaned_data["new_password1"]

        request.user.set_password(new_password)
        request.user.save(update_fields=["password"])

        update_session_auth_hash(request, request.user)

        messages.success(request, "Password changed successfully.")
        return redirect("web:change_password")

    return render(
        request,
        "web/change_password.html",
        {"form": form},
    )