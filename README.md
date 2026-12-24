# Obligation Énergie : méthode et données ouvertes sur les obligations énergie des bâtiments professionnels

Ce dépôt documente comment [Obligation Énergie](https://obligation-energie.fr/) compte, département par
département, ce qui mesure l'enjeu des obligations énergie : parkings à équiper d'ombrières (loi APER),
bâtiments du décret tertiaire, déclarations OPERAT, DPE tertiaires, bornes de recharge, copropriétés.
Il ne contient que des données publiques et des fichiers dérivés publiés sous Licence Ouverte 2.0.
Le code du site n'est pas ici.

- Pages par département : https://obligation-energie.fr/departements/
- Observatoire par région et par thème : https://obligation-energie.fr/observatoire/
- Méthode et sources du site : https://obligation-energie.fr/a-propos/
- Historique des textes : https://obligation-energie.fr/historique-des-textes/
- Organisation sur data.gouv.fr : https://www.data.gouv.fr/organizations/obligation-energie
- Jeu de données par département sur data.gouv.fr : https://www.data.gouv.fr/datasets/obligations-energie-des-batiments-professionnels-par-departement-parkings-aper-decret-tertiaire-dpe-bornes-coproprietes
- Modules gratuits à intégrer (copropriété, département) : https://obligation-energie.fr/integrer-le-widget/

## Ce que couvrent les données

Les départements de métropole et d'outre-mer (104 lignes). Pour chacun : parkings de plein air de plus de
1 500 m², bâtiments de commerce, services ou sport d'au moins 1 000 m² au sol, déclarations OPERAT,
DPE tertiaires et part F ou G, points de recharge ouverts au public, copropriétés immatriculées, bilans GES
publiés, installations photovoltaïques.

Ce sont des **comptes tirés de bases publiques**, donc des minimums : ni un recensement des sites soumis à
une obligation, ni un constat de conformité. Une case vide veut dire « donnée absente », jamais zéro.

## Sources

La liste complète, avec millésime ou date de relevé, adresse officielle et licence, est dans
[`sources.csv`](sources.csv). Les principales :

| Donnée | Producteur | Usage |
| --- | --- | --- |
| BD TOPO, parkings et bâtiments | IGN (Géoplateforme, service WFS) | parkings de plus de 1 500 m², bâtiments de plus de 1 000 m² |
| Consommation des bâtiments tertiaires par commune | ADEME (déclarations OPERAT) | déclarations, surfaces, kWh par m² |
| DPE tertiaire depuis juillet 2021 | ADEME | nombre de DPE, étiquettes A à G |
| Base nationale des IRVE | data.gouv.fr | points de recharge ouverts au public |
| Registre national des copropriétés | ANAH | copropriétés par taille et stationnement |
| Bilans GES | ADEME | bilans publiés |
| Registre des installations de production | ODRÉ | installations photovoltaïques |

## Méthode, en bref

1. **Parkings (loi APER).** Polygones de nature « Parking » de la BD TOPO, hors parkings souterrains ou
   couverts, surface calculée sur le polygone. Seuils de l'article 40 de la loi n° 2023-175 : 1 500 m²
   (obligation) et 10 000 m² (échéance plus proche). La base ne contient pas tous les parkings et ne dit
   pas qui les possède.
2. **Bâtiments tertiaires.** Bâtiments de la BD TOPO d'usage « Commercial et services » ou « Sportif »
   d'au moins 1 000 m² au sol. L'emprise au sol n'est pas la surface de plancher du décret tertiaire :
   c'est un repère, pas la liste des assujettis.
3. **OPERAT.** Sommes par département des déclarations, surfaces et consommations publiées par l'ADEME
   par commune. Les communes avec trop peu de déclarations ne sont pas divulguées : les totaux sont des
   minimums. kWh par m² = consommation déclarée / surface déclarée.
4. **DPE tertiaires.** Sous 100 DPE étiquetés, la part F ou G n'est ni publiée ni classée. Un DPE sans
   étiquette compte dans le total, pas dans la répartition.
5. **Bornes.** Chaque point de recharge de la base IRVE est rattaché au département par ses coordonnées.
   Les points réservés aux salariés et aux flottes n'y figurent pas : la base mesure l'offre publique, pas
   le respect de l'obligation des parkings.
6. **Rangs.** 1 = valeur la plus élevée de France, parmi les départements qui ont une valeur.
7. **Mise à jour.** Les données ADEME, ANAH, IRVE et ODRÉ sont relevées automatiquement le 3 de chaque mois ; les comptes IGN datent du relevé indiqué dans `sources.csv`. Chaque relevé est daté sur les pages.

## Fichiers ouverts

| Fichier | Contenu |
| --- | --- |
| https://obligation-energie.fr/donnees/obligations-energie-departements.csv | une ligne par département, tous les comptes ci-dessus |
| https://obligation-energie.fr/donnees/parkings-loi-aper.csv | chaque parking de plus de 1 500 m², avec surface et échéance |
| https://obligation-energie.fr/donnees/batiments-tertiaires-1000m2.csv | bâtiments de plus de 1 000 m² au sol |

Un exemple de lecture est dans [`exemples/lire_departements.py`](exemples/lire_departements.py)
(bibliothèque standard de Python, rien à installer).

## Intégrer les données dans un site

Deux modules gratuits, sans cookie (copropriété, département) : https://obligation-energie.fr/integrer-le-widget/

## Licence et citation

Données dérivées et documentation : [Licence Ouverte 2.0 (Etalab)](LICENSE). Vous pouvez les réutiliser,
y compris commercialement, en citant la source. Citation courte :

> Source : Obligation Énergie, d'après l'IGN (BD TOPO), l'ADEME, l'ANAH et data.gouv.fr, https://obligation-energie.fr/observatoire/

Citation complète dans [`CITATION.cff`](CITATION.cff).

## Erreur ou question

Une valeur vous semble fausse : ouvrez une *issue* sur ce dépôt ou écrivez à contact@obligation-energie.fr,
avec le code du département.
