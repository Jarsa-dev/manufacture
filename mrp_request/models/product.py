# Copyright 2017 ForgeFlow S.L.
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    mrp_request = fields.Boolean(
        string="Manufacturing Request",
        help="Check this box to generate a manufacturing request instead of "
        "a manufacturing or purchase order from procurement.",
    )
