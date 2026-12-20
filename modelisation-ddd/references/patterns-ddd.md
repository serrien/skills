# Aide-mémoire des patterns DDD

Définitions courtes à réutiliser dans les livrables (première occurrence expliquée, ensuite le nom anglais suffit).

## Stratégique — sous-domaines
- **Core domain** — ce qui différencie l'organisation ; mérite le meilleur modèle et les meilleures personnes.
- **Supporting subdomain** — nécessaire, spécifique, mais non différenciant.
- **Generic subdomain** — problème résolu ailleurs (achat, réutilisation : identité, géographie, nomenclatures).

## Stratégique — relations entre contextes (context map)
- **Anti-Corruption Layer (ACL)** — couche de traduction qui protège le modèle interne d'un modèle externe.
- **Open Host Service (OHS)** — service/API publique et stable offerte à plusieurs consommateurs.
- **Published Language** — langage d'échange documenté et partagé (schémas d'événements, format d'API).
- **Customer/Supplier** — l'aval exprime ses besoins à l'amont, qui les planifie.
- **Conformist** — l'aval adopte le modèle de l'amont sans négocier (régulateur, progiciel).
- **Shared Kernel** — petit sous-modèle partagé et co-géré par deux contextes (à utiliser avec parcimonie).
- **Partnership** — deux équipes qui réussissent ou échouent ensemble, évolutions coordonnées.
- **Separate Ways** — pas d'intégration ; chacun sa solution.

## Tactique — briques
- **Aggregate / Aggregate Root** — grappe d'objets traitée comme une unité de cohérence ; seul point d'entrée = la racine.
- **Entity** — objet défini par une identité qui persiste à travers les changements.
- **Value Object** — objet défini par ses valeurs, immuable, sans identité ; porte de la validation.
- **Domain Event** — fait métier survenu, au passé, immuable.
- **Command** — intention de changer l'état, à l'impératif ; peut être refusée.
- **Domain Service** — opération métier qui n'appartient naturellement à aucun agrégat (souvent un calcul sur plusieurs agrégats, ex. un verdict).
- **Policy (règle de réaction)** — « quand tel événement, alors telle commande » ; matérialise la cohérence à terme.
- **Saga / Process Manager** — coordination d'un processus long sur plusieurs agrégats/contextes, avec compensation.
- **Repository** — accès à des agrégats racines comme à une collection ; méthodes métier.
- **Factory** — encapsule une création complexe (invariants dès la naissance).
- **Specification** — règle métier réutilisable exprimée comme un prédicat (sélection, validation).
- **Read model / projection** — vue dérivée optimisée pour la lecture, alimentée par événements.

## Heuristiques
- Un agrégat = une frontière de cohérence transactionnelle, pas un « objet métier avec tout ce qui s'y rattache ».
- Petit agrégat, référence par identité, cohérence à terme au-delà.
- Un invariant qui traverse deux agrégats est soit (a) un signe qu'ils doivent fusionner, soit (b) une règle à terme portée par une policy, soit (c) un verdict à calculer par un service.
- Le temps est souvent un concept du domaine : périodes de validité en Value Object, événements d'échéance (« Expirée ») plutôt que des batchs implicites.
