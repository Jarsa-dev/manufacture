# Copyright 2026 Jarsa
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.fields import Command
from odoo.tests import HttpCase, new_test_user, tagged


@tagged("-at_install", "post_install")
class TestMrpRequestTours(HttpCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.product, cls.component = cls.env["product.product"].create(
            [
                {"name": "Test Product", "is_storable": True},
                {"name": "Test Component", "is_storable": True},
            ]
        )
        cls.bom = cls.env["mrp.bom"].create(
            {
                "product_tmpl_id": cls.product.product_tmpl_id.id,
                "bom_line_ids": [Command.create({"product_id": cls.component.id})],
            }
        )

    def _create_request(self, **vals):
        return self.env["mrp.request"].create(
            {
                "product_id": self.product.id,
                "product_uom_id": self.product.uom_id.id,
                "bom_id": self.bom.id,
                "product_qty": 4.0,
                **vals,
            }
        )

    def test_forecasted_report(self):
        """The forecasted report renders the row of the requests."""
        self._create_request(state="to_approve")
        new_test_user(self.env, "forecast_user", "stock.group_stock_user")
        product_id = self.product.id
        self.start_tour(
            f"/odoo/{product_id}/action-stock.stock_forecasted_product_product_action",
            "mrp_request_forecasted_report",
            login="forecast_user",
        )

    def test_create_mo(self):
        """Create a manufacturing order from the request with the wizard."""
        user = new_test_user(
            self.env,
            "request_user",
            "mrp_request.group_mrp_request_user,mrp.group_mrp_user",
        )
        request = self._create_request(state="approved", requested_by=user.id)
        self.env["stock.quant"]._update_available_quantity(
            self.component, request.location_src_id, 3.0
        )
        self.start_tour(
            f"/odoo/action-mrp_request.mrp_request_action/{request.id}",
            "mrp_request_create_mo",
            login="request_user",
        )
        self.assertEqual(request.mrp_production_ids.product_qty, 2.0)
