from __future__ import annotations
import os
from dotenv import load_dotenv  # <-- import the function

load_dotenv()  # <-- call it

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

ARTIFACTS_DIR = os.getenv("ARTIFACTS_DIR", "artifacts")
AUDIT_DIR = os.getenv("AUDIT_DIR", "audit_packages")

os.makedirs(ARTIFACTS_DIR, exist_ok=True)
os.makedirs(AUDIT_DIR, exist_ok=True)
