# Skylos Q802/Q803 — Post-fix Verification (4.12.1)

Vérification empirique de la résolution des deux défauts identifiés dans [`SKYLOS_Q802_Q803_MAPPING.md`](./SKYLOS_Q802_Q803_MAPPING.md) à la suite de la sortie de Skylos `4.12.1`. Les 7 fixtures sont rejouées à l'identique sur le nouveau binaire ; ce document confirme la disparition des FPs et la nouvelle classification des modules isolés.

## Méthodologie

- **Skylos version** : `4.12.1` (release du 2026-05-08), succède à `4.12.0` (2026-05-07).
- **Fixtures** : `~/lab/test_skylos_Q802-3/0{1..7}-*/` réalignées sur la convention `core` / `_helper` / `modules/moduleN`.
- **Commande d'audit** : `uv run skylos ~/lab/test_skylos_Q802-3/<fixture> --all --no-upload --json`.
- **Configuration** : `pyproject.toml` neutre à la racine (`[tool.skylos] ignore = []`) ; aucun filtre amont susceptible de masquer Q802/Q803.

---

## Empirical mapping table (post-fix 4.12.1)

| Fixture | Module | Ca | Ce | A | I | D | Zone | Q802 | Q803 | Q802/3 Finding | Overall |
|---|---|---:|---:|---:|---:|---:|---|:---|:---|:---|:---|
| **01 — Mono-module** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `core` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| **02 — Public + private helper** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `core (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `_helper` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | ✅ no finding (exempted) | ✅ both Q802/Q803 exempted (underscore) | ✅ coherent |
| **03 — Public vs private (A/B)** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `core (include _helper)` | 0 | 2 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `_helper` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | ✅ no finding (exempted) | ✅ both Q802/Q803 exempted (underscore) | ✅ coherent |
| | `modules/module1 (no include)` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ raised | ✅ raised | ✅ public expected (legit pain) | ✅ coherent |
| **04 — Multi-module realistic** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `modules/__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `core (include _helper)` | 0 | 4 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module3 (include _helper)` | 1 | 1 | 0.0 | 0.5 | 0.5 | ✅ off_main | ✅ no finding | ✅ no finding | ✅ out of scope (off_main) | ✅ coherent |
| | `_helper` | 2 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | ✅ no finding (exempted) | ✅ both Q802/Q803 exempted (underscore) | ✅ coherent |
| | `modules/module1 (no include)` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ raised | ✅ raised | ✅ public expected (legit pain) | ✅ coherent |
| | `modules/module2 (no include)` | 1 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ raised | ✅ raised | ✅ public expected (legit pain) | ✅ coherent |
| **05 — Partial helper sharing (2/3)** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `_helper` | 2 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | ✅ no finding (exempted) | ✅ both Q802/Q803 exempted (underscore) | ✅ coherent |
| | `modules/module1 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module2 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module3 (no include)` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| **06 — Ideal: shared helper (3/3)** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `_helper` | 3 | 0 | 0.0 | 0.0 | 1.0 | ✅ pain | ✅ no finding (exempted) | ✅ no finding (exempted) | ✅ both Q802/Q803 exempted (underscore, no Ca cap) | ✅ coherent |
| | `modules/module1 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module2 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `modules/module3 (include _helper)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| **07 — Abstract orphan (uselessness)** | `__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `modules/__init__` | 0 | 0 | 0.0 | 0.0 | 1.0 | ✅ disconnected | ✅ no finding (skipped) | ✅ no finding (skipped) | ✅ disconnected (Ca+Ce=0) | ✅ coherent |
| | `core (no include)` | 0 | 1 | 0.0 | 1.0 | 0.0 | ✅ main_seq | ✅ no finding | ✅ no finding | ✅ out of scope (main_seq) | ✅ coherent |
| | `_helper` (orphan Protocol) | 0 | 1 | 1.0 | 1.0 | 1.0 | ✅ uselessness | ✅ no finding (exempted) | ✅ no finding (exempted) | ✅ Q803 underscore exemption now covers uselessness | ✅ coherent |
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
- **🚫** — résultat problématique. Plus aucune occurrence en 4.12.1.

### État technique (factuel, 4.12.1)

- **disconnected** — *nouveau libellé 4.12.1*. Modules `Ca = Ce = 0` (anciennement classés `zone_of_pain` par défaut) sont reclassés dans une zone dédiée. Aucune émission Q802/Q803 (court-circuit `Ca + Ce > 0`).
- **no finding (skipped)** — émission court-circuitée par la garde `Ca + Ce > 0` (`architecture.py`).
- **no finding (exempted)** — finding émis puis supprimé par `_filter_contextual_findings`. **L'exemption underscore couvre désormais Q802 ET Q803**, et s'applique aux zones `pain` ET `uselessness` (correctif #311).
- **no finding** (sans suffixe) — zone hors scope (`main_seq` / `off_main`).
- **raised** — finding émis et conservé.
- **pain** / **uselessness** / **main_seq** / **off_main** / **disconnected** — zones calculées par Skylos.

### Comment vocabulary

- **disconnected (Ca+Ce=0)** — module strictement isolé reclassé hors `pain`. Remplace l'ancien comment "no Q802/Q803 = no real pain" qui pointait vers le défaut de classification, désormais corrigé.
- **out of scope (main_seq / off_main)** — module hors zones ciblées par Q802/Q803.
- **public expected (legit pain)** — module sans préfixe `_`, `Ca = 1`, `Ce = 0` : pain légitime, finding attendu (API publique signalée par l'absence d'underscore).
- **both Q802/Q803 exempted (underscore)** — symétrie restaurée : Q802 et Q803 exemptent désormais le pattern underscore. **Aucun plafond `Ca`** observé : la fixture 06 (`Ca = 3`) est aussi exemptée.
- **Q803 underscore exemption now covers uselessness** — extension de l'exemption à `zone_of_uselessness`, validée par la fixture 07.
- **coherent** — zone et finding alignés, aucune tension résiduelle.

### Compteurs

- **Q802/3 Finding** : 31 ✅ / 0 🚫 (4.12.0 : 25 ✅ / 6 🚫).
- **Overall Verdict** : 31 ✅ / 0 🚫 (4.12.0 : 14 ✅ / 17 🚫).

---

## Différentiel 4.12.0 → 4.12.1

### Modules reclassés `pain` → `disconnected` (11)

| Fixture | Module |
|---|---|
| 01 | `__init__`, `core` |
| 02 | `__init__` |
| 03 | `__init__` |
| 04 | `__init__`, `modules/__init__` |
| 05 | `__init__`, `modules/module3 (no include)` |
| 06 | `__init__` |
| 07 | `__init__`, `modules/__init__` |

### Findings Q803 supprimés (6 FPs résolus, issue #311)

| Fixture | Module | Ancienne classification | Nouvelle classification |
|---|---|---|---|
| 02 | `_helper` | 🚫 Q803 raised (FP #311) | ✅ exempted |
| 03 | `_helper` | 🚫 Q803 raised (FP #311) | ✅ exempted |
| 04 | `_helper` | 🚫 Q803 raised (FP #311) | ✅ exempted |
| 05 | `_helper` | 🚫 Q803 raised (FP #311) | ✅ exempted |
| 06 | `_helper` (Ca=3) | 🚫 Q803 raised (FP #311, hors plafond) | ✅ exempted |
| 07 | `_helper` (orphan Protocol) | 🚫 Q803 raised (FP #311, uselessness) | ✅ exempted |

### Findings conservés (cohérents)

| Fixture | Module | Finding |
|---|---|---|
| 03 | `modules/module1` | Q802 + Q803 (legit pain, public) |
| 04 | `modules/module1` | Q802 + Q803 (legit pain, public) |
| 04 | `modules/module2` | Q802 + Q803 (legit pain, public) |
| 07 | `modules/module1` | Q802 + Q803 (legit pain, public) |

---

## Lecture transverse (post-fix)

### Les deux familles de défaut sont closes

1. **Asymétrie Q802/Q803 sur `_helper`** — résolue. L'exemption underscore couvre désormais Q802 *et* Q803, sans plafond `Ca` (fixture 06 confirme), et s'étend à `zone_of_uselessness` (fixture 07 confirme la symétrie).
2. **Mauvaise classification des modules isolés** — résolue par l'introduction de la zone `disconnected`. Les `__init__` vides et les modules orphelins `Ca = Ce = 0` sortent du libellé trompeur `zone_of_pain`.

### Symétrie Q802 / Q803 (post-fix)

| Zone visée | Exempté underscore (Q802) | Exempté underscore (Q803) |
|---|:---:|:---:|
| `pain` | ✅ | ✅ |
| `uselessness` | ✅ | ✅ |

### Tension du seuil `private_helper_ca_limit` — non retenue

La proposition initiale de `private_helper_ca_limit = 2` (#311) n'a pas été conservée : la fixture 06 (`Ca = 3`) bénéficie de l'exemption, ce qui valide l'argument que `Ca` n'est pas une bonne métrique pour décider d'exempter un helper privé. Lecture cohérente avec l'argument "souple" du rapport initial.

### Conséquence pour les issues upstream

- **Issue #311** — peut être close ; le différentiel ci-dessus tient lieu de validation.
- **Issue #312** — défaut de classification addressé (`disconnected`) ; à clore également.
- **Issue de PR analogue à #308** — non nécessaire : 4.12.1 livre le rename.

---

## Liens utiles

- **Mapping initial** — [`SKYLOS_Q802_Q803_MAPPING.md`](./SKYLOS_Q802_Q803_MAPPING.md) (relevé 4.12.0)
- **Issue #311** — [Q803: false positive on private helper modules (asymmetric with Q802 exemption)](https://github.com/duriantaco/skylos/issues/311)
- **Issue #312** — [v4.12 audit on Q802/Q803: two residual defects](https://github.com/duriantaco/skylos/issues/312)
- **PR #301** — [fix(architecture): suppress cli entrypoint false positives](https://github.com/duriantaco/skylos/pull/301)
- **PR #307** — [fix(architecture): suppress library re-export false positives](https://github.com/duriantaco/skylos/pull/307)
- **PR #308** — [fix(architecture): rename misleading healthy zone fallback](https://github.com/duriantaco/skylos/pull/308)
