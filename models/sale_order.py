# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    quoted_user_id = fields.Many2one(
        "res.users",
        string="Cotizado por",
        readonly=True,
        copy=True,
        index=True,
        tracking=True,
        help="Usuario que creó la cotización original; se conserva aunque se reasigne el vendedor o se duplique.",
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("quoted_user_id"):
                vals["quoted_user_id"] = vals.get("user_id") or self.env.user.id
        return super().create(vals_list)
