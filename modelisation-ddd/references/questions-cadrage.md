# Banque de questions de cadrage

À piocher, pas à réciter. Choisis les 4 à 8 questions dont la réponse change le plus le modèle, en tenant compte de ce que les sources disent déjà. Préfère des questions à choix avec des options concrètes tirées du domaine (« un même X peut-il être à la fois A et B ? ») plutôt que des questions ouvertes abstraites (« quels sont vos besoins ? »).

**Option « je ne sais pas → recherche » :** termine chaque salve en proposant de chercher sur internet les réponses que l'utilisateur ne connaît pas. Les questions qui s'y prêtent le mieux : réglementation (§7), fonctionnement type des acteurs et parcours standards du secteur (§3), vocabulaire et typologies de marché (§4), cycles de vie usuels (§5). Celles qui ne s'y prêtent pas : choix internes, irritants, systèmes existants (§8) — pour celles-là, passer en hypothèse ⚠️.

## 1. Intention et valeur
- Quelle est la **question opérationnelle centrale** à laquelle le système doit répondre de façon fiable ? (ex. « ce distributeur est-il habilité à vendre ce produit aujourd'hui ? »)
- Le système est-il une **source de vérité** (référentiel), un **processus** (workflow), un **calcul** (moteur), ou un **agrégateur** (vue) ?
- Qu'est-ce qui coûte cher quand c'est faux aujourd'hui ? (risque réglementaire, perte financière, double saisie…)

## 2. Périmètre
- Qu'est-ce qui est explicitement **hors périmètre** (géré par un système voisin) ?
- Quels systèmes **amont** fournissent des données, et lesquels **aval** consomment ?
- Mono-pays / multi-pays ? Mono-entité / multi-entités / multi-clients (marque blanche) ?

## 3. Acteurs et usages
- Qui crée, modifie, valide, consomme ? Y a-t-il des circuits de validation (4 yeux) ?
- Quels sont les 3 à 5 parcours principaux (du déclencheur au résultat) ?

## 4. Concepts et pièges de typage
- Existe-t-il des « types » d'objets métier (catégories, populations) ? Un même objet peut-il **cumuler** plusieurs types, ou **changer** de type dans le temps ? (signal fort pour modéliser par rôles plutôt que par types)
- Y a-t-il des **hiérarchies** ? Sont-elles internes à une entité (organigramme) ou entre entités distinctes (réseau, graphe) ?
- Quels mots ont **plusieurs sens** selon les équipes ?
- Quels identifiants font foi pour dire « c'est le même » ? (dédoublonnage, golden record)

## 5. Temps et cycle de vie
- Les données sont-elles **datées** (périodes de validité, historique, effet rétroactif) ?
- Quels états traverse l'objet principal ? Qui/quoi déclenche les transitions ?
- Faut-il pouvoir répondre « quelle était la situation à telle date ? »

## 6. Règles et invariants
- Quelles règles ne doivent **jamais** être violées, même un instant ? Lesquelles peuvent être rétablies « un peu plus tard » ?
- Quels seuils chiffrés existent, et sont-ils susceptibles d'évoluer (à paramétrer) ?

## 7. Réglementation et conformité
- Le domaine est-il réglementé ? Par quels textes/registres/autorités ?
- La réglementation est-elle **locale** (à isoler dans une extension) ou universelle pour le périmètre ?

## 8. Existant
- Y a-t-il un système actuel, des écrans, un schéma de données, des extractions ? Peux-tu les partager ?
- Quels sont les contournements (« bidouilles ») connus de l'existant ? (ils révèlent souvent le concept manquant)

## 9. Livrable
- Public principal : métier, architectes, développeurs ? (influe sur le niveau de détail)
- Contraintes de format ou d'outillage (Mermaid, outil de modélisation, wiki) ?
