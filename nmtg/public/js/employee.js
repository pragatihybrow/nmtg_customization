frappe.ui.form.on('Employee', {
    refresh(frm) {
        frm.trigger('set_actions_menu');

        if (frm.fields_dict.custom_digital_sign_preview) {
            const wrapper = frm.fields_dict.custom_digital_sign_preview.$wrapper;
            wrapper.empty();

            if (frm.doc.custom_digital_sign) {
                const img = $('<img>')
                    .attr('src', frm.doc.custom_digital_sign)
                    .css({
                        'max-width': '300px',
                        'max-height': '150px',
                        'object-fit': 'contain',
                        'border': '1px solid #ddd',
                        'padding': '5px'
                    });

                wrapper.append(img);
            }
        }
    },

    employment_type(frm) {
        frm.trigger('set_actions_menu');
    },

    // "Actions" dropdown. Frappe cannot show an empty dropdown group, so it is
    // only visible while it has an option (currently: employment type = Intern).
    set_actions_menu(frm) {
        const group = __('Actions');
        const label = __('Send Internship Policy');

        frm.remove_custom_button(label, group);

        if (frm.is_new() || frm.doc.employment_type !== 'Intern') return;

        frm.add_custom_button(label, () => {
            // Intentionally empty: the Internship Policy email template is not
            // available yet. Send logic is added here once it is.
        }, group);
    }
});