"""Lit le fichier ouvert d'Obligation Énergie et affiche les 10 départements qui comptent
le plus de parkings soumis à la loi APER. Bibliothèque standard de Python, rien à installer.

    python lire_departements.py
"""
import csv
import io
import urllib.request

URL = "https://obligation-energie.fr/donnees/obligations-energie-departements.csv"

with urllib.request.urlopen(URL, timeout=30) as reponse:
    lignes = list(csv.DictReader(io.StringIO(reponse.read().decode("utf-8"))))


def nombre(valeur: str) -> int:
    return int(valeur) if valeur else 0  # case vide = donnée absente, pas zéro : à ne pas sommer sans le dire


lignes.sort(key=lambda l: nombre(l["parkings_10000m2_et_plus"]) + nombre(l["parkings_1500_a_10000m2"]), reverse=True)
for l in lignes[:10]:
    total = nombre(l["parkings_10000m2_et_plus"]) + nombre(l["parkings_1500_a_10000m2"])
    print(f'{l["code_departement"]:>3}  {l["departement"]:<28} {total:>6} parkings  ({l["parkings_10000m2_et_plus"] or "0"} de 10 000 m² et plus)')
