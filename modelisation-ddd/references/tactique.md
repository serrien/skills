# Guide — Phase tactique

## Sommaire
1. Préalable : relire le stratégique
2. Méthode de conception des agrégats (pas à pas)
3. `tactique/README.md`
4. `00-vue-ensemble.md`
5. `1x-<contexte>.md` — plan détaillé + exemple
6. `80-contrats-integration.md`
7. `90-modele-de-donnees.md`
8. `91-scenarios.md`
9. Rétroaction vers le stratégique
10. Check-list de qualité

---

## 1. Préalable

Relis **intégralement** `strategique/` (02, 04, 05, 06 et annexes surtout). Le tactique ne réinvente pas le langage : il le *précise*. Fais la liste :
- des contextes internes (→ un fichier `1x-` chacun, numérotés dans l'ordre du 04, le core en premier) ;
- des événements du 06 (chacun devra avoir un agrégat émetteur) ;
- des invariants pressentis (04, 06) ;
- des cas concrets en annexe (→ scénarios).

## 2. Méthode de conception des agrégats

Appliquer, contexte par contexte :

1. **Lister les invariants** du contexte (règles qui ne doivent jamais être fausses). Formule-les en une phrase testable.
2. **Classer chaque invariant** : doit-il être vrai *à la fin de chaque transaction* (cohérence forte) ou peut-il être rétabli *après coup* (cohérence à terme, via un événement + une policy) ? Pose la question métier : « si pendant 2 secondes c'est faux, est-ce grave ? »
3. **Former les agrégats autour des invariants forts** : les objets qui doivent changer ensemble pour respecter un invariant fort vont dans le même agrégat. Le reste est un agrégat séparé.
4. **Règles de Vernon** (à citer quand elles motivent un choix) :
   - modéliser les vrais invariants dans les frontières de cohérence ;
   - concevoir de **petits agrégats** ;
   - **référencer les autres agrégats par identité** (jamais par objet) ;
   - utiliser la **cohérence à terme** hors de la frontière ;
   - une transaction = un agrégat modifié.
5. **Identifier entités et value objects** dans chaque agrégat : entité si identité propre et cycle de vie suivi ; value object si défini par ses valeurs, immuable, remplaçable (Période, Montant, Adresse, IdentifiantsLégaux, Portée…). Préférer les VO : ils portent la validation (« une Période a début ≤ fin »).
6. **Attention aux collections non bornées** : un agrégat qui contient « toutes les relations » ou « toutes les unités » d'une grande entité risque la contention. Si la collection peut croître sans limite et que l'invariant n'exige pas de la charger entière, sortir l'élément en agrégat séparé (avec invariant d'unicité garanti par contrainte ou par service).
7. **Écrire une mini-ADR** par frontière non évidente : options envisagées, choix, raison, conséquence.

## 3. `tactique/README.md`

Titre, lien vers `../strategique/README.md`, tableau d'ordre de lecture des fichiers tactiques, **conventions de notation** (stéréotypes `<<Aggregate Root>>`, `<<Entity>>`, `<<Value Object>>`, `<<Reference>>` pour une référence externe, `<<Domain Service>>`), statut, liste des **mises à jour remontées au stratégique**, et éventuels faux positifs du script de contrôle.

## 4. `00-vue-ensemble.md`

- **Carte des agrégats** : tableau contexte / agrégat (racine) / entités internes / VO principaux / référencé par identité.
- **Diagramme** `flowchart` des agrégats regroupés par contexte (`subgraph`), flèches = références par identité.
- **Décisions de frontières** (mini-ADR) : `### D1 — <question>` avec *Contexte*, *Options*, *Décision*, *Conséquences*.
- **Table de cohérence des invariants** : `Invariant | Agrégat garant | Cohérence (transactionnelle / à terme) | Mécanisme (méthode, contrainte, policy + événement)`.

Exemple de ligne :

| Invariant | Garant | Cohérence | Mécanisme |
|---|---|---|---|
| INV-01 Tout distributeur a exactement une unité racine | `StructureInterne` | À terme (création) puis transactionnelle | Policy `QuandDistributeurEnregistré → CréerUnitéRacine` ; ensuite la racine ne peut être ni supprimée ni déplacée |
| INV-02 Habilitation = immatriculation active + conformité FR | Aucun (verdict dérivé) | Calculé à la demande | Domain service `ÉvaluateurHabilitation` lisant `Immatriculation` et `DossierConformité` |

Numérote les invariants (`INV-01`…) : les scénarios et les commandes y feront référence.

## 5. Fichier par contexte `1x-<contexte>.md`

Plan imposé (garder les titres pour que le contrôle et la lecture soient homogènes) :

```
# 1x — <Contexte> (tactique)
> Rappel : responsabilité du contexte (1 phrase, cf. strategique/04) et langage local.

## Agrégats
### <Agrégat> (Aggregate Root)
- Identité : <XxxId> (UUID)
- Entités internes : …
- Value objects : …
- Références (par identité) : …
- Pourquoi cette frontière : … (renvoi vers D-n de 00 si mini-ADR)

## Value objects
| VO | Composition | Règles de validation |

## Invariants
| ID | Énoncé | Garanti par | Cohérence |

## Commandes
| Commande | Agrégat cible | Préconditions | Invariants vérifiés | Événement(s) émis |

## Événements de domaine
| Événement | Émetteur | Payload | Version | Clé d'idempotence | Consommateurs |

## Cycle de vie
(stateDiagram-v2 par agrégat ayant des états)

## Services, policies, repositories, factories
- Domain services : nom, entrée, sortie, pourquoi ce n'est pas une méthode d'agrégat
- Policies (réactions à des événements, internes ou inter-contextes)
- Repositories : un par agrégat racine, méthodes de recherche métier (pas de CRUD générique)
- Factories : quand la création est complexe (ex. création d'un agrégat + racine auto-créée)

## Diagramme de classes
(classDiagram du contexte avec stéréotypes)

## Questions ouvertes
```

**Règles pour le payload des événements :** identifiant de l'agrégat, données nécessaires aux consommateurs pour ne pas avoir à rappeler l'émetteur (mais pas l'agrégat entier), `occurredAt`, `version` (schéma, ex. `v1`), métadonnées de corrélation. Clé d'idempotence = identifiant d'agrégat + numéro de version d'agrégat, ou identifiant de commande.

### Exemple (extrait, contexte « Référentiel Distributeur »)

```markdown
### Distributeur (Aggregate Root)
- Identité : `DistributeurId` (UUID)
- Entités internes : `RôleDeDistribution`, `RéférenceExterne`
- Value objects : `Période`, `Canal`, `Statut`
- Références par identité : `TiersId` (contexte Tiers), `RéseauCommercialId`
- Pourquoi cette frontière : les rôles et références externes n'ont pas de sens hors du distributeur et sont peu nombreux (collection bornée). Les immatriculations, relations et unités sont des agrégats séparés (D1, D2).

| ID | Énoncé | Garanti par | Cohérence |
|---|---|---|---|
| INV-03 | Un distributeur actif a au moins un rôle ouvert | `Distributeur.clôturerRôle()` refuse de clôturer le dernier rôle d'un distributeur actif | Transactionnelle |
| INV-04 | Une référence externe `(système, code)` désigne un seul distributeur | Contrainte d'unicité + `ServiceDédoublonnage` | Transactionnelle (contrainte) |

| Commande | Agrégat | Préconditions | Invariants | Événements |
|---|---|---|---|---|
| EnregistrerDistributeur | Distributeur (factory) | Tiers résolu ; aucune référence externe en collision | INV-04 | DistributeurEnregistré |
| SuspendreDistributeur | Distributeur | Statut = ACTIF | — | DistributeurSuspendu |

| Événement | Émetteur | Payload | Version | Idempotence | Consommateurs |
|---|---|---|---|---|---|
| DistributeurEnregistré | Distributeur | distributeurId, tiersId, rôles[], paysExercice, occurredAt | v1 | distributeurId + version agrégat | Réseau (création unité racine), Conformité |
```

```mermaid
stateDiagram-v2
    [*] --> PROSPECT : EnregistrerDistributeur
    PROSPECT --> ACTIF : ActiverDistributeur [habilite]
    ACTIF --> SUSPENDU : SuspendreDistributeur
    SUSPENDU --> ACTIF : ActiverDistributeur [habilite]
    ACTIF --> RADIE : RadierDistributeur
    SUSPENDU --> RADIE : RadierDistributeur
    RADIE --> [*]
```

## 6. `80-contrats-integration.md`

- **Open Host Service** : pour chaque service exposé — nom en forme de question, entrée, sortie (verdict + motifs), règles, exemples de réponses, SLA de fraîcheur si cohérence à terme.
- **Anti-Corruption Layers** : pour chaque système externe — table de mapping `concept externe → concept du modèle`, règles de traduction, cas rejetés, stratégie en cas de donnée inconnue.
- **Published Language / catalogue d'événements publiés** : événements visibles hors du contexte, schéma, garanties (ordre, au-moins-une-fois), politique de versionnement.

## 7. `90-modele-de-donnees.md`

Par agrégat : table(s) ou document(s), clé primaire, clés étrangères **uniquement vers l'identité** d'autres agrégats (pas de jointures transactionnelles inter-agrégats), contraintes d'unicité qui portent des invariants, colonnes de version (verrou optimiste), historisation (périodes de validité). Séparer les blocs « cœur » et « extension spécifique » si le stratégique les sépare. Peut reprendre et affiner un modèle de données déjà ébauché dans le stratégique.

## 8. `91-scenarios.md`

Format :

```gherkin
Scénario S-01 — <titre> (rejoue annexe 2 / vérifie INV-01)
  Étant donné …
  Quand <commande>
  Alors <événement(s)> 
  Et <état attendu / invariant respecté>
```

Couvrir : chaque cas concret des annexes, chaque invariant fort (cas passant + cas refusé), chaque policy inter-contextes, au moins un cas de cohérence à terme (état transitoire puis rétabli).

## 9. Rétroaction vers le stratégique

Le tactique révèle souvent un concept manquant, un événement oublié ou une frontière mal placée. Dans ce cas : mets à jour le fichier stratégique concerné (02, 04, 06), et liste ces mises à jour dans `tactique/README.md` (section « Remontées au stratégique »). Le modèle doit rester un seul tout cohérent.

## 10. Check-list de qualité

- [ ] Chaque contexte interne du 04 a son fichier `1x-`.
- [ ] Chaque agrégat a une justification de frontière.
- [ ] Chaque invariant a un ID, un garant et un mode de cohérence.
- [ ] Chaque événement du 06 a un émetteur et un payload ; aucun événement tactique n'est absent du 06 (ou il y a été ajouté).
- [ ] Les références inter-agrégats sont par identité.
- [ ] Chaque agrégat à états a un `stateDiagram-v2`.
- [ ] Les verdicts dérivés sont des services, pas des attributs stockés.
- [ ] Chaque système externe a son ACL décrit ; chaque OHS a son contrat.
- [ ] Les cas des annexes sont rejoués en scénarios.
- [ ] Le script `check_coherence.py` ne signale plus d'écart réel.
