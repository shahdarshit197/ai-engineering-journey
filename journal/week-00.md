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

## Day 2 — Dec 21, 2026 (done same day as Day 1)

### What I built
- `files_practice.py`: read JSON config, write/append/read text files with `pathlib`
- Three functions: `load_config`, `count_words`, `save_settings`
- Claude API key created; stored in `.env`; `check_key.py` confirms it loads without printing it
- Installed `anthropic` and `python-dotenv` with `uv add`

### Lessons learned
1. **Catch an exception only where you can handle it.** My first `load_config` caught `FileNotFoundError` and returned a fake value; `count_words` returned `0` for a missing file. The caller can't tell "missing" from "empty". Helpers let the error go up; the top-level code decides what to do.
2. **`{value}` is a set, not a dict.** `return {f"Handled: {exc}"}` returned a set while the function promised `dict`. A dict needs `key: value`.
3. **OS environment variables override `.env`.** `load_dotenv()` doesn't replace a variable that already exists. An old 17-character `ANTHROPIC_API_KEY` set in Windows hid my real 106-character key. Fixed by removing it: `[Environment]::SetEnvironmentVariable("ANTHROPIC_API_KEY", $null, "User")` and restarting terminals. Same idea as an environment variable silently overriding `appsettings.json`.
4. **Type hints should match how a function is called.** Passing a `Path` to `path: str` runs but mypy flags it → `path: str | Path`.
5. **Secrets order matters:** add `.env` to `.gitignore` *before* creating `.env`, then confirm with `git status`.

### C# vs Python — what surprised me
| C# | Python |
|---|---|
| `File.ReadAllText(p)` | `Path(p).read_text(encoding="utf-8")` |
| `File.WriteAllText(p, s)` | `Path(p).write_text(s, encoding="utf-8")` |
| `File.AppendAllText(p, s)` | `with Path(p).open("a", encoding="utf-8") as f: f.write(s)` |
| `JsonSerializer.Deserialize` | `json.loads(text)` |
| `JsonSerializer.Serialize(x, indented)` | `json.dumps(x, indent=2)` |
| `dotnet add package X` | `uv add x` |
| user secrets | `.env` + `python-dotenv` |

### Mistakes / bugs and how I fixed them
- Swallowed exceptions in helpers → removed the try/except, let errors go up
- Returned a set instead of a dict → removed the fake return entirely
- Key length 17 instead of ~106 → stale Windows environment variable, removed it
- "learning pathlib" repeated in notes.txt → `"a"` mode appends on every run (use `"w"` to overwrite)

## Day 3 — Dec 22, 2026
(`ask` CLI)

## Hours: planned 12 / actual __
