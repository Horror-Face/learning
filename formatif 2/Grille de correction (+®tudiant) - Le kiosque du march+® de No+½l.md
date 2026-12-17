# Grille de correction — Le kiosque du marché de Noël (formatif)

Total : **50 points**.

## Scénario de test

Entrées à taper dans l'ordre : `1`, `2`, `zz9`, `2`, `b02`, `5`, `x`, `2`, `3`, `2`, `A03`, `4`, `0`

| Étape | Résultat attendu |
| --- | --- |
| Démarrage | 2 avertissements (lignes 8 et 10), `8 produit(s) chargé(s).` |
| `1` | Tableau aligné, valeur totale `937.75` |
| `2` → `zz9` | `Erreur : aucun produit avec ce code.` |
| `2` → `b02` → `5` → `x` → `2` | Erreur d'intervalle, erreur de type, puis `43.12 $ (taxes incluses)` |
| `3` | B02 (1 en stock), C02, A01, A03 |
| `2` → `A03` | Message de rupture de stock, aucune quantité demandée |
| `4` | Gourmandises 385.50, Décorations 318.75, Vêtements 168.00, Artisanat 28.00 |
| `0` | `inventaire.json` créé, B02 a une quantité de 1, accents lisibles |
| Renommer `produits.csv`, relancer | Message d'erreur, 0 produit, aucun plantage |

## Critères

| Partie | Critère | Points |
| --- | --- | :---: |
| **A — Programme principal et menu** (2) | `main()` : chargement, boucle de menu jusqu'à 0, sauvegarde en quittant | 2 |
| **B — Produit (dict)** (10) | `creer_produit()` renvoie un dictionnaire avec les 5 clés demandées | 2 |
| | `valeur_stock()` renvoie `produit["prix"] * produit["quantite"]` | 2 |
| | `vendre()` : valide `1 <= quantite <= produit["quantite"]`, modifie le stock | 2 |
| | `vendre()` renvoie `True` / `False` (pas d'affichage dans la fonction) | 1 |
| | `formater_produit()` renvoie (et n'affiche pas) le format demandé | 3 |
| **C — Chargement CSV** (10) | Ouverture avec `with`, `encoding="utf-8"`, utilise le paramètre `chemin` (et `CHEMIN_CSV` dans `main()`) | 1 |
| | En-tête sauté (`readline()` ou équivalent) | 1 |
| | `strip()` puis `split(",")`; vérification du nombre de champs | 2 |
| | Conversions `float`/`int` dans un `try`/`except ValueError` | 2 |
| | Refus des valeurs négatives; `None` renvoyé pour une ligne invalide | 1 |
| | Avertissement avec le bon numéro de ligne, puis on continue | 1 |
| | `FileNotFoundError` gérée : message et liste vide | 2 |
| **D — Recherche** (3) | Parcours de la liste, renvoie le dictionnaire trouvé | 1 |
| | Renvoie `None` après la boucle (pas dans un `else` de la boucle) | 1 |
| | Recherche insensible à la casse (`upper()`) | 1 |
| **E — Affichage** (5) | En-tête et colonnes alignées (largeurs fixes) | 2 |
| | Prix et valeurs à 2 décimales (`:.2f`), réutilise `valeur_stock()` | 1 |
| | Total cumulé correct | 1 |
| | Cas de la liste vide | 1 |
| **F — À commander** (5) | Construit et **renvoie** une nouvelle liste (filtre) | 2 |
| | Paramètre `seuil` avec valeur par défaut `SEUIL_COMMANDE`, comparaison stricte `<` | 1 |
| | Affichage avec `formater_produit()` | 1 |
| | Message si aucun produit | 1 |
| **G — Par catégorie** (6) | Dictionnaire construit avec le patron compteur/accumulateur (`get()` ou `in`) | 3 |
| | Le dictionnaire est **renvoyé** | 1 |
| | Tri décroissant selon les valeurs (`sorted(..., key=..., reverse=True)`) | 1 |
| | Affichage aligné à 2 décimales | 1 |
| **H — JSON** (4) | Ouverture avec `with`, mode `"w"`, `encoding="utf-8"` | 2 |
| | `json.dump(produits, fichier, indent=4, ensure_ascii=False)` | 2 |
| **I — Vente** (3) | `vendre_produit` : recherche, test de `None`, cas de rupture | 2 |
| | Quantité lue avec `lire_entier(…, 1, produit["quantite"])`; total taxes incluses avec `TAUX_TAXES` | 1 |
| **Qualité** (2) | Noms significatifs, constantes utilisées, pas de répétition, lisibilité | 2 |
| | **Total** | **50** |
