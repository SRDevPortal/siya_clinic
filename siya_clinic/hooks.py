app_name = "siya_clinic"
app_title = "Siya Clinic"
app_publisher = "SIYA"
app_description = "Clinic customizations packaged as clean installable/uninstallable app."
app_email = "webdevelopersriaas@gmail.com"
app_license = "mit"
required_apps = ["SRDevPortal/sriaas_role_permissions", "SRDevPortal/privacy_shield"]

# Installation
before_install = "siya_clinic.install.before_install"
after_install = "siya_clinic.install.after_install"
after_migrate = "siya_clinic.install.after_migrate"

# Uninstallation
# before_uninstall = "siya_clinic.uninstall.before_uninstall"
# after_uninstall = "siya_clinic.uninstall.after_uninstall"

app_include_css = [
    "/assets/siya_clinic/css/theme_overrides.css",
    "/assets/siya_clinic/css/app_custom.css",
]
app_include_js = [
    "/assets/siya_clinic/js/patient/quick_entry_state_patch.js",
    "/assets/siya_clinic/js/item_group_template/item_defaults.js",
]

web_include_css = "/assets/siya_clinic/css/theme_overrides.css"

# list_js = {
#     "Sales Invoice": "public/js/sales_invoice_list.js",
# }

permission_query_conditions = {
    "CRM Lead": "siya_clinic.api.crm_lead.access.crm_lead_pqc",
}

has_permission = {
    "CRM Lead": "siya_clinic.api.crm_lead.access.crm_lead_has_permission",
}

override_doctype_class = {
    "Patient Encounter": "siya_clinic.api.encounter.patient_encounter.PatientEncounter",
}

doc_events = {
    "Patient": {
        "autoname": [
            "siya_clinic.api.patient.naming.set_patient_series",
        ],
        "before_insert": [
            "siya_clinic.api.patient.creator.set_patient_creator",
            "siya_clinic.api.patient.user_control.disable_invite_user",
            # Normalize early
            "siya_clinic.api.patient.integrity.normalize_patient_contact_numbers",
            "siya_clinic.api.patient.integrity.normalize_patient_email",
        ],
        "before_save": [
            "siya_clinic.api.patient.patient_id.set_patient_id",
            "siya_clinic.api.patient.followup_marker.set_followup_id",
            "siya_clinic.api.patient.followup_marker.set_followup_day",
            "siya_clinic.api.patient.followup_marker.set_default_followup_status",
        ],
        "validate": [
            # Normalize again (safe)
            "siya_clinic.api.patient.integrity.normalize_patient_contact_numbers",
            "siya_clinic.api.patient.integrity.normalize_patient_email",
            # Global duplicate engine
            "siya_clinic.api.patient.integrity.validate_patient_global_duplicates",
        ],
        "after_save": [
            # Link Patient → Customer
            "siya_clinic.api.address.link_to_patient.link_to_customer",
        ],
        "on_update": [
            # Mark customer as patient created
            "siya_clinic.api.patient.customer_sync.mark_customer_patient_created",
        ],
    },
    "Customer": {
        # "autoname": [
        #     "siya_clinic.api.customer.naming.set_customer_series",
        # ],
        "before_insert": [
            "siya_clinic.api.customer.customer_id.set_customer_id",
            "siya_clinic.api.customer.creator.set_customer_creator",
            # Normalize early
            "siya_clinic.api.customer.integrity.normalize_customer_contact_numbers",
            "siya_clinic.api.customer.integrity.normalize_customer_email",
        ],
        "validate": [
            # Normalize again (safe)
            "siya_clinic.api.customer.integrity.normalize_customer_contact_numbers",
            "siya_clinic.api.customer.integrity.normalize_customer_email",
            # Global duplicate engine
            "siya_clinic.api.customer.integrity.validate_customer_global_duplicates",
        ],
    },
    "Contact": {
        "before_save": [
            # Normalize phone fields
            "siya_clinic.api.contact.integrity.normalize_contact_phone_fields",
            # Global duplicate engine
            "siya_clinic.api.contact.integrity.validate_contact_global_duplicates",
        ],
    },
    "Address": {
        "validate": [
            "siya_clinic.api.address.customer_links.validate_state",
            "siya_clinic.api.address.customer_links.ensure_address_has_customer_link",
        ],
    },
    "CRM Lead": {
        "validate": [
            "siya_clinic.api.crm_lead.guards.guard_restricted_fields",
        ],
        "before_save": [
            "siya_clinic.api.crm_lead.controller.normalize_phoneish_fields",
        ],
        "after_save": [
            "siya_clinic.api.crm_lead.access.restore_lead_owner_after_unassign",
        ],
        "after_insert": [
            "siya_clinic.api.crm_lead.lifecycle.after_insert",
        ],
        "on_update": [
            "siya_clinic.api.crm_lead.lifecycle.on_update",
        ],
    },
    "Healthcare Practitioner": {
        "before_validate": [
            "siya_clinic.api.practitioner.name.compose_full_name",
        ],
    },
    "Patient Appointment": {
        "before_insert": [
            "siya_clinic.api.patient_appointment.creator.set_appointment_creator",
        ],
        # "on_update": [
        #     "siya_clinic.api.patient_appointment.create_payment_entries_from_child_table",
        #     "siya_clinic.api.patient_appointment.on_update_create_payments",
        # ],
    },
    "Patient Encounter": {
        "validate": [
            "siya_clinic.api.encounter.handlers.validate_agent_status_change",
            "siya_clinic.api.encounter.handlers.validate_online_encounter_source",
            "siya_clinic.api.encounter.handlers.validate_order_items_required",
            # "siya_clinic.api.encounter.handlers.validate_encounter_workflow",
        ],
        "before_insert": [
            "siya_clinic.api.encounter.handlers.set_created_by_agent",
            "siya_clinic.api.encounter.handlers.set_default_encounter_status",
        ],
        "after_insert": [
            "siya_clinic.api.crm_lead.attachments.copy_crm_lead_attachments_to_encounter",
        ],
        "before_save": [
            "siya_clinic.api.encounter.handlers.enforce_agent_encounter_place",
            "siya_clinic.api.encounter.handlers.before_save_patient_encounter",
            "siya_clinic.api.encounter.handlers.clear_advance_dependent_fields",
            "siya_clinic.api.s3_bucket.file_hooks.cleanup_payment_proof_removals",
        ],
        "before_submit": [
            "siya_clinic.api.encounter.handlers.validate_required_before_submit",
        ],
        "on_submit": [
            "siya_clinic.api.encounter.handlers.create_billing_on_submit",
        ],
    },
    "Item": {
        "validate": "siya_clinic.api.item.package_details.calculate_pkg_weights",
    },
    "Sales Invoice": {
        "before_insert": [
            "siya_clinic.api.sales_invoice.handlers.set_created_by_agent",
            "siya_clinic.api.sales_invoice.order_channel.auto_set_order_channel",
        ],
        "validate": [
            "siya_clinic.api.sales_invoice.guard.validate_sales_invoice_warehouse",
        ],
        "before_submit": [
            "siya_clinic.api.sales_invoice.guard.validate_sales_invoice_warehouse",
        ],
        "on_submit": [
            "siya_clinic.api.encounter.handlers.link_pending_payment_entries",
        ],
        "before_cancel": [
            "siya_clinic.api.sales_invoice.guard.validate_sales_invoice_warehouse",
        ],
        "before_amend": [
            "siya_clinic.api.sales_invoice.guard.validate_sales_invoice_warehouse",
        ],
    },
    "Payment Entry": {
        "before_insert": [
            "siya_clinic.api.payment_entry.creator.set_created_by_agent",
        ],
    },
    "ToDo": {
        "on_trash": [
            "siya_clinic.api.crm_lead.assign_guard.todo_on_trash",
        ],
    },
    "File": {
        "after_insert": [
            "siya_clinic.api.s3_bucket.file_hooks.handle_file_after_insert",
        ],
        "on_trash": [
            "siya_clinic.api.s3_bucket.file_hooks.handle_file_on_trash",
        ],
    },
}

doctype_js = {
    "Patient": [
        "public/js/patient/followup_marker.js",
        "public/js/patient/patient_invoices.js",
        "public/js/patient/patient_payments.js",
        "public/js/patient/patient_regional.js",
        "public/js/patient/pex_launcher.js",
        "public/js/common/clinical_history.js",
    ],
    "CRM Lead": [
        "public/js/common/s3_attachment_links.js",
        "public/js/crm_lead/form/master_filters.js",
        "public/js/crm_lead/form/disposition_filter.js",
        "public/js/crm_lead/form/lock_fields.js",
        "public/js/crm_lead/form/pex_launcher.js",
    ],
    "Healthcare Practitioner": [
        "public/js/practitioner/form.js",
    ],
    "Patient Encounter": [
        "public/js/encounter/patient_encounter.js",  # Linked to Patient Encounter JS
        "public/js/encounter/practitioner_filters.js",  # Linked to Practitioner Filters JS
        "public/js/encounter/medication_filters.js",  # Linked to Medication Filters JS
        "public/js/encounter/medication_template.js", # Load Medication From Template JS
        "public/js/encounter/medication_manual.js", # # Load Medication From Manual JS
        "public/js/encounter/draft_invoice.js", # Linked to Draft Invoice JS
        "public/js/encounter/order_item.js", # Linked to SR Order Item JS
        # "public/js/encounter_block_autosave_for_proof.js",
        # "public/js/encounter_attachments.js",
        "public/js/common/clinical_history.js",
    ],
    "Item": [
        "public/js/item/package_weight.js",
    ],
    "Sales Invoice": [
        "public/js/sales_invoice/form/master_filters.js",
        "public/js/sales_invoice/template_loader.js",
        "public/js/sales_invoice/actions.js",
        "public/js/sales_invoice/barcode.js",
        # "public/js/sales_invoice/shipkia.js",
    ],
    "Payment Entry": [
        "public/js/payment_entry/outstanding_dialog.js",
        "public/js/payment_entry/actions.js",
        # "public/js/_payment_entry_extend.js",
    ],
    "Stock Entry": [
        "public/js/stock_entry/barcode.js",
    ],
}

override_whitelisted_methods = {
    # Allow Shopify Full Invoice API to create Sales Invoices in our system
    "siya_clinic.api.shopify.create_shopify_order": "siya_clinic.api.shopify.create_shopify_order",
}

fixtures = [
    {"dt": "Custom Field", "filters": [["module", "=", "Siya Clinic"]]},
    {
        "dt": "Property Setter",
        "filters": [["module", "=", "Siya Clinic"], ["name", "not in", ["Patient Encounter-default_print_format", "Patient Encounter-main-default_print_format"]]],
    },
    {"dt": "Client Script", "filters": [["module", "=", "Siya Clinic"]]},
    {"dt": "Server Script", "filters": [["module", "=", "Siya Clinic"]]},
    {"dt": "Workspace", "filters": [["module", "=", "Siya Clinic"]]},
    {
        "dt": "Print Format",
        "filters": [["module", "=", "Siya Clinic"], ["name", "not in", [
            "Patient Encounter New", "Patient Encounter Domestic",
            "Patient Encounter International", "Purchase Order New",
        ]]],
    },
    {"dt": "Report", "filters": [["module", "=", "Siya Clinic"]]},
    {"dt": "Dashboard Chart", "filters": [["module", "=", "Siya Clinic"]]},
    {"dt": "Notification", "filters": [["module", "=", "Siya Clinic"]]},
    {"dt": "Web Template", "filters": [["module", "=", "Siya Clinic"]]},
    {"dt": "Form Tour", "filters": [["module", "=", "Siya Clinic"]]},
    {"dt": "Form Tour Step", "filters": [["module", "=", "Siya Clinic"]]},
    {"dt": "Custom DocPerm", "filters": [["module", "=", "Siya Clinic"]]},
]

# Exactly one clinic adapter is registered on each site.
privacy_shield_clinic_adapter = "siya_clinic.privacy_adapter"

# Privacy adapters project responses; original business hooks and field names stay intact.
app_include_js += [
    "/assets/privacy_shield/js/desk_privacy.js?v=clinic-adapter-20261104",
    "/assets/siya_clinic/js/common/contact_numbers.js?v=20261104",
    "/assets/siya_clinic/js/patient/privacy_intake.js?v=20261104",
]
doctype_js["CRM Lead"].append("public/js/crm_lead/form/number_privacy.js")
doc_events["Patient"]["before_insert"].insert(0, "privacy_shield.patient_intake.capture_contact_additions")
doc_events["Patient"]["on_update"].append("privacy_shield.patient_intake.apply_contact_additions")
override_doctype_class["CRM Notification"] = "siya_clinic.api.crm_lead.privacy_notifications.PrivacyCRMNotification"

override_whitelisted_methods.update({
    "frappe.core.doctype.data_export.exporter.export_data": "siya_clinic.api.crm_lead.privacy_outputs.export_data",
    "frappe.desk.reportview.export_query": "siya_clinic.api.crm_lead.privacy_outputs.export_query",
    "frappe.utils.print_format.download_pdf": "siya_clinic.api.crm_lead.privacy_outputs.download_pdf",
    "frappe.www.printview.get_html_and_style": "siya_clinic.api.crm_lead.privacy_outputs.get_html_and_style",
    "frappe.client.insert": "siya_clinic.api.crm_lead.privacy.lifecycle_insert",
    "frappe.client.insert_many": "siya_clinic.api.crm_lead.privacy.lifecycle_insert_many",
    "frappe.client.submit": "siya_clinic.api.crm_lead.privacy.lifecycle_submit",
    "frappe.client.cancel": "siya_clinic.api.crm_lead.privacy.lifecycle_cancel",
    "frappe.client.bulk_update": "siya_clinic.api.crm_lead.privacy.lifecycle_bulk_update",
    "frappe.desk.form.save.cancel": "siya_clinic.api.crm_lead.privacy.lifecycle_desk_cancel",

    "crm.api.doc.get_data": "siya_clinic.api.crm_lead.privacy_views.get_data",
    "frappe.desk.reportview.get": "siya_clinic.api.crm_lead.privacy.reportview_get",
    "frappe.desk.reportview.get_list": "siya_clinic.api.crm_lead.privacy.reportview_get_list",
    "frappe.desk.search.search_link": "siya_clinic.api.crm_lead.privacy.search_link",
    "frappe.desk.search.search_widget": "siya_clinic.api.crm_lead.privacy.search_widget",
    "frappe.client.get_list": "siya_clinic.api.crm_lead.privacy.client_get_list",
    "frappe.client.get_value": "siya_clinic.api.crm_lead.privacy.client_get_value",
    "frappe.desk.form.load.getdoc": "siya_clinic.api.crm_lead.privacy.desk_getdoc",
    "frappe.desk.form.save.savedocs": "siya_clinic.api.crm_lead.privacy.desk_savedocs",
    "frappe.client.get": "siya_clinic.api.crm_lead.privacy.client_get",
    "frappe.client.save": "siya_clinic.api.crm_lead.privacy.client_save",
    "frappe.client.set_value": "siya_clinic.api.crm_lead.privacy.client_set_value",
})


# Project Lead detail metadata to the same masked keys as its document response.
override_whitelisted_methods.update({
    "crm.fcrm.doctype.crm_fields_layout.crm_fields_layout.get_sidepanel_sections":
        "siya_clinic.api.crm_lead.privacy_views.get_sidepanel_sections",
})
override_whitelisted_methods["crm_lead_dedupe.api.crm_lead_duplicates.get_duplicates_for_crm_lead"] = "siya_clinic.api.crm_lead.privacy_duplicates.get_duplicates_for_crm_lead"

# Load S3 File support before native upload duplicate detection.
before_request = ["siya_clinic.api.s3_bucket.file_hooks.initialize_file_support"]
