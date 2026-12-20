# Guide — Phase stratégique

Pour chaque livrable : **but**, **contenu attendu**, **critères de qualité**, **extrait d'exemple** (tiré de la modélisation « Référentiel Distributeurs » d'assurance, qui sert d'étalon de qualité). Les exemples illustrent le niveau attendu ; ne les recopie pas dans un autre domaine.

## Sommaire
1. README.md
2. 01 — Contexte métier
3. 02 — Langage ubiquitaire
4. 03 — Sous-domaines
5. 04 — Bounded contexts
6. 05 — Context map
7. 06 — Événements clés
8. Annexes — correspondance et transposition de l'existant
9. Pièges fréquents

---

## 1. README.md

**But :** porte d'entrée. Un lecteur pressé doit comprendre en 1 minute le domaine, la décision clé et l'état d'avancement.

**Contenu :** titre « <Domaine> — Modélisation DDD » ; 2 phrases de présentation ; approche retenue (stratégique d'abord, séparation cœur/extension s'il y a lieu) ; **tableau d'ordre de lecture** (# / fichier / contenu / niveau) ; **décision de modélisation clé** en un paragraphe ; **statut** par niveau (établi / ébauche / à valider) ; note réglementaire et **sources datées** si domaine réglementé.

---

## 2. 01 — Contexte métier

**But :** fixer l'intention, l'enjeu réel et la décision structurante.

**Sections :**
- **Intention** — ce que le système doit être (« la source de vérité de *qui… sous quelle forme… pour le compte de qui* »). Si le domaine comporte une typologie, liste-la comme **illustrative**, avec une définition par type.
- **Enjeu** — où est la vraie difficulté (rarement le volume ; souvent l'hétérogénéité, le cumul, le temps). Termine par **la question opérationnelle** en gras.
- **Décision de modélisation structurante** — le piège naïf, pourquoi il casse, la décision (en citation `>`), la conséquence concrète sur un cas réel.
- Autres distinctions structurantes si besoin (ex. « deux hiérarchies distinctes : réseau inter-entités vs structure interne », avec une **règle de décision** applicable nœud par nœud).
- **Périmètre** — dans / hors (et qui gère le hors-périmètre).
- **Parties prenantes** — tableau acteur / intérêt.
- **Séparation cœur / spécifique** — si applicable.
- **Éléments issus de recherche** — constats obtenus par recherche web quand l'utilisateur ne savait pas répondre (🔎 constat — source — date), présentés comme propositions à valider.
- **Hypothèses à valider** — si des questions de cadrage sont restées sans réponse ni constat de recherche (⚠️).

**Exemple (extrait) :**
> **Décision :** on modélise le distributeur **par les rôles qu'il exerce et les habilitations qu'il porte**, et non par son type. Le « type » (« courtier », « banque »…) devient une **vue dérivée** de la combinaison *rôles + immatriculations + relations*.

> **Règle de décision à chaque niveau :** « ce niveau est-il une personne morale distincte, séparément immatriculée ? » Si non → *unité de distribution*. Si oui → *Distributeur* à part entière, relié par une relation inter-entités.

**Qualité :** la décision structurante est falsifiable et appliquée à un exemple ; le périmètre dit qui gère ce qui est exclu.

---

## 3. 02 — Langage ubiquitaire

**But :** une seule définition par terme, réutilisée telle quelle partout (docs, diagrammes, code, échanges).

**Format :** blocs thématiques (A. cœur générique, B. typologie, C. extension spécifique…). Une entrée = `**Terme** — définition.` suivie, si utile, de **la distinction avec les termes voisins** (« À distinguer de… », « Ne pas confondre avec… ») et de la nature DDD pressentie (agrégat racine, value object, référence externe, verdict dérivé).

**Critères :**
- Chaque concept qui apparaîtra en 04–07 et dans le tactique est défini ici.
- Les **verdicts calculés** sont distingués des **données saisies** (ex. « Habilitation à distribuer (verdict) — résultat composite recalculé, jamais stocké »).
- Les **références externes** sont signalées comme telles (« appartient au référentiel X ; on n'en conserve que la référence »).
- Les faux amis du domaine sont désamorcés (ex. « famille ORIAS ≠ catégorie ORIAS ≠ niveau de capacité »).
- Les identifiants sont placés au bon grain (ex. SIREN sur la personne morale, SIRET sur l'établissement).

**Exemple :**
> **Relation de distribution** — Lien orienté entre **deux distributeurs juridiquement distincts** (jamais avec un porteur de risque), qui fonde un droit à distribuer. Porte un type, une portée et une période de validité. À distinguer de la structure *interne* d'un distributeur (voir *Unité de distribution*) et du lien à un porteur de risque, qui est une *Convention de distribution*.

---

## 4. 03 — Sous-domaines

**But :** orienter l'investissement.

**Contenu :** tableau sous-domaine / nature (**Core**, Supporting, Generic) / rôle / frontière générique-spécifique. Puis « Pourquoi X est le cœur » (ce que personne d'autre ne peut fournir, ce que coûte une erreur) et « Pourquoi isoler Y » (si extension spécifique). Si une typologie fonctionnelle se projette sur une nomenclature externe (réglementaire), ajoute une **table de correspondance** fonctionnel → externe.

**Qualité :** un seul core en général (deux au plus, justifiés). Le generic est achetable/réutilisable.

---

## 5. 04 — Bounded contexts

**But :** fixer les frontières de modèle et de langage.

**Pour chaque contexte interne :**
- **Responsabilité** (une phrase, « source de vérité de… »)
- Ce qu'il **détient** (agrégats pressentis)
- **Langage local** — comment les mots changent de sens ici (« dans ce contexte, *distributeur* se réduit à un nœud du graphe »)
- **Invariants clés** pressentis
- **Ne contient pas** — ce qui est délégué ailleurs

**Puis :** tableau des contextes externes/voisins (position amont/aval, rôle) ; correspondance sous-domaine → contexte.

**Qualité :** chaque contexte a une raison d'exister (langage ou rythme d'évolution différent). Pas de contexte « fourre-tout ».

---

## 6. 05 — Context map

**But :** montrer qui dépend de qui et comment on se protège.

**Contenu :**
- Diagramme `flowchart` Mermaid avec `subgraph` externes / internes / consommateurs, flèches libellées par pattern, `classDef` pour colorer core / supporting / externe / aval.
- Tableau amont / aval / pattern / commentaire. Patterns : Anti-Corruption Layer, Open Host Service, Published Language, Customer/Supplier, Conformist, Shared Kernel, Partnership, Separate Ways.
- Mini-glossaire des patterns utilisés (voir `patterns-ddd.md`).

**Qualité :** chaque système externe dont le modèle est imposé (registre officiel, legacy) est derrière un ACL ; le service rendu aux consommateurs principaux est un OHS nommé par sa question (« habilité à distribuer ? »).

---

## 7. 06 — Événements clés

**But :** vue *event storming* qui prépare le tactique.

**Contenu :** par contexte, tableau **Commande** (infinitif) / **Événement produit** (participe passé, PascalCase, en gras) / déclencheur-acteur. Puis **Politiques inter-contextes** au format « **Quand** `Événement` → action → événement émis ». Enfin **l'invariant central** en citation, et le renvoi vers le tactique.

**Qualité :** les événements couvrent tout le cycle de vie des objets principaux (création, changements d'état, fin) ; les politiques expliquent les couplages entre contextes ; chaque événement est un fait métier, pas un CRUD technique (« ImmatriculationExpirée », pas « ImmatriculationUpdated »).

---

## 8. Annexes — existant

Deux types d'annexes, très utiles quand une source existante est fournie :

**Annexe de correspondance** — tableau « champ de l'existant → où dans le modèle cible », en trois blocs : *couverts directement*, *couverts mais dérivés (par choix de conception)*, *hors périmètre (et pourquoi)*. Prouve que rien n'est perdu.

**Annexes de transposition de cas** (une par exemple concret de la source) :
1. **L'illustration de l'existant** — reproduire les données (tableau).
2. **Lecture critique** — ce que les identifiants révèlent (doublons, niveaux internes déguisés en entités, champs qui mélangent deux natures).
3. **Transposition dans notre modèle** — appliquer la règle de décision nœud par nœud.
4. **Schéma cible** (Mermaid).
5. **Ce que ça corrige.**

Ces annexes deviennent ensuite les **scénarios** du tactique (`91-scenarios.md`).

---

## 9. Pièges fréquents

- **Typer par population** (une classe par sorte d'acteur) quand les acteurs cumulent ou changent de rôle.
- **Confondre hiérarchie interne et réseau inter-entités.**
- **Posséder ce qu'on devrait référencer** (catalogue produit, identité légale, porteur de risque).
- **Stocker un verdict** qui devrait être dérivé.
- **Laisser la réglementation locale contaminer le cœur.**
- **Créer une entité par système source** au lieu d'un golden record à N références externes.
- **Bounded contexts calqués sur l'organigramme ou sur les tables** plutôt que sur le langage et les invariants.
