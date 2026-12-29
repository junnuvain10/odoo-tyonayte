from odoo import fields, models


# Uusi malli juomille. Odoo luo sille tietokantaan oman taulun.
class FavoriteDrink(models.Model):
    # Mallin tekninen nimi, jolla siihen viitataan muualla koodissa
    _name = "favorite.drink"
    # Mallin selkokielinen nimi, joka näkyy esimerkiksi virheilmoituksissa
    _description = "Favorite drink"

    # Juoman nimi. Odoo näyttää name-kentän, kun juoma valitaan listasta.
    name = fields.Char(string="Name", required=True)
