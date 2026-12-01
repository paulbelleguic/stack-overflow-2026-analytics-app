# Axe 2 — Outils IA · Simon

## Objectif

Dans cet axe, j’étudie les assistants IA utilisés par les répondants et ceux qu’ils souhaitent utiliser dans les six prochains mois.

L’objectif est d’identifier des outils à examiner pour le pilote pédagogique DINUM. Les résultats permettent de comparer les usages déclarés et les souhaits, mais pas de déterminer quel assistant est le meilleur.

## Installation et lancement

La contribution se trouve sur la branche `axis-2`.

Depuis Ubuntu WSL :

```bash
mkdir -p ~/projects
cd ~/projects
git clone https://github.com/paulbelleguic/stack-overflow-2026-analytics-app.git
cd stack-overflow-2026-analytics-app
git switch axis-2
uv sync --locked --group exploration
uv run python scripts/download_data.py
uv run streamlit run app.py
```

Ouvrir http://localhost:8501, puis sélectionner **Tools** dans la navigation.

Si le dépôt est déjà présent, préserver les éventuelles modifications locales, puis récupérer les branches :

```bash
git fetch origin
git switch axis-2
```

Pour ouvrir le notebook :

```bash
uv run jupyter lab
```

Ouvrir ensuite `axes/axis_2/exploration.ipynb` et exécuter les cellules dans l’ordre.

L’environnement Python doit être installé dans WSL. Il ne faut pas copier un environnement Windows dans Ubuntu.

## Principaux résultats

La population commune comprend **628 répondants volontaires en France**, pour lesquels le code constitue l’activité principale.

Parmi eux :

- 334 ont renseigné la liste des assistants utilisés sur l’année passée.
- 201 ont renseigné la liste des assistants souhaités pour les six prochains mois.
- 190 ont renseigné les deux listes.

Sur les bases propres à chaque question, Claude Code arrive en tête :

| Assistant | Utilisation passée | Souhait pour les six prochains mois |
|---|---:|---:|
| Claude Code | 222 / 334 | 143 / 201 |
| Copilot | 192 / 334 | 62 / 201 |

Sur les 190 personnes ayant répondu aux deux questions, Cursor est troisième pour l’utilisation passée, avec 50 personnes. Codex est troisième pour les souhaits, avec 39 personnes.

Enfin, **230 personnes sur 334 déclarent au moins deux assistants sur l’année**, soit **68,9 %**. Cela ne signifie pas qu’elles les utilisent simultanément.

Ces résultats décrivent les réponses recueillies. Ils ne représentent pas l’ensemble des développeurs français ni les agents de la DINUM. Ils ne mesurent pas non plus la croissance, la rétention ou la qualité des outils.

## Organisation du code

Les chemins ci-dessous sont relatifs à `axes/axis_2/`, sauf indication contraire.

| Fichier | Rôle |
|---|---|
| `exploration.ipynb` | Exploration des données, hypothèse, comparaisons et conclusion |
| `analysis.py` | Fonctions de calcul utilisées dans les analyses |
| `view.py` | Interface, graphiques, légendes et export agrégé |
| `test_analysis.py` | Tests des calculs et des cas limites |
| `pages/2_Tools.py`, à la racine du dépôt | Page Streamlit de l’axe |

Les principales fonctions de calcul sont :

- `tool_ranking` : classement et dénominateur de chaque question.
- `paired_comparison` : comparaison sur les mêmes répondants.
- `tool_count_distribution` : nombre d’assistants distincts déclarés.
- `selected_tool_details` : détail d’un assistant sur la base appariée.

La page réutilise le chargement et le cache communs au projet. Les données passent par `common_population()`, puis par les filtres de rôle et d’expérience, avant les calculs et l’affichage.

Les clés `axis_2_top_n`, `axis_2_basis` et `axis_2_tool` sont propres à cette page. Les filtres communs conservent leurs clés existantes. Les résultats sont recalculés lorsque les sélections changent.

Aucun téléchargement ou cache supplémentaire n’est ajouté. Les données brutes ne sont pas copiées dans `session_state`.

## Méthode

Les analyses utilisent le CSV officiel et le schéma de l’enquête 2026, téléchargés par `src/data.py`. Aucune donnée individuelle n’est commitée.

Les questions utilisées sont :

- [AICodeAgent](https://github.com/StackExchange/Survey/blob/releases/2026/questions/ai/AICodeAgent.yaml)
- [LLM](https://github.com/StackExchange/Survey/blob/releases/2026/questions/technology/LLM.yaml)
- [Routage du questionnaire](https://github.com/StackExchange/Survey/blob/releases/2026/questions/survey.yaml)

Les questions sont facultatives. Dans le routage archivé, AICodeAgent n’est pas conditionné par AISelect : aucun filtre automatique sur `ai_user` n’est donc appliqué.

Pour traiter les réponses multiples, les choix sont séparés sur `;`, les espaces superflus sont retirés et les doublons sont supprimés pour chaque personne.

Le pourcentage d’un outil correspond au nombre de personnes l’ayant sélectionné, divisé par le nombre de personnes ayant renseigné la liste concernée. Comme plusieurs choix sont possibles, la somme des pourcentages peut dépasser 100 %.

### Bases séparées et base appariée

Les classements peuvent utiliser :

- Les bases séparées : chaque question conserve ses répondants.
- La base appariée : seules les personnes ayant renseigné les deux listes sont conservées.

La comparaison appariée utilise toujours les deux listes renseignées, quel que soit le choix du sélecteur. Les écarts sont exprimés en points de pourcentage sur une base identique.

Les classements simples sont triés par effectif, puis par nom en cas d’égalité. La comparaison appariée est triée selon le maximum des deux effectifs, puis par nom.

Les graphiques sur le nombre d’outils et les fournisseurs gardent leurs propres bases, indiquées dans leurs légendes. Les fournisseurs de modèles sont présentés séparément des assistants.

### Limites d’interprétation

Une liste vide reste une information inconnue. Elle ne permet pas de distinguer une absence d’utilisation, un refus de répondre ou une non-réponse.

De même, un outil absent d’une liste renseignée n’est pas nécessairement rejeté par la personne.

Au moins 20 réponses sont requises pour afficher un graphique. Ce seuil ne rend pas les résultats représentatifs. Les faibles effectifs restent indiqués pour permettre leur interprétation.

Chaque figure et chaque export CSV incluent l’année, le périmètre, les filtres et les dénominateurs.

Les données sont sous licence ODbL 1.0 et les contenus sous licence DbCL 1.0. Aucune comparaison avec 2025 n’est proposée.

## Vérifications

Pour lancer les tests de calcul :

```bash
uv run python -m unittest axes.axis_2.test_analysis
```

Le notebook a été exécuté cellule par cellule avec IPython dans l’environnement Python 3.12 du dépôt. Les sorties agrégées sont sauvegardées.

Le lancement d’un noyau Jupyter TCP étant restreint dans l’environnement de préparation, le démarrage de Jupyter dans Ubuntu WSL reste à vérifier sur mon ordinateur.

Les vérifications Streamlit AppTest couvrent notamment :

- La page sans filtre : 628 personnes, 334 listes d’utilisation et 201 listes de souhaits.
- La base appariée : 190 personnes pour chaque liste.
- L’affichage de tous les outils et la sélection de Cursor.
- Le filtre back-end : 82 personnes, dont 24 avec les deux listes renseignées.
- Les groupes peu renseignés, une combinaison de filtres vide et le dashboard commun.

La vérification dans le navigateur WSL et les captures de l’application restent à faire sur mon ordinateur.

## Points à présenter à l’oral

1. Définir la population étudiée et les deux périodes.
2. Expliquer le parcours d’un chiffre : CSV, filtres, fonction de calcul, graphique.
3. Montrer la différence entre les bases séparées et les 190 répondants appariés.
4. Expliquer pourquoi une réponse vide ne signifie pas « non ».
5. Expliquer pourquoi les pourcentages peuvent dépasser 100 %.
6. Conclure sur les assistants à examiner et les limites de cette analyse.
