from odoo import fields, models


# Laajentaa Odoon valmista kontaktimallia
class ResPartner(models.Model):
    # Lisää kentät olemassa olevaan malliin
    _inherit = "res.partner"

    # Many2one: kontaktilla on yksi lempijuoma, mutta sama juoma voi olla usealla kontaktilla
    favorite_drink = fields.Many2one("favorite.drink", string="Favorite drink")
