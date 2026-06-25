# Hello World — Container App (FastAPI) with env-var pass-through

A minimal FastAPI app (ingress port **8000**, matching the real `app-reservation-validation`
API) that reads env vars and reports them so you can verify the platform wired them in.

Endpoints:
- `GET /` → `{"message":"Hello, World!","env":"prod"}`
- `GET /health` → `{"status":"ok"}`
- `GET /env` → shows config values + whether secrets were injected (masked)

## What the platform does with this repo

1. **Repo created** by the platform (idempotent — if it already exists, the run logs
   *"repo already exists — reusing"* and continues).
2. **Developer push** → the platform reads **`infra-agents.yaml`** and builds the env-variable
   request from it (config vs secret).
3. **Wire variables** → config values go into the app's `env[]`; secret names are seeded into
   `kv-platformgen-dev-wus` and referenced (values set out-of-band, never in the repo).
4. **Deploy** → the Container App runs with those env vars; hit `/env` to confirm.

## Run locally

```bash
cd samples/hello-container
python -m venv .venv && . .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env            # optional; or export the vars
uvicorn app.main:app --port 8000 --env-file .env
curl localhost:8000/            # Hello, World!
curl localhost:8000/env         # shows config + masked secrets
```

## Run as a container

```bash
docker build -t hello-container .
docker run -p 8000:8000 -e GREETING=Hi -e SECRET_MESSAGE=shh hello-container
curl localhost:8000/env
```

## Add it to the platform repo

```bash
cd samples/hello-container
git init && git add . && git commit -m "hello container + infra-agents.yaml"
git branch -M dev
git remote add origin https://github.com/MeenaPandian-CR/app-test-sandbox.git
git push -u origin dev
```

Then in the Infra Agents UI: Dev Handoff → **Simulate developer push** → the env-variable table
will be populated from your `infra-agents.yaml` → **Wire variables & state** seeds the secrets.

> Edit `infra-agents.yaml` to add/remove env vars — that's the contract the platform reads.
