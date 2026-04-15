from django.urls import path
from . import views

app_name = "web"  # <-- THIS defines the 'web' namespace

urlpatterns = [
    path('signup', views.signup, name = "signup"),
    path('signin', views.signin, name = "signin"),
 
     # Authentication
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
 
    path("", views.home, name="home"),
    path("staff/", views.staff_list, name="staff_list"),
    path("staff/add/", views.staff_create, name="staff_create"),
    path("staff/<int:pk>/", views.staff_detail, name="staff_detail"),
    path("staff/<int:pk>/edit/", views.staff_update, name="staff_update"),
    
    path("patients/", views.patient_list, name="patient_list"),
    path("patients/add/", views.patient_create, name="patient_create"),
    path("patients/<int:pk>/", views.patient_detail, name="patient_detail"),
    path("patients/<int:pk>/edit/", views.patient_update, name="patient_update"),
    path("patients/<int:pk>/delete/", views.patient_delete, name="patient_delete"),
    
    # CLINICS
    path("clinics/", views.clinic_list, name="clinic_list"),
    path("clinics/new/", views.clinic_create, name="clinic_create"),
    path("clinics/<int:pk>/", views.clinic_detail, name="clinic_detail"),
    path("clinics/<int:pk>/edit/", views.clinic_update, name="clinic_update"),
    path("clinics/<int:pk>/delete/", views.clinic_delete, name="clinic_delete"),

    # CLINIC FIELDS
    path(
        "clinics/<int:clinic_pk>/fields/new/",
        views.clinic_field_create,
        name="clinic_field_create",
    ),
    path(
        "clinics/<int:clinic_pk>/fields/<int:field_pk>/edit/",
        views.clinic_field_update,
        name="clinic_field_update",
    ),
    path(
        "clinics/<int:clinic_pk>/fields/<int:field_pk>/delete/",
        views.clinic_field_delete,
        name="clinic_field_delete",
    ),

    
    # OPD VISITS
    path("opd/visits/", views.opd_visit_list, name="opd_visit_list"),
    path(
        "opd/visit/register/",
        views.visit_register,
        name="visit_register",
    ),
    path(
        "opd/<int:clinic_pk>/queue/",
        views.opd_today_queue,
        name="opd_today_queue",
    ),
    path(
        "opd/<int:clinic_pk>/visits/new/",
        views.opd_visit_create,
        name="opd_visit_create",
    ),
    path(
        "opd/visits/<int:pk>/",
        views.opd_visit_detail,
        name="opd_visit_detail",
    ),
    path(
        "opd/visits/<int:pk>/edit/",
        views.opd_visit_update,
        name="opd_visit_update",
    ),
    path(
        "opd/visits/<int:pk>/delete/",
        views.opd_visit_delete,
        name="opd_visit_delete",
    ),
    
    
    path(
        "opd/visits/<int:pk>/triage/",
        views.opd_visit_triage_edit,
        name="opd_visit_triage_edit",
    ),
    path(
        "opd/visits/<int:pk>/triage/clear/",
        views.opd_visit_triage_clear,
        name="opd_visit_triage_clear",
    ),
    
        # OPD Visit – clinical notes
    path(
        "opd/visits/<int:pk>/clinical/",
        views.opd_visit_clinical_edit,
        name="opd_visit_clinical_edit",
    ),


    # IPD / WARDS
    path("ipd/wards/", views.ward_list, name="ward_list"),
    path("ipd/wards/new/", views.ward_create, name="ward_create"),
    path("ipd/wards/<int:pk>/", views.ward_detail, name="ward_detail"),
    path("ipd/wards/<int:pk>/edit/", views.ward_update, name="ward_update"),
    path("ipd/wards/<int:pk>/delete/", views.ward_delete, name="ward_delete"),

    path(
        "ipd/wards/<int:ward_pk>/beds/new/",
        views.bed_create,
        name="bed_create",
    ),
    path(
        "ipd/beds/<int:pk>/edit/",
        views.bed_update,
        name="bed_update",
    ),
    path(
        "ipd/beds/<int:pk>/delete/",
        views.bed_delete,
        name="bed_delete",
    ),
    
    # IPD / ADMISSIONS
    path("ipd/admissions/", views.admission_list, name="admission_list"),
    path("ipd/admissions/new/", views.admission_create, name="admission_create"),
    path("ipd/admissions/<int:pk>/", views.admission_detail, name="admission_detail"),
    path("ipd/admissions/<int:pk>/edit/", views.admission_update, name="admission_update"),
    path("ipd/admissions/<int:pk>/discharge/", views.admission_discharge, name="admission_discharge"),
    path(
        "ipd/admissions/discharged/",
        views.admission_discharged_list,
        name="admission_discharged_list",
    ),
    
    path("opd/visits/<int:pk>/request-admission/", views.request_admission_from_visit, name="request_admission_from_visit"),
    
    # LABORATORY
    path("lab/tests/", views.lab_test_list, name="lab_test_list"),
    path("lab/tests/new/", views.lab_test_create, name="lab_test_create"),
    path("lab/tests/<int:pk>/edit/", views.lab_test_update, name="lab_test_update"),

    path("lab/orders/", views.lab_order_list, name="lab_order_list"),
    path("lab/orders/new/", views.lab_order_create, name="lab_order_create"),
    path("lab/orders/<int:pk>/", views.lab_order_detail, name="lab_order_detail"),
    path("lab/orders/<int:pk>/results/", views.lab_order_results, name="lab_order_results"),
    
    
    # PHARMACY & STORE
    path("pharmacy/", views.pharmacy_dashboard, name="pharmacy_dashboard"),

    # Drug catalogue
    path("pharmacy/drugs/", views.drug_list, name="drug_list"),
    path("pharmacy/drugs/new/", views.drug_create, name="drug_create"),
    path("pharmacy/drugs/<int:pk>/edit/", views.drug_update, name="drug_update"),

    # Stores & stock
    path("stores/", views.store_list, name="store_list"),
    path("stores/new/", views.store_create, name="store_create"),
    path("stores/<int:pk>/edit/", views.store_update, name="store_update"),

    path("stores/batches/new/", views.stock_batch_create, name="stock_batch_create"),
    path(
        "stores/batches/<int:pk>/edit/",
        views.stock_batch_update,
        name="stock_batch_update",
    ),

    # Prescriptions (from OPD)
    path(
        "opd/visits/<int:visit_pk>/prescriptions/new/",
        views.prescription_create_from_visit,
        name="prescription_create_from_visit",
    ),

    # Pharmacy dispensing queue
    path(
        "pharmacy/prescriptions/",
        views.prescription_queue,
        name="prescription_queue",
    ),
    path(
        "pharmacy/prescriptions/<int:pk>/",
        views.prescription_detail,
        name="prescription_detail",
    ),
    path(
        "pharmacy/prescriptions/<int:pk>/dispense/",
        views.prescription_dispense,
        name="prescription_dispense",
    ),
    
    
    
        # IMAGING / RADIOLOGY
    path(
        "imaging/worklist/",
        views.imaging_worklist,
        name="imaging_worklist",
    ),
    path(
        "imaging/orders/<int:pk>/",
        views.imaging_order_detail,
        name="imaging_order_detail",
    ),
    path(
        "imaging/orders/<int:pk>/report/",
        views.imaging_order_report,
        name="imaging_order_report",
    ),
    path(
        "opd/visits/<int:visit_pk>/imaging-orders/new/",
        views.imaging_order_create_from_visit,
        name="imaging_order_create_from_visit",
    ),
    
    
    
    # IMAGING TEST MASTER DATA
    path("imaging/tests/", views.imaging_test_list, name="imaging_test_list"),
    path("imaging/tests/new/", views.imaging_test_create, name="imaging_test_create"),
    path("imaging/tests/<int:pk>/edit/", views.imaging_test_update, name="imaging_test_update"),
    path("imaging/tests/<int:pk>/delete/", views.imaging_test_delete, name="imaging_test_delete"),
    
        # BILLING & PAYMENTS
    path(
        "billing/",
        views.billing_dashboard,
        name="billing_dashboard",
    ),
    path(
        "billing/invoices/",
        views.invoice_list,
        name="invoice_list",
    ),
    path(
        "billing/invoices/<int:pk>/",
        views.invoice_detail,
        name="invoice_detail",
    ),
    path(
        "billing/reports/",
        views.billing_report,
        name="billing_report",
    ),
    
    # BILLING & PAYMENTS – extra filtered views
    path(
        "billing/invoices/today/",
        views.billing_today_invoices,
        name="billing_today_invoices",
    ),
    path(
        "billing/payments/cash/",
        views.billing_cash_payments,
        name="billing_cash_payments",
    ),
    path(
        "billing/payments/insurance/",
        views.billing_insurance_payments,
        name="billing_insurance_payments",
    ),
    
    # HII MPYA HAPA 👇
    path(
        "billing/invoices/<int:pk>/payments/add/",
        views.invoice_add_payment,
        name="invoice_add_payment",
    ),

    path(
        "surgery/order/from-visit/<int:visit_pk>/",
        views.surgery_order_create_from_visit,
        name="surgery_order_create_from_visit",
    ),
    path(
        "surgery/order/from-admission/<int:admission_pk>/",
        views.surgery_order_create_from_admission,
        name="surgery_order_create_from_admission",
    ),
    path(
        "surgery/order/<int:pk>/",
        views.surgery_order_detail,
        name="surgery_order_detail",
    ),
    
    path(
        "surgery/orders/",
        views.surgery_order_list,
        name="surgery_order_list",
    ),
    

    # SURGERY PROCEDURES (CATALOGUE)
    path(
        "surgery/procedures/",
        views.surgery_procedure_list,
        name="surgery_procedure_list",
    ),
    path(
        "surgery/procedures/new/",
        views.surgery_procedure_create,
        name="surgery_procedure_create",
    ),
    path(
        "surgery/procedures/<int:pk>/edit/",
        views.surgery_procedure_update,
        name="surgery_procedure_update",
    ),
    
    # Insurance Providers
    path("insurance/providers/", views.insurance_provider_list, name="insurance_provider_list"),
    path("insurance/providers/new/", views.insurance_provider_create, name="insurance_provider_create"),
    path("insurance/providers/<int:pk>/edit/", views.insurance_provider_update, name="insurance_provider_update"),

    # Claims
    path("insurance/claims/pending/", views.claim_pending_list, name="claim_pending_list"),
    path("insurance/claims/history/", views.claim_history_list, name="claim_history_list"),
    path("insurance/claims/<int:pk>/", views.claim_detail, name="claim_detail"),
    path("insurance/claims/from-invoice/<int:invoice_pk>/", views.claim_create_from_invoice, name="claim_create_from_invoice"),
    
    
    # ===== REPORTS & ANALYTICS =====
    path("reports/patients/", views.patient_report, name="patient_report"),
    path("reports/opd/", views.opd_report, name="opd_report"),
    path("reports/ipd/", views.ipd_report, name="ipd_report"),
    path("reports/lab/", views.lab_report, name="lab_report"),
    path("reports/imaging/", views.imaging_report, name="imaging_report"),
    path("reports/pharmacy/", views.pharmacy_report, name="pharmacy_report"),
    path("reports/inventory/", views.inventory_report, name="inventory_report"),
    path("reports/surgery/", views.surgery_report, name="surgery_report"),
    path("reports/insurance/", views.insurance_report, name="insurance_report"),
    
    # System Settings
    path("settings/hospital/", views.hospital_profile, name="hospital_profile"),
    path("settings/preferences/", views.system_preferences, name="system_preferences"),
    
    path("settings/backups/create/", views.settings_backup_create, name="settings_backup_create"),
    path("settings/backups/<int:pk>/download/", views.settings_backup_download, name="settings_backup_download"),
    path("settings/backups/<int:pk>/restore/", views.settings_backup_restore, name="settings_backup_restore"),
    path("settings/backups/<int:pk>/delete/", views.settings_backup_delete, name="settings_backup_delete"),

    path("settings/departments/", views.department_list, name="department_list"),
    path("settings/departments/new/", views.department_create, name="department_create"),
    path("settings/departments/<int:pk>/edit/", views.department_update, name="department_update"),
    path("settings/departments/<int:pk>/delete/", views.department_delete, name="department_delete"),
    
    path("settings/sms/", views.sms_center, name="sms_center"),
    
    # Roles & Permissions (System Settings)
    path("settings/roles/", views.role_list, name="role_list"),
    path("settings/roles/new/", views.role_create, name="role_create"),
    path("settings/roles/<int:pk>/edit/", views.role_update, name="role_update"),
    path("settings/roles/<int:pk>/delete/", views.role_delete, name="role_delete"),
    
    path("about/developer/", views.about_developer, name="about_developer"),
    
    
    path("patients/export/pdf/", views.patient_export_pdf, name="patient_export_pdf"),
    path("patients/export/excel/", views.patient_export_excel, name="patient_export_excel"),
    path("patients/export/word/", views.patient_export_word, name="patient_export_word"),
    path("patients/export/csv/", views.patient_export_csv, name="patient_export_csv"),
    
    # PATIENT DETAIL EXPORTS
    # -----------------------------
    path("patients/<int:pk>/export/pdf/", views.patient_detail_export_pdf, name="patient_detail_export_pdf"),
    path("patients/<int:pk>/export/excel/", views.patient_detail_export_excel, name="patient_detail_export_excel"),
    path("patients/<int:pk>/export/word/", views.patient_detail_export_word, name="patient_detail_export_word"),
    path("patients/<int:pk>/export/csv/", views.patient_detail_export_csv, name="patient_detail_export_csv"),
    
    # -----------------------------
    # OPD VISITS: EXPORTS + PRINT
    # -----------------------------
    path("opd/visits/print/", views.opd_visit_list_print, name="opd_visit_list_print"),

    path("opd/visits/export/pdf/", views.opd_visit_export_pdf, name="opd_visit_export_pdf"),
    path("opd/visits/export/excel/", views.opd_visit_export_excel, name="opd_visit_export_excel"),
    path("opd/visits/export/word/", views.opd_visit_export_word, name="opd_visit_export_word"),
    path("opd/visits/export/csv/", views.opd_visit_export_csv, name="opd_visit_export_csv"),
    
    # ✅ PRINT Visit Details ONLY
    path("opd/visit/<int:pk>/print/", views.opd_visit_detail_print, name="opd_visit_detail_print"),
    
    # ✅ PRINT Wards list
    path("wards/print/", views.ward_list_print, name="ward_list_print"),
    # ✅ PRINT Ward detail
    path("wards/<int:pk>/print/", views.ward_detail_print, name="ward_detail_print"),
    path("admissions/print/", views.admission_list_print, name="admission_list_print"),
    
    path("admissions/<int:pk>/print/", views.admission_print, name="admission_print"),
    
    path("forgot-password/sms/", views.forgot_password_sms_request, name="forgot_password_sms"),
    path("forgot-password/sms/verify/", views.forgot_password_sms_verify, name="forgot_password_sms_verify"),
    path("change-password/", views.change_password, name="change_password"),
    
]