frappe.ui.form.on('Customer', {
    custom_customer__type: function(frm) {
        frm.set_value('custom_industrys', []);
        frm.set_value('custom_application', []);
        set_industry_filter(frm);
        toggle_dealer_customer(frm);
    },

    custom_customer__type_remove: function(frm) {
        toggle_dealer_customer(frm);
    },

    custom_industrys: function(frm) {
        frm.set_value('custom_application', []);
        set_application_filter(frm);
    },

    onload: function(frm) {
        set_industry_filter(frm);
        set_application_filter(frm);
    },

    refresh: function(frm) {
        set_industry_filter(frm);
        set_application_filter(frm);
        toggle_dealer_customer(frm);
    },

    customer_group(frm) {
        toggle_dealer_customer(frm);
    },

    setup(frm) {
        frm.set_query("custom_address", "sales_team", function (doc, cdt, cdn) {
            return {
                query: "frappe.contacts.doctype.address.address.address_query",
                filters: {
                    link_doctype: "Customer",
                    link_name: doc.name,
                },
            };
        });

        frm.set_query("address", "custom_dealer_customer", function (doc, cdt, cdn) {
            const row = locals[cdt][cdn];

            if (!row.dealer_customer) {
                return { filters: { name: "__none__" } };
            }

            return {
                query: "frappe.contacts.doctype.address.address.address_query",
                filters: {
                    link_doctype: "Customer",
                    link_name: row.dealer_customer
                }
            };
        });
    },

    before_workflow_action: function (frm) {
        if (frm.selected_workflow_action !== 'Reject') {
            return;
        }

        frappe.dom.unfreeze();

        return new Promise((resolve, reject) => {
            let submitted = false;

            const d = new frappe.ui.Dialog({
                title: __('Reason for Rejection'),
                fields: [
                    {
                        fieldname: 'custom_rejection_remark',
                        fieldtype: 'Small Text',
                        label: __('Rejection Remark'),
                        reqd: 1
                    }
                ],
                primary_action_label: __('Submit Rejection'),
                primary_action: function (values) {
                    submitted = true;
                    d.disable_primary_action();

                    frappe.call({
                        method: 'nmtg.override.api.custom_set_rejection_remark',
                        args: {
                            doctype: frm.doctype,
                            name: frm.docname,
                            remark: values.custom_rejection_remark
                        },
                        callback: function () {
                            d.hide();
                            resolve();
                        },
                        error: function () {
                            d.hide();
                            reject();
                        }
                    });
                }
            });

            d.$wrapper.on('hidden.bs.modal', () => {
                if (!submitted) {
                    frappe.show_alert({
                        message: __('Rejection cancelled — remark is required'),
                        indicator: 'orange'
                    });
                    reject();
                }
            });

            d.show();
        });
    }
});

function set_industry_filter(frm) {
    const customer_types = (frm.doc.custom_customer__type || [])
        .map(row => row.customer_type)
        .filter(Boolean);

    if (!customer_types.length) {
        frm.set_query('custom_industrys', () => ({ filters: [] }));
        return;
    }

    Promise.all(
        customer_types.map(ct =>
            frappe.db.get_doc('Customer Type', ct).catch(() => null)
        )
    ).then(docs => {
        const industry_names = [
            ...new Set(
                docs
                    .filter(Boolean)
                    .flatMap(doc => (doc.industry || []).map(row => row.industry).filter(Boolean))
            )
        ];

        frm.set_query('custom_industrys', function() {
            if (!industry_names.length) {
                return { filters: [['name', '=', '__none__']] };
            }
            return { filters: [['name', 'in', industry_names]] };
        });
    });
}

function set_application_filter(frm) {
    const industries = (frm.doc.custom_industrys || [])
        .map(row => row.industry)
        .filter(Boolean);

    if (!industries.length) {
        frm.set_query('custom_application', () => ({ filters: [] }));
        return;
    }

    Promise.all(
        industries.map(ind =>
            frappe.db.get_doc('Industry', ind).catch(() => null)
        )
    ).then(docs => {
        const application_names = [
            ...new Set(
                docs
                    .filter(Boolean)
                    .flatMap(doc => (doc.application || []).map(row => row.application).filter(Boolean))
            )
        ];

        frm.set_query('custom_application', function() {
            if (!application_names.length) {
                return { filters: [['name', '=', '__none__']] };
            }
            return { filters: [['name', 'in', application_names]] };
        });
    });
}

frappe.ui.form.on("Customer Type CT", {
    customer_type(frm) {
        toggle_dealer_customer(frm);
    }
});

function toggle_dealer_customer(frm) {
    const is_dealer_group = frm.doc.customer_group === "Dealer";
    const is_dealer_type = (frm.doc.custom_customer__type || []).some(
        row => row.customer_type === "Dealer"
    );
    const show_dealer_table = is_dealer_group || is_dealer_type;
    frm.toggle_display("custom_dealer_customer", show_dealer_table);
}

frappe.ui.form.on("Dealer Customer CT", {
    dealer_customer(frm, cdt, cdn) {
        frappe.model.set_value(cdt, cdn, "address", null);
    }
});