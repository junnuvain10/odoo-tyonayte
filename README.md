# Odoo-työnäyte

Odoo 18 -moduuli, joka lisää kontakteille lempijuoman. Juomia hallitaan omassa näkymässään (Contacts → Configuration → Favorite drinks) ja kontaktille valitaan juoma listasta.

## Mitä opin

<b>Moduulin tekeminen:</b> Opin laajentamaan Odoon valmista kontaktimallia muuttamatta Odoon omaa koodia. Tein ensin tekstikentän ja muutin sen sitten Many2one-kentäksi, joka viittaa omaan malliin. Uusi malli tarvitsi myös näkymän, valikon ja käyttöoikeudet.

<b>Virheenkäsittely:</b> Moduulin päivitys kaatui, koska XML-tiedoston alussa oli tyhjä rivi. Opin lukemaan virheilmoitusta lopusta alkaen, sillä viimeisillä riveillä näkyivät tiedosto, rivi ja syy.

<b>Git:</b> Tein jatkotehtävän omassa haarassaan, jotta main-haara pysyi toimivana.