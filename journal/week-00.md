# Week 00 — Python setup and first Claude API call

## Day 1 — Dec 21, 2026

### What I built
- Installed uv 0.14 and Python 3.12; created the `week-00` project (uv made a package-style `src/` layout)
- `practice.py`: variables, if/else, a function with a default value, lists, dicts
- Three functions: `is_senior`, `total_hours` (with a for loop), `skill_report`

### Lessons learned
1. **Python doesn't enforce type hints when the code runs.** `monthly_income` is annotated `-> float` but returned `6000` (an int) because I passed ints. C# would refuse to compile; in Python, mypy has to catch it.
2. **A refactor must not change behaviour.** Swapping `years >= 5 and is_active` for `is_senior(years)` dropped the `is_active` check. Correct: `is_senior(years) and is_active`.
3. **A typo silently creates a new variable.** `Yeas = 33` made a new variable; `years` stayed 32 and the `if` used the wrong value. Ruff flags unused variables.
4. **Requirements bug vs code bug.** `is_senior` ran fine but used `>= 32` instead of `>= 5`. Working code isn't correct code until it matches the requirement.

### C# vs Python — what surprised me
| C# habit | Python way | Why |
|---|---|---|
| `total = 0;` | `total = 0` | No semicolons |
| `SkillExp`, `Skill_exp` | `skill_exp` | snake_case for variables and functions |
| `if (x) return true; else return false;` | `return x >= 5` | The comparison already gives a bool |
| `{ }` blocks | 4-space indentation | Indentation is the block |
| `skills[^1]` | `skills[-1]` | Negative index counts from the end |
| `skills[1..3]` | `skills[1:3]` | Slice stops before the end index |

### Mistakes / bugs and how I fixed them
- `print(f"{lang}: {rates}")` printed the whole dict → changed to `{rate}`
- 3-space indentation → 4 spaces
- `uv run main.py` failed: no `main.py` in the package layout → created `practice.py`
- Installer error "uv.exe is being used by another process" → uv was already installed (`uv --version`)
- Hardlink warning (project on E:, cache on C:) → `setx UV_LINK_MODE copy`

### Open questions
-

## Day 2 — Dec 22, 2026
(files, JSON, API key, .env)

## Day 3 — Dec 23, 2026
(`ask` CLI)

## Hours: planned 12 / actual __
