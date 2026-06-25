"""Hello World Container App (FastAPI) — demonstrates env-var pass-through.

The Infra Agents platform reads `infra-agents.yaml` from this repo to learn which env vars
the app needs, then wires them into the Container App:
  - class: config  -> plain value in the container app's env[]
  - class: secret  -> Key Vault secret (set out-of-band) + KV reference in env[]

This app simply reads those env vars and reports them (secrets masked) so you can verify the
values actually flowed through after deployment.
"""
import os

from fastapi import FastAPI

app = FastAPI(title="hello-container")

# config (plain) env vars
GREETING = os.getenv("GREETING", "Hello")
APP_ENV = os.getenv("APP_ENV", "dev")

# secret env vars (in prod these arrive as Key Vault references)
SECRET_MESSAGE = os.getenv("SECRET_MESSAGE", "")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")


def _mask(v: str) -> str:
    return (v[:2] + "***") if v else "(unset)"


@app.get("/")
def root():
    return {"message": f"{GREETING}, World!", "env": APP_ENV}


@app.get("/health")
def health():
    return {"status": "ok", "app": "hello-container"}


@app.get("/env")
def env():
    """Prove env vars were injected — config shown plainly, secrets only masked."""
    return {
        "config": {"GREETING": GREETING, "APP_ENV": APP_ENV},
        "secrets_present": {
            "SECRET_MESSAGE": bool(SECRET_MESSAGE),
            "DB_PASSWORD": bool(DB_PASSWORD),
        },
        "secrets_masked": {
            "SECRET_MESSAGE": _mask(SECRET_MESSAGE),
            "DB_PASSWORD": _mask(DB_PASSWORD),
        },
    }
