# ---- Base image -------------------------------------------------------------
# Start FROM an existing image: Debian slim + Python 3.12 already installed.
FROM python:3.12-slim

# Copy the `uv` binary out of uv's official image (fast Python package manager).
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# All following commands run inside /app (created if missing).
WORKDIR /app

# ---- Dependencies (separate layer = cached) ---------------------------------
# Copy ONLY the dependency files first. As long as they don't change, Docker
# reuses this cached layer and skips re-installing packages on every rebuild.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project --no-dev

# ---- App code ---------------------------------------------------------------
# Code changes often, so it is copied LAST: editing main.py only rebuilds this layer.
COPY main.py ./

# ---- Runtime config ---------------------------------------------------------
# Put the venv's python first on PATH so `python` uses our installed packages.
ENV PATH="/app/.venv/bin:$PATH"

# Documentation only: says "this app listens on 8000". It does NOT publish the port;
# `docker run -p 8000:8000` (or `ports:` in compose) does that.
EXPOSE 8000

# Security: don't run as root. Create an unprivileged user and switch to it.
RUN useradd --create-home appuser
USER appuser

# The default command when a container starts from this image.
CMD ["python", "main.py"]