"""Check that your laptop is ready for the labs.

Run from the repo root with your virtual environment active:
    python check_setup.py            # full check, including one tiny call per configured key
    python check_setup.py --offline  # skip the network calls

Every line should say OK. Keys are never printed.
"""
import argparse
import importlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
results = []


def report(ok: bool, label: str, hint: str = ""):
    results.append(ok)
    status = "OK  " if ok else "FAIL"
    print(f"[{status}] {label}" + ("" if ok or not hint else f"\n        -> {hint}"))


def warn(label: str, hint: str):
    print(f"[SKIP] {label}\n        -> {hint}")


def check_python():
    v = sys.version_info
    report(v >= (3, 11), f"Python {v.major}.{v.minor}.{v.micro}", "Install Python 3.11 or 3.12 and recreate the virtual environment.")
    in_venv = sys.prefix != getattr(sys, "base_prefix", sys.prefix)
    report(in_venv, "Running inside a virtual environment", "Activate it: source .venv/bin/activate (Windows: .venv\\Scripts\\activate)")


def check_packages():
    wanted = {"google.adk": "2.15.1", "litellm": None, "pydantic": None, "dotenv": None, "dukkan": None}
    for mod, version in wanted.items():
        try:
            m = importlib.import_module(mod)
            if version:
                got = getattr(m, "__version__", "?")
                report(got == version, f"{mod} {got}", f"Expected {version}. Run: pip install -r requirements.txt")
            else:
                report(True, f"{mod} installed")
        except Exception:
            report(False, f"{mod} installed", "Run: pip install -r requirements.txt")
    report(shutil.which("adk") is not None, "adk command available", "The virtual environment is not active, or ADK is not installed.")


def check_env_file():
    env = ROOT / ".env"
    report(env.is_file(), ".env file exists", "Copy .env.example to .env (Windows: copy .env.example .env).")
    if (ROOT / ".env.txt").exists():
        report(False, "No .env.txt file", "Windows saved the file as .env.txt. Rename it to .env.")
    try:
        tracked = subprocess.run(["git", "ls-files", ".env"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        report(tracked == "", ".env is not tracked by Git", "Run: git rm --cached .env, then rotate every key in it.")
    except FileNotFoundError:
        report(False, "Git installed", "Install Git from git-scm.com.")


def check_data():
    report((ROOT / "data" / "orders.db").is_file(), "Store database data/orders.db", "Run: python scripts/build_orders_db.py")
    report((ROOT / "data" / "messages.jsonl").is_file(), "Customer messages data/messages.jsonl", "Run: python scripts/build_messages.py")


def ping_gemini():
    from google import genai

    client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
    model = os.getenv("DUKKAN_MODEL", "gemini-flash-latest")
    if not model.startswith("gemini"):
        model = "gemini-flash-latest"
    client.models.generate_content(model=model, contents="Reply with OK.")


def ping_litellm(model: str):
    import litellm

    litellm.completion(model=model, messages=[{"role": "user", "content": "Reply with OK."}], max_tokens=5)


def check_keys(offline: bool):
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")
    keys = {
        "GOOGLE_API_KEY": ("Gemini (Google AI Studio)", ping_gemini),
        "GROQ_API_KEY": ("Groq", lambda: ping_litellm("groq/openai/gpt-oss-20b")),
        "OPENROUTER_API_KEY": ("OpenRouter", None),
    }
    for var, (label, ping) in keys.items():
        value = os.getenv(var, "").strip()
        if not value:
            report(False, f"{label} key set ({var})", f"Add your key to .env after {var}=")
            continue
        if value != value.strip('"\'') or " " in value:
            report(False, f"{label} key format", "Remove quotes and spaces around the key in .env.")
            continue
        if offline or ping is None:
            report(True, f"{label} key set ({var})")
            continue
        try:
            ping()
            report(True, f"{label} key works")
        except Exception as e:  # noqa: BLE001
            msg = str(e).splitlines()[0][:120]
            report(False, f"{label} key works", f"Call failed: {msg}. Check the key, or your network.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true", help="Skip calls to the model providers.")
    args = ap.parse_args()
    print("Checking your setup for the NTI Agentic AI Developer Program\n")
    check_python()
    check_packages()
    check_env_file()
    check_data()
    check_keys(args.offline)
    failed = results.count(False)
    print(f"\n{len(results) - failed}/{len(results)} checks passed.")
    if failed:
        print("Fix the FAIL lines above and run this again. Stuck after 10 minutes? Ask a lab assistant.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
