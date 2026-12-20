# Skills

Marketplace de plugins Claude (`serrien-skills`).

## Plugins

### `architecture`

Skills d'architecture et de conception.

| Skill | Description |
|---|---|
| [`modelisation-ddd`](modelisation-ddd/SKILL.md) | Modélisation DDD complète : cadrage (questions + recherche web), stratégique (langage ubiquitaire, sous-domaines, bounded contexts, context map, événements), puis tactique (agrégats, invariants, événements détaillés, cycles de vie, contrats OHS/ACL, modèle de données, scénarios). |

## Installation (Claude Code)

```
/plugin marketplace add serrien/skills
/plugin install architecture@serrien-skills
```

La skill est ensuite disponible sous le nom `architecture:modelisation-ddd`.

## Ajouter une skill au plugin

1. Créer la skill à la racine : `<nom-skill>/SKILL.md` (frontmatter `name` + `description`) et ses ressources.
2. Créer le lien `.claude/skills/<nom-skill>` → `../../<nom-skill>` : `ln -s ../../<nom-skill> .claude/skills/<nom-skill>` (git le stocke comme un fichier dont le contenu est `../../<nom-skill>`).
3. Ajouter `"./<nom-skill>"` au tableau `skills` de l'entrée `architecture` dans `.claude-plugin/marketplace.json`, et incrémenter `version`.
4. L'ajouter au tableau ci-dessus.

Le lien de `.claude/skills/` rend la skill disponible quand on travaille dans ce dépôt avec Claude Code ; le plugin, lui, charge directement le dossier racine.

## Structure

```
.claude-plugin/marketplace.json            # marketplace « serrien-skills » ; plugin « architecture » → skills: ["./modelisation-ddd"]
.claude/skills/modelisation-ddd            # lien symbolique → ../../modelisation-ddd
modelisation-ddd/                          # la skill (SKILL.md, references/, assets/, scripts/, evals/)
```
