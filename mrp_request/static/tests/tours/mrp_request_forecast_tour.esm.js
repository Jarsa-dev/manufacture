import {registry} from "@web/core/registry";

registry.category("web_tour.tours").add("mrp_request_forecasted_report", {
    steps: () => [
        {
            content: "The pending quantity of the request is shown in the report",
            trigger:
                ".o_forecasted_details_table tr[name=mrp_request_in]:contains(Confirmed Manufacturing Requests):contains(4.00)",
        },
        {
            content: "The request is considered in the forecast with pending",
            trigger:
                ".o_forecasted_details_table tr:contains(Forecasted with Pending):contains(4.00)",
        },
    ],
});
