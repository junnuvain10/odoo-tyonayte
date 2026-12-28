from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    favorite_drink = fields.Char(string="Favorite drink")
