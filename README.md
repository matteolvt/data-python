# 📁 Lien du Dataset :https://drive.google.com/drive/folders/1yeSr9jFNH21v2nc9iwbtN01epTC9Z7gr?usp=sharing

# 🏎️ Analyse des Ventes Lamborghini (2020-2025)

Projet Python orienté Data — analyse complète des ventes mondiales Lamborghini par modèle, région, couleur et type de carburant.

---

## 📁 Structure du projet

```
project/
├── script.py                      # Script principal d'analyse
├── lamborghini_sales_2020_2025.csv  # Dataset source
└── README.md
```

---

## 📦 Prérequis

- Python 3.8+
- pip

### Installation des dépendances

```bash
pip install pandas plotly
```

Ou dans un environnement virtuel (recommandé) :

```bash
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

pip install pandas plotly
```

---

## 🚀 Lancement

```bash
python script.py
```

---

## 📊 Dataset

**Fichier :** `lamborghini_sales_2020_2025.csv`

| Colonne            | Description                              |
| ------------------ | ---------------------------------------- |
| `Model`            | Nom du modèle Lamborghini                |
| `Year`             | Année de vente (2020 → 2025)             |
| `Region`           | Région de vente (EMEA, Americas, APAC)   |
| `Color`            | Couleur du véhicule                      |
| `Fuel Type`        | Type de motorisation (Gasoline / Hybrid) |
| `Sales Volume`     | Nombre d'unités vendues                  |
| `Base Price (USD)` | Prix de base en dollars                  |
| `Horsepower`       | Puissance en chevaux (HP)                |

**Dimensions :** ~96 lignes × 10 colonnes

---

## 🔍 Contenu de l'analyse

### Niveau 1 — Affichage et filtrage simple

Exploration des colonnes, modèles uniques, années, régions, couleurs et types de carburant disponibles.

### Niveau 2 — Requêtes ciblées

Filtrage conditionnel avec pandas :

- Volume de ventes de l'Urus en 2022
- Prix de base du Revuelto
- Ventes Aventador en EMEA en 2021
- Modèles disponibles en motorisation hybride
- Volume total Americas en 2023

### Niveau 3 — Agrégations

Utilisation de `groupby`, `sum`, `mean` :

- Ventes totales par année
- Ventes par modèle (toutes années)
- Volume moyen par région
- **Chiffre d'affaires estimé** par année (`Prix × Volume`)
- Puissance moyenne par modèle

### Niveau 4 — Filtres avancés

Conditions multiples et croisements :

- Entrées dépassant 5 000 ventes (modèle + région + année)
- Modèles hybrides vendus après 2023
- Combinaisons Modèle/Région avec CA > 1 milliard USD
- Régions où l'Urus SE a vendu > 4 000 unités en 2025

### Niveau 5 — Tris et classements

- Année avec le plus de ventes
- Top 5 des meilleures entrées de vente
- Modèle le moins vendu sur toute la période
- Top 3 des régions par CA total
- Classement des modèles par prix moyen

### Niveau 6 — Visualisations Plotly

6 graphiques interactifs générés avec `plotly.express` :

| #   | Type           | Description                            |
| --- | -------------- | -------------------------------------- |
| 1   | `px.line()`    | Évolution des ventes totales 2020-2025 |
| 2   | `px.pie()`     | Répartition des ventes par modèle      |
| 3   | `px.bar()`     | Ventes annuelles par modèle (groupé)   |
| 4   | `px.line()`    | Évolution des ventes par région        |
| 5   | `px.bar()`     | CA estimé par modèle (horizontal)      |
| 6   | `px.scatter()` | Corrélation Puissance (HP) vs Volume   |

### Bonus — Analyses avancées

- Taux de croissance par modèle (première vs dernière année)
- Évolution de la part des ventes hybrides par année
- Modèle le plus rentable par région
- Couleur la plus populaire par modèle
- Bilan global Essence vs Hybride

---

## 📈 Résultats clés

- **+59%** de croissance des ventes entre 2020 et 2025
- **L'Urus** est le modèle dominant avec ~47 200 unités vendues
- La part des ventes hybrides passe de **0% (2020) à 41,6% (2025)**
- **L'EMEA** est la région générant le plus fort chiffre d'affaires
- CA total estimé sur la période : **~$48 milliards USD**

---

## 🛠️ Stack technique

| Outil            | Usage                               |
| ---------------- | ----------------------------------- |
| `pandas`         | Manipulation et analyse des données |
| `plotly.express` | Visualisations interactives         |
| `Python 3.x`     | Langage principal                   |

---
