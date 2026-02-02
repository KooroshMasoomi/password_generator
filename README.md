# 🔐 password_generator – Secure & Modular Password Generator

**password_generator** is a secure and flexible Python-based password generator that can be used both as a
**command-line interface (CLI)** tool and as an **importable module** in other projects.

In the new version, the password generation logic is separated from the CLI execution, making the core
function reusable and easier to maintain.

---

## 📂 Project Structure

```
.
├── passgen.py
├── generation.log
```

### Files
- **passgen.py**
  - Standalone `password_generator` function
  - CLI logic implemented with `argparse`
- **generation.log**
  - Log file for password generation events (if logging is enabled)

---

## ⚙️ Features

- Cryptographically secure password generation using `secrets`
- Supports:
  - Uppercase letters (A–Z)
  - Lowercase letters (a–z)
  - Digits (0–9)
  - Symbols (punctuation)
- Ability to disable any character group using `--no-*` flags
- Customizable password length
- Usable as a CLI tool or an importable module
- Optional logging of generation settings

---

## 📦 Requirements

- Python 3.7+
- No external dependencies (standard library only)

---

## 🚀 Command-Line Usage

```bash
python passgen.py [OPTIONS]
```

### Examples

```bash
python passgen.py
```

```bash
python passgen.py --length 16
```

```bash
python passgen.py --no-symbol --no-digit
```

```bash
python passgen.py --help
```

---

## 🏷 Available Flags

| Flag | Description |
|------|------------|
| `--length` | Password length (default: 8) |
| `--no-uppercase` | Exclude uppercase letters |
| `--no-lowercase` | Exclude lowercase letters |
| `--no-digit` | Exclude digits |
| `--no-symbol` | Exclude symbols |

If no `--no-*` flags are provided, all character types are enabled by default.

---

## 🧩 Using as a Module

```python
from passgen import password_generator

password = password_generator(
    length=12,
    disable_flags=["no_digit", "no_symbol"]
)

print(password)
```

### Function Signature

```python
password_generator(length: int, disable_flags: list) -> str
```

---

## 🛡 Security Notes

- Uses `secrets.choice` for cryptographically secure randomness
- Suitable for passwords, API keys, and secure tokens
- Preferred over `random` for security-sensitive use cases

---

## 📝 Logging

When enabled:

```python
ENABLE_LOGGING = True
```

The following data is written to `generation.log`:

- Timestamp
- Password length
- Used flags

Example:

```
2026-02-03T14:21:10 INFO: length: 12, no_symbol, no_digit
```

The generated password itself is **not** logged.

---

## 🔍 How It Works

1. Parses CLI arguments
2. Extracts disabled flags
3. Builds the character pool
4. Generates the password using `secrets`
5. Logs execution details (optional)

---

## ✅ Summary

The new `password_generator` design is modular, secure, reusable, and suitable for
integration into larger Python projects.
