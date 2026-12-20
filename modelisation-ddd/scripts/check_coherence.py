#!/usr/bin/env python3
"""Contrôle de cohérence d'une modélisation DDD (strategique/ + tactique/).

Usage : python check_coherence.py <dossier-modelisation>

Vérifie :
  1. présence des fichiers attendus ;
  2. présence de diagrammes Mermaid là où ils sont attendus ;
  3. événements : ceux du tactique existent dans 06, et ceux de 06 sont repris dans le tactique ;
  4. agrégats / entités / VO du tactique définis dans le langage ubiquitaire (02) ;
  5. invariants (INV-nn) cités mais jamais définis ;
  6. chaque fichier de contexte possède un stateDiagram et un classDiagram.

Sortie : rapport texte. Les « ⚠️ » sont à examiner (faux positifs possibles), les « ❌ » sont des manques.
Code de retour toujours 0 (outil d'aide, pas de blocage).
"""
import re
import sys
import unicodedata
from pathlib import Path

STRAT_FILES = [
    "README.md", "01-contexte-metier.md", "02-ubiquitous-language.md",
    "03-sous-domaines.md", "04-bounded-contexts.md", "05-context-map.md",
    "06-evenements-cles.md",
]
TACT_FILES = [
    "README.md", "00-vue-ensemble.md", "80-contrats-integration.md",
    "90-modele-de-donnees.md", "91-scenarios.md",
]


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s.lower())


def read(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8")
    except Exception:
        return ""


def table_first_col_under(text: str, heading_regex: str) -> list[str]:
    """Première colonne des tableaux situés sous un titre correspondant à heading_regex."""
    out, active = [], False
    for line in text.splitlines():
        if line.startswith("#"):
            active = bool(re.search(heading_regex, line, re.I))
            continue
        if active and line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not cells or set(cells[0]) <= set("-: "):
                continue
            out.append(cells[0])
    return out


def clean_names(cell: str) -> list[str]:
    cell = re.sub(r"[*`_]", "", cell)
    parts = re.split(r"\s*/\s*|\s*,\s*|\s+ou\s+", cell)
    names = []
    for p in parts:
        p = re.sub(r"\(.*?\)", "", p).strip()
        if p and p.lower() not in {"événement", "evenement", "événement produit", "vo", "id"}:
            names.append(p)
    return names


def main(root: Path) -> None:
    strat, tact = root / "strategique", root / "tactique"
    print(f"# Contrôle de cohérence — {root}\n")
    issues = 0

    # 1. Fichiers attendus
    print("## 1. Fichiers attendus")
    for d, files in ((strat, STRAT_FILES), (tact, TACT_FILES)):
        if not d.exists():
            print(f"❌ dossier absent : {d.name}/")
            issues += 1
            continue
        for f in files:
            if not (d / f).exists():
                print(f"❌ {d.name}/{f} manquant")
                issues += 1
    ctx_files = sorted(p for p in tact.glob("1[0-9]-*.md")) if tact.exists() else []
    print(f"- fichiers de contexte tactiques : {[p.name for p in ctx_files] or 'aucun'}")
    if tact.exists() and not ctx_files:
        print("❌ aucun fichier 1x-<contexte>.md")
        issues += 1
    annexes = sorted(strat.glob("annexe*.md")) if strat.exists() else []
    print(f"- annexes : {len(annexes)}\n")

    # 2. Mermaid
    print("## 2. Diagrammes Mermaid")
    must_have = [strat / "05-context-map.md", tact / "00-vue-ensemble.md", *ctx_files]
    for p in must_have:
        if p.exists() and "```mermaid" not in read(p):
            print(f"❌ pas de diagramme mermaid dans {p.parent.name}/{p.name}")
            issues += 1
    for p in ctx_files:
        t = read(p)
        if "stateDiagram" not in t:
            print(f"⚠️ pas de stateDiagram dans {p.name} (normal seulement si aucun agrégat n'a d'états)")
        if "classDiagram" not in t:
            print(f"⚠️ pas de classDiagram dans {p.name}")
    print()

    # 3. Événements
    print("## 3. Événements 06 ↔ tactique")
    t06 = read(strat / "06-evenements-cles.md")
    # Événements = mots PascalCase en gras (au moins deux majuscules : exclut « **Quand** »)
    ev06 = {e for e in re.findall(r"\*\*([A-ZÀ-Ý][\wÀ-ÿ]+)\*\*", t06)
            if sum(c.isupper() for c in e) >= 2}
    ev06_norm = {norm(e): e for e in ev06}
    tact_text = "\n".join(read(p) for p in tact.glob("*.md")) if tact.exists() else ""
    tact_norm = norm(tact_text)
    ev_tact = set()
    for p in ctx_files:
        for cell in table_first_col_under(read(p), r"v[ée]nements"):
            ev_tact.update(clean_names(cell))
    missing_in_06 = sorted(e for e in ev_tact if norm(e) not in ev06_norm)
    not_reused = sorted(e for e in ev06 if norm(e) not in tact_norm)
    print(f"- {len(ev06)} événements dans 06, {len(ev_tact)} dans les tables tactiques")
    for e in missing_in_06:
        print(f"⚠️ événement tactique absent de 06 : {e} → l'ajouter au 06 (remontée) ou corriger le nom")
        issues += 1
    for e in not_reused:
        print(f"⚠️ événement de 06 non repris dans le tactique : {e}")
        issues += 1
    print()

    # 4. Concepts tactiques dans le glossaire
    print("## 4. Concepts tactiques ↔ langage ubiquitaire (02)")
    g02 = norm(read(strat / "02-ubiquitous-language.md"))
    concepts = set()
    for p in ctx_files:
        t = read(p)
        concepts.update(re.findall(r"^###\s+`?([\wÀ-ÿ]+)`?\s*\(Aggregate Root\)", t, re.M))
        for cell in table_first_col_under(t, r"value objects"):
            concepts.update(clean_names(cell))
    for c in sorted(concepts):
        if norm(c) and norm(c) not in g02:
            print(f"⚠️ « {c} » n'apparaît pas dans 02 (le définir, ou vérifier l'orthographe)")
            issues += 1
    print(f"- {len(concepts)} concepts contrôlés\n")

    # 5. Invariants
    print("## 5. Invariants")
    defined, cited = set(), set()
    for p in tact.glob("*.md") if tact.exists() else []:
        t = read(p)
        cited.update(re.findall(r"INV-\d+", t))
        defined.update(re.findall(r"^\|\s*\**(INV-\d+)", t, re.M))
        defined.update(re.findall(r"^\|\s*\**(INV-\d+)\b.*", t, re.M))
        defined.update(re.findall(r"^\|[^|\n]*?(INV-\d+)", t, re.M))
    for inv in sorted(cited - defined):
        print(f"⚠️ {inv} cité mais jamais défini en tête de ligne de tableau")
        issues += 1
    print(f"- {len(defined)} invariants définis, {len(cited)} cités\n")

    print(f"## Bilan : {issues} point(s) à examiner")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(0)
    main(Path(sys.argv[1]))
