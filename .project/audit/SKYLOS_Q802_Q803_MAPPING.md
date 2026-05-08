# Skylos Q802/Q803 — Empirical Mapping

Cartographie empirique du déclenchement des règles `SKY-Q802` (high distance from main sequence) et `SKY-Q803` (Zone of Pain / Zone of Uselessness) selon la forme du module et son couplage. Sert de support à l'argumentaire des issues / PR upstream sur [`duriantaco/skylos`](https://github.com/duriantaco/skylos).

## Méthodologie

- **Skylos version** : `4.12.0` (release du 2026-05-07).
- **Code source observé** : `skylos/architecture.py` — fonctions `analyze_architecture` (ligne 440 pour la garde d'émission), `_filter_contextual_findings` (lignes 565+ pour les exemptions contextuelles).
- **Fixtures** : `~/lab/test_skylos_Q802-3/0{1..7}-*/`.
- **Commande d'audit** : `uv run skylos ~/lab/test_skylos_Q802-3/<fixture> --all --no-upload --json`.
- **Configuration** : un `pyproject.toml` neutre à la racine du dossier (`[tool.skylos] ignore = []`) couvre les 7 fixtures. Le pyproject de l'utilisateur (au-dessus dans l'arborescence) ne doit pas contenir d'`ignore` qui filtrerait Q802/Q803, sinon les findings sont silencieusement masqués.

---

## Empirical mapping table

| Fixture | Module | Ca | Ce | A | I | D | Zone | Q802 | Q803 | Q802/3 Finding | Overall |
|---|---|---:|---:|---:|---:|---:|---|:---|:---|:---|:---|
| **01 — Mono-module** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `core` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| **02 — Public + private helper** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `core (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `_helper` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | 🚫 raised | 🚫 FP #311 (underscore gap) | 🚫 FP #311 |
| **03 — Public vs private (A/B)** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `core (include _helper)` | 0 | 2 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `_helper` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | 🚫 raised | 🚫 FP #311 (underscore gap) | 🚫 FP #311 |
| | `modules/module1 (no include)` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ raised | ✅ raised | ✅ public expected (legit pain) | ✅ coherent |
| **04 — Multi-module realistic** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `modules/__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `core (include _helper)` | 0 | 4 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module3 (include _helper)` | 1 | 1 | 0.0 | 0.5 | 0.5 | ✅ off_main | ✅ no finding | ✅ no finding | ✅ out of scope (off_main) | ✅ coherent |
| | `_helper` | 2 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | 🚫 raised | 🚫 FP #311 (underscore gap) | 🚫 FP #311 |
| | `modules/module1 (no include)` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ raised | ✅ raised | ✅ public expected (legit pain) | ✅ coherent |
| | `modules/module2 (no include)` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ raised | ✅ raised | ✅ public expected (legit pain) | ✅ coherent |
| **05 — Partial helper sharing (2/3)** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `_helper` | 2 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | 🚫 raised | 🚫 FP #311 (underscore gap) | 🚫 FP #311 |
| | `modules/module1 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module2 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module3 (no include)` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| **06 — Ideal: shared helper (3/3)** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `_helper` | 3 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | 🚫 raised | 🚫 FP #311 (Ca=3 exceeds proposed limit) | 🚫 FP #311 |
| | `modules/module1 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module2 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module3 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| **07 — Abstract orphan (uselessness)** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `modules/__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | 🚫 pain | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ legit skip (Ca+Ce=0) | 🚫 no Q802/Q803 = no real pain |
| | `core (no include)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `_helper` (orphan Protocol) | 0 | 1 | 1.0 | 1.0 | 1.0 | ✅ uselessness | ✅ no finding (exempted) | 🚫 raised | 🚫 FP #311 (uselessness, symmetric gap) | 🚫 FP #311 (uselessness) |
| | `modules/module1 (no include)` | 2 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ raised | ✅ raised | ✅ public expected (legit pain) | ✅ coherent |

---

## Legend

### Path convention

- `__init__` — root package marker.
- `core` — entrypoint at the package root (CLI dispatcher, top public API).
- `modules/__init__` — sub-package marker for the business modules folder.
- `_helper` — private helper (or abstract Protocol) at the package root.
- `modules/moduleN (include _helper)` — business module that imports `_helper`.
- `modules/moduleN (no include)` — business module that does **not** import `_helper`.

### Évaluation (jugement de cohérence Skylos)

- **✅** — résultat conforme à l'intention de la métrique.
- **🚫** — résultat problématique (FP ou classification douteuse). Unique icône d'alerte.

### État technique (factuel)

- **no finding (skipped)** — émission court-circuitée par la garde `Ca + Ce > 0` (`architecture.py:440`).
- **no finding (exempted)** — finding émis puis supprimé par `_filter_contextual_findings` (PR #301 underscore exemption pour Q802).
- **no finding** (sans suffixe) — zone hors scope (`main_seq` / `off_main`).
- **raised** — finding émis et conservé.
- **pain** / **uselessness** / **main_seq** / **off_main** — zone calculée par Skylos.

### Comment vocabulary for the last two columns

- **legit skip (Ca+Ce=0)** — strictly isolated module: the `Ca + Ce > 0` guard legitimately short-circuits emission.
- **out of scope (main_seq / off_main)** — module is neither in `pain` nor `uselessness`; Q802/Q803 don't target it.
- **public expected (legit pain)** — module without `_` prefix, `Ca = 1`, `Ce = 0`: legitimate pain per Skylos semantics, finding expected by Python convention (public API signaled by the absence of underscore).
- **coherent** — zone and finding aligned, no tension.
- **no Q802/Q803 = no real pain** — module classified `pain` while `Ca = Ce = 0`. Skylos itself silences both Q802 and Q803 here (the `Ca + Ce > 0` guard at `architecture.py:440`), which is a tacit admission that the module isn't actually painful — yet the zone label keeps saying so. Defect analogous to the one fixed by PR #308 (`healthy → off_main_sequence`). Applies to empty `__init__` markers as well as orphan business modules.
- **FP #311 (underscore gap)** — `Q803 raised` on `_helper` while `Q802` exempts the pattern: asymmetry raised by issue #311.
- **FP #311 (uselessness, symmetric gap)** — confirms the asymmetry is not limited to `pain`. To be amended in the issue comment.
- **FP #311 (Ca=3 exceeds proposed limit)** — fixture 06 exceeds the `private_helper_ca_limit = 2` proposed in #311, so the proposed exemption wouldn't catch this FP. Calibration argument.

### Compteurs

- **Q802/3 Finding** — 25 ✅ / 6 🚫.
- **Overall Verdict** — 14 ✅ / 17 🚫.

---

## Lecture transverse

### Deux familles d'incohérence indépendantes

1. **🚫 raised sur `_helper`** — 6 occurrences (fixtures 02, 03, 04, 05, 06, 07). Toutes les lignes `_helper` reçoivent un `Q803 raised` que `Q802` exempte déjà via le filtre underscore (PR #301). Pattern stable sur `Ca ∈ {1, 2, 3}`. Sujet de l'**[issue #311](https://github.com/duriantaco/skylos/issues/311)**.
2. **🚫 pain sur modules isolés** — 11 occurrences (`__init__` vides + `core` orphelin de 01-mono + `modules/module3 (no include)` de 05). Modules avec `Ca = Ce = 0` mécaniquement classifiés `zone_of_pain` par `I = 0/0` conventionnellement à `0`, alors qu'aucune des conditions sémantiques de Martin's Zone of Pain n'est remplie. Sœur potentielle de **[PR #308](https://github.com/duriantaco/skylos/pull/308)** (`healthy → off_main_sequence` rename pour défaut analogue).

### Corrélation `(include _helper)` ↔ santé

- **Tous les `(include _helper)`** atterrissent en `main_seq` ou `off_main` : consommer un helper donne `Ce > 0`, donc instabilité saine. Aucun finding émis.
- **Les `(no include)` orphelins** (Ca = Ce = 0) tombent en `🚫 pain` mécanique.
- **Les `(no include)` avec fan-in** (modules métier publics) sont en `pain` légitime et déclenchent Q802/Q803 attendus.

### Symétrie Q802 / Q803

| Zone visée | Exempté underscore (Q802) | Exempté underscore (Q803) |
|---|:---:|:---:|
| `pain` | ✅ (PR #301) | ❌ — gap soulevé par #311 |
| `uselessness` | ✅ (PR #301, même filtre) | ❌ — gap confirmé par fixture 07 |

La proposition initiale de l'issue #311 ne mentionne que `pain`. La fixture 07 montre que le défaut affecte aussi `uselessness` — à amender en commentaire pour étendre l'exemption à `zone in {pain, uselessness}`.

### Tension du seuil `private_helper_ca_limit`

La fixture 06 (helper bien partagé, `Ca = 3`) **dépasserait** le seuil `Ca ≤ 2` proposé dans #311 → l'exemption ne s'appliquerait pas et le FP persisterait. Deux lectures possibles :

- **Stricte** : un helper avec 3 dépendants ripple vraiment, finding légitime.
- **Souple** : un helper privé reste borné au package, `Ca` n'est pas une bonne métrique pour décider d'exempter.

Argument à apporter en commentaire de l'issue.

---

## Liens utiles

- **Issue #311** — [Q803: false positive on private helper modules (asymmetric with Q802 exemption)](https://github.com/duriantaco/skylos/issues/311)
- **Issue #312** — [v4.12 audit on Q802/Q803: two residual defects](https://github.com/duriantaco/skylos/issues/312) — report parapluie chapeautant #311 + le défaut de classification
- **PR #301** — [fix(architecture): suppress cli entrypoint false positives](https://github.com/duriantaco/skylos/pull/301) (release 4.11.1) — introduit l'exemption underscore Q802
- **PR #307** — [fix(architecture): suppress library re-export false positives](https://github.com/duriantaco/skylos/pull/307) (release 4.12.0) — exemption Q802/Q803 sur re-exports `__init__.py`
- **PR #308** — [fix(architecture): rename misleading healthy zone fallback](https://github.com/duriantaco/skylos/pull/308) — précédent pour le défaut de classification
