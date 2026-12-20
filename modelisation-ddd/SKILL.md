---
name: modelisation-ddd
description: Mène une modélisation Domain-Driven Design complète d'un domaine métier, en français, sous forme de dossier Markdown versionnable — phase stratégique (contexte métier, langage ubiquitaire, sous-domaines, bounded contexts, context map, événements) puis phase tactique (agrégats, entités, value objects, invariants, commandes/événements détaillés, cycles de vie, services, contrats OHS/ACL, modèle de données, scénarios). Utilise cette skill dès que l'utilisateur veut modéliser un domaine, un référentiel ou un SI « en DDD », parle de bounded context, context map, agrégat, event storming, langage ubiquitaire, ou veut transposer un existant (pptx, doc, schéma BDD, code legacy) dans un modèle cible — même s'il ne dit pas explicitement « DDD ». Utilise-la aussi pour compléter ou approfondir une modélisation DDD existante (ex. passer du stratégique au tactique).
---

# Modélisation DDD (stratégique → tactique)

Cette skill produit une modélisation DDD **lisible par le métier et exploitable par les équipes techniques** : un dossier de fichiers Markdown numérotés, avec diagrammes Mermaid, qui se lit dans l'ordre et se versionne dans git.

Elle reproduit une méthode éprouvée (projet « Référentiel Distributeurs ») : **stratégique d'abord**, validation, **puis tactique**. Le stratégique fixe le *quoi* et les *frontières* ; le tactique fixe le *comment* à l'intérieur de chaque frontière. Faire le tactique sans frontières validées produit des agrégats obèses et un langage incohérent — d'où l'ordre.

## Vue d'ensemble du déroulé

| Phase | Objectif | Sortie | Point d'arrêt |
|---|---|---|---|
| 0. Cadrage | Comprendre l'intention, collecter les sources, lever les ambiguïtés | Questions à l'utilisateur, puis `01-contexte-metier.md` | Valider l'intention et le périmètre |
| 1. Stratégique | Langage, découpage, frontières, intégrations, événements | `strategique/01` → `06` + annexes + `README.md` | **Validation obligatoire** avant tactique |
| 2. Tactique | Concevoir l'intérieur de chaque bounded context | `tactique/` (voir plus bas) | Revue finale |
| 3. Contrôle | Cohérence croisée stratégique ↔ tactique | Rapport du script + corrections | — |

Détecte où en est l'utilisateur : s'il fournit déjà un dossier `strategique/` validé, passe directement en phase 2 (après l'avoir lu intégralement). S'il demande seulement du stratégique, arrête-toi après la phase 1.

## Phase 0 — Cadrage

Les sources varient : support existant (pptx, doc), notes d'ateliers, schéma de BDD ou code legacy, ou **rien du tout** — juste une intention. Dans tous les cas :

1. **Lis tout ce qui est fourni** avant de poser des questions (les questions doivent être informées par les sources, pas génériques). Pour un pptx/docx, extrais le texte ; repère les champs, les exemples concrets, les identifiants.
2. **Pose des questions de cadrage** — c'est essentiel quand il n'y a pas de source. Utilise l'outil de questions à choix (AskUserQuestion) s'il est disponible, sinon une liste numérotée courte. Pioche dans `references/questions-cadrage.md` : 4 à 8 questions maximum par salve, les plus structurantes d'abord (intention, question opérationnelle centrale, acteurs, cas limites, réglementation, systèmes existants). Fais une deuxième salve si les réponses ouvrent de nouvelles zones d'ombre.
3. **Offre toujours une porte de sortie « je ne sais pas → cherche pour moi ».** Pour chaque question (ou pour la salve entière), propose explicitement l'option de laisser la skill **rechercher sur internet** (pratiques de marché, réglementation, vocabulaire standard du secteur, fonctionnement type des acteurs). Avec l'outil de questions à choix, ajoute une option dédiée (ex. « Je ne sais pas — fais une recherche ») ; en texte libre, rappelle-le en fin de salve. Quand l'utilisateur choisit cette option :
   - lance la recherche web (plusieurs requêtes ciblées, sources officielles et professionnelles en priorité) ;
   - restitue une **synthèse courte et sourcée** des constats, en signalant ce qui varie selon les organisations (« chez la plupart des courtiers grossistes… ; chez certains… ») ;
   - transforme chaque constat en **proposition à valider** (« Je retiens X, sauf avis contraire »), car une pratique de marché n'est pas forcément la pratique de l'utilisateur ;
   - trace ces éléments dans `01-contexte-metier.md`, section « Éléments issus de recherche » (🔎 constat — source — date), distincte des faits fournis par l'utilisateur et des hypothèses.
4. Si l'utilisateur **ne peut pas répondre et que la recherche ne tranche pas** (pratique interne, choix d'organisation), ou s'il demande d'avancer, continue avec des **hypothèses explicites** : liste-les dans `01-contexte-metier.md` (section « Hypothèses à valider »), et marque-les ⚠️ là où elles influencent le modèle. Ne les fais jamais passer pour des faits.
5. Si le domaine est **réglementé** (assurance, banque, santé, énergie…), vérifie les faits réglementaires par recherche web quand c'est possible, cite les sources et date la vérification. Un modèle bâti sur une catégorie réglementaire erronée est faux à la base.

## Phase 1 — Stratégique

Lis `references/strategique.md` : il détaille le contenu attendu, les règles de qualité et un extrait d'exemple pour chaque fichier. Les squelettes sont dans `assets/templates/strategique/`.

Fichiers produits dans `strategique/` :

| # | Fichier | Contenu |
|---|---|---|
| — | `README.md` | Présentation, ordre de lecture, décision clé, statut, sources |
| 01 | `01-contexte-metier.md` | Intention, enjeu, **décision(s) de modélisation structurante(s)**, périmètre in/out, parties prenantes, hypothèses |
| 02 | `02-ubiquitous-language.md` | Glossaire : une définition par terme, distinctions avec les voisins |
| 03 | `03-sous-domaines.md` | Core / supporting / generic, justifiés |
| 04 | `04-bounded-contexts.md` | Contextes internes et externes, responsabilité, langage local, ce qu'ils ne contiennent pas |
| 05 | `05-context-map.md` | Diagramme Mermaid + tableau des patterns d'intégration |
| 06 | `06-evenements-cles.md` | Commandes → événements par contexte, politiques inter-contextes, invariant central |
| A* | `annexeN-*.md` | Correspondance avec l'existant + transposition des cas concrets de l'existant |

Principes qui font la valeur de la méthode (développés dans la référence) :

- **Chercher la décision structurante.** La plupart des domaines ont un piège de modélisation (ex. typer le distributeur par population au lieu de le modéliser par rôles + habilitations). Nomme-le, explique pourquoi l'approche naïve casse, et énonce la décision. C'est souvent ce qui a le plus de valeur pour le lecteur.
- **Séparer le générique du spécifique** (cœur agnostique vs extension réglementaire/locale/client) quand le domaine le justifie : la spécificité est isolée dans un contexte remplaçable.
- **Un terme, une définition** ; signaler les homonymes entre contextes et les faux amis (« famille ≠ catégorie »).
- **Rejouer l'existant** : chaque exemple concret de la source (écran, slide, extraction) est transposé dans le modèle cible en annexe, avec une lecture critique de ce que l'existant confond.

**Point d'arrêt.** À la fin de la phase 1, présente une synthèse courte (décision structurante, contextes, hypothèses ouvertes) et **demande la validation** avant de lancer le tactique. Si l'utilisateur a explicitement demandé d'enchaîner sans s'arrêter, note-le dans le README et continue.

## Phase 2 — Tactique

Lis `references/tactique.md` : il donne la méthode de conception d'agrégats, le format de chaque fichier et un exemple. Les squelettes sont dans `assets/templates/tactique/`.

Structure produite dans `tactique/` :

```
tactique/
├── README.md                     # index, statut, conventions de notation
├── 00-vue-ensemble.md            # carte des agrégats par contexte, décisions de frontières (mini-ADR), table de cohérence des invariants
├── 1x-<contexte>.md              # un fichier par bounded context interne (10-, 11-, 12-…)
├── 80-contrats-integration.md    # OHS, ACL (tables de mapping), Published Language, catalogue d'événements publiés
├── 90-modele-de-donnees.md       # persistance par agrégat (tables/documents, clés, contraintes d'unicité)
└── 91-scenarios.md               # scénarios Given/When/Then qui rejouent les cas de l'existant et les invariants
```

Chaque fichier de contexte suit le même plan : agrégats (racine, entités, value objects) → invariants → commandes → événements (payload, version, clé d'idempotence) → cycle de vie (`stateDiagram-v2`) → services de domaine, policies, repositories, factories → diagramme de classes (`classDiagram`) → questions ouvertes.

Ce qui distingue un bon tactique d'un simple diagramme de classes :

- **Les frontières d'agrégat sont justifiées par les invariants**, pas par les associations. Un agrégat = ce qui doit être cohérent dans une même transaction. Tout le reste est relié par identifiant et cohérent à terme via événements.
- **Chaque invariant a un propriétaire** (l'agrégat qui le garantit) et un **mode de cohérence** (transactionnel vs éventuel, avec l'événement/policy qui le rétablit).
- **Chaque événement du `06` réapparaît** dans le tactique avec son agrégat émetteur et son payload ; chaque terme du modèle existe dans le `02`. Si le tactique révèle un concept manquant, **mets à jour le stratégique** (glossaire, événements) plutôt que de laisser diverger — et signale-le.
- **Les scénarios prouvent le modèle** : rejoue les cas concrets de l'existant (annexes) et les invariants critiques en Given/When/Then.

Reste au niveau **conceptuel** : pas de code, pas de framework. Les types sont indicatifs (UUID, Date, Money, enum).

## Phase 3 — Contrôle de cohérence

Lance le script de contrôle sur le dossier racine de la modélisation :

```bash
python <chemin-skill>/scripts/check_coherence.py <dossier-modelisation>
```

Il vérifie la présence des fichiers attendus, la présence de diagrammes Mermaid, que les événements cités dans le tactique existent dans le `06`, et que les agrégats/entités du tactique sont définis dans le `02`. Corrige les écarts réels (les faux positifs se signalent dans le README tactique). Termine par un **statut** honnête dans chaque README (établi / ébauche / hypothèses à valider).

## Conventions transverses

- **Langue** : français. Les noms de patterns DDD restent en anglais (Aggregate Root, Value Object, Open Host Service…) avec explication à la première occurrence.
- **Nommage** : concepts du modèle en *PascalCase* dans le tactique (`ConventionDeDistribution`), événements au participe passé (`ImmatriculationExpirée`), commandes à l'infinitif.
- **Mermaid** : identifiants et labels sans accents dans les diagrammes (compatibilité de rendu) ; texte accentué ailleurs.
- **Ton** : phrases courtes, gras pour les décisions et invariants, citations `>` pour les décisions clés et notes réglementaires.
- **Où écrire** : dans le dossier de travail de l'utilisateur, à la racine de son projet de modélisation (créer `strategique/` et `tactique/` s'ils n'existent pas). Ne jamais écraser un fichier existant sans le dire ; en cas de mise à jour d'un livrable existant, préserver son contenu validé.
