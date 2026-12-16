# Containerized Web API with Automated CI/CD

![CI-CD](https://github.com/dev-mohitchauhan/Cloud-Project-1-A-/actions/workflows/deploy.yml/badge.svg)

A small FastAPI web service, packaged in a Docker container, tested automatically with GitHub Actions, and deployed to Render's free tier. Every push to `main` is tested, built and released with no manual steps. If a test fails, nothing is deployed.

**Live demo:** [YOUR-LIVE-URL/health](https://cloud-project-1-a.onrender.com/health)

> The app runs on a free tier and sleeps when idle, so the first request can take up to a minute.

## The problem this solves

Manual deployments are slow and error-prone, code that works on one machine can fail on another, and broken code can reach users when nobody checks it first. This project handles all three:

| Problem | Solution |
|---|---|
| "It works on my machine" | Docker packages the app and its dependencies in one container |
| Broken code reaching users | GitHub Actions runs tests first and blocks the deploy if they fail |
| Slow, manual releases | A deploy hook releases to the cloud automatically after the tests pass |

## Architecture

![Architecture diagram](images/Architecture.png)

**Flow:** push code to GitHub, GitHub Actions runs the tests, Docker builds the image, a deploy hook tells Render to release, and a smoke test checks that the live app responds.

## Tech stack

| Area | Tool |
|---|---|
| API | Python, FastAPI, Uvicorn |
| Testing | pytest |
| Container | Docker |
| CI/CD | GitHub Actions |
| Hosting | Render (free tier) |
| Source control | Git, GitHub |

## API endpoints

| Method | Path | Response |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | `{"status": "ok"}` |

## The pipeline

Defined in `.github/workflows/deploy.yml`, it runs on every push to `main`:

1. **test**: installs dependencies and runs `pytest`.
2. **docker-build**: builds the Docker image. It only runs if the tests pass.
3. **deploy**: calls the Render deploy hook (stored as a GitHub secret), then runs a smoke test against `/health` on the live app. It only runs if the first two jobs pass.

Pull requests run the checks but never deploy.

## Proof it works

**A failing test blocks the deploy.** I broke a test on purpose. The `test` job failed, and `docker-build` and `deploy` were skipped, so the broken code never reached production.

![Failing pipeline](images/pipeline-red.png)

**A passing run deploys automatically.** After fixing the test, all three jobs passed.

![Passing pipeline](images/pipeline-green.png)

**The live service responds.**

![Live health check](images/live-health.png)

**A code change goes live with no manual steps.** I changed the welcome message and pushed. The pipeline released it on its own.

![Live update](images/live-update.png)

## Run it locally

With Docker:

```bash
docker build -t my-web-api .
docker run -p 8000:8000 my-web-api
```

Then open http://localhost:8000/health.

Without Docker:

```bash
pip install -r requirements.txt
python -m pytest -v
uvicorn app.main:app --reload
```

## Project structure

```
my-web-api/
├── app/
│   └── main.py              # FastAPI application
├── tests/
│   └── test_api.py          # pytest tests for the endpoints
├── images/                  # diagram and screenshots used in this README
├── .github/workflows/
│   └── deploy.yml           # CI/CD pipeline
├── Dockerfile               # container recipe
└── requirements.txt         # pinned dependencies
```

## What I learned

- Packaging an app into a container with a Dockerfile
- Writing automated tests and running them in a pipeline
- Building a CI/CD workflow with GitHub Actions
- Storing secrets safely instead of putting them in code
- Deploying a container to a cloud platform and verifying it with a health check