# Odoo-työnäyte

Odoo 18 -moduuli, joka lisää kontakteille lempijuoman. Juomia hallitaan omassa näkymässään (Contacts → Configuration → Favorite drinks) ja kontaktille valitaan juoma listasta.

## Moduulin osat

| Osa | Tehtävä |
|---|---|
| `__manifest__.py` | Nimi, versio, riippuvuudet (`depends`) ja ladattavat tiedostot (`data`) |
| `__init__.py` | Kertoo Pythonille, mitä ladataan |
| `models/` | Tietomallit ja kentät |
| `views/` | Näkymät, toiminnot ja valikot |
| `security/` | Käyttöoikeudet |

## Mitä opin

**Moduulin tekeminen:** Opin laajentamaan Odoon valmista kontaktimallia muuttamatta Odoon omaa koodia. Tein ensin tekstikentän ja muutin sen sitten Many2one-kentäksi, joka viittaa omaan malliin. Uusi malli tarvitsi myös näkymän, valikon ja käyttöoikeudet.

**Käyttöoikeudet:** Odoossa uusi malli on oletuksena suljettu kaikilta käyttäjiltä. Siksi moduulissa on tiedosto `security/ir.model.access.csv`, joka antaa sisäisille käyttäjille oikeuden lukea, muokata, luoda ja poistaa juomia. Ilman sitä Favorite drinks -valikko ei näy eikä juomia voi käyttää.

**Virheenkäsittely:** Moduulin päivitys kaatui, koska XML-tiedoston alussa oli tyhjä rivi. Opin lukemaan virheilmoitusta lopusta alkaen, sillä viimeisillä riveillä näkyivät tiedosto, rivi ja syy.

**Git:** Tein jatkotehtävän omassa haarassaan, jotta main-haara pysyi toimivana.

## Kuvat

HUOM! Kuvissa näkyvät tiedot ovat testidataa, eivät oikeita tietoja.

**Juomia hallitaan omassa listassaan:**

Favorite drinks -lista

![alt text](images/favorite-drinks-list.png)

**Kontaktille valitaan juoma listasta:**

Kontaktin lempijuoma

![alt text](images/contact-favorite-drink.png)

**Kentän tyyppi on many2one:**

Kentän tiedot debug-tilassa

![alt text](images/many2one-debug.png)