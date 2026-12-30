# Maize Genetic Diversity and Variety Selection

## Contexte
Ce projet adapte le modèle pédagogique « Open Science et analyse des données expérimentales » à l'étude de 100 épis appartenant à différentes variétés de maïs (*Zea mays L.*).

## Problématique
Quelle variabilité morpho-agronomique existe entre les variétés étudiées, et comment exploiter les caractères observés pour orienter une présélection variétale ?

## Objectifs
- Collecter et organiser les mesures de 100 épis dans un fichier CSV.
- Décrire les caractères morphologiques et agronomiques.
- Comparer les variétés.
- Étudier les corrélations entre caractères.
- Réaliser une analyse en composantes principales (ACP) et une classification exploratoire.
- Présenter les résultats de façon reproductible avec Python, Git et GitHub.

## Structure du dépôt
```text
maize-genetic-diversity/
├── data/
│   ├── maize_ears.csv
│   └── data_dictionary.csv
├── src/
│   ├── clean_data.py
│   └── analysis.py
├── notebooks/
├── figures/
├── results/
├── docs/
│   └── experimental_protocol.md
├── requirements.txt
└── README.md
```

## Données
Le fichier `data/maize_ears.csv` contient 100 identifiants préparés. Les mesures sont volontairement vides : saisissez vos observations réelles. Le dictionnaire des données explique chaque variable.

## Installation
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Exécution
À partir de la racine du dépôt :
```bash
python src/clean_data.py
python src/analysis.py
```

## Analyses produites
- Statistiques descriptives globales et par variété.
- Matrice de corrélation.
- Boxplots des caractères selon la variété.
- ACP et classification hiérarchique exploratoires.
- ANOVA exploratoire par caractère lorsque les données le permettent.

Les tests statistiques doivent être interprétés en tenant compte du plan d'échantillonnage, de l'indépendance des observations, des effectifs par variété et des hypothèses des tests.

## Limite scientifique essentielle
Les mesures morphologiques et agronomiques étudient la diversité **phénotypique**. Elles ne prouvent pas directement la diversité génétique au niveau de l'ADN. Pour parler de diversité génétique moléculaire, il faut compléter l'étude par des marqueurs SSR, SNP ou RAPD. Les effets environnementaux et l'interaction génotype × environnement doivent également être pris en compte.

## Git et GitHub
```bash
git init
git add .
git commit -m "Initial maize diversity project"
git branch -M main
git remote add origin https://github.com/USERNAME/maize-genetic-diversity.git
git push -u origin main
```
Remplacer `USERNAME` par votre identifiant GitHub et créer d'abord le dépôt distant.
