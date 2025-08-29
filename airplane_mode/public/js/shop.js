frappe.ui.form.on('Shop', {
    refresh: function(frm) {
        frm.set_query("shop_type", function() {
            return {
                filters: {
                    "enabled": 1
                }
            };
        });
    }
});
