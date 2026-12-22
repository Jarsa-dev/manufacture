import {registry} from "@web/core/registry";

registry.category("web_tour.tours").add("mrp_request_create_mo", {
    steps: () => [
        {
            content: "Open the wizard",
            trigger: ".o_form_view button:contains(Create Manufacturing Order)",
            run: "click",
        },
        {
            content: "The deadline is a date range",
            trigger: ".modal [name=date_start] [data-field=date_finished]",
        },
        {
            content: "Compute the components",
            trigger: ".modal button[name=compute_product_line_ids]",
            run: "click",
        },
        {
            content: "The components are listed",
            trigger:
                ".modal [name=product_line_ids] .o_data_row:contains(Test Component)",
        },
        {
            content: "The quantity available to produce is proposed",
            trigger: ".modal [name=mo_qty] input:value(3.00)",
            run: "edit 2",
        },
        {
            content: "Create the order",
            trigger: ".modal button[name=create_mo]",
            run: "click",
        },
        {
            content: "The order is opened",
            trigger: ".o_form_view button[name=action_confirm]",
        },
    ],
});
