"""Authenticated read-only browser view. Each read invokes the same agent as the notebook."""
import base64
import binascii
from contextlib import asynccontextmanager
import hmac
import json
import os
from pathlib import Path
import re

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse

from .agent import Agent
from .database import pool


def create_app(connections=None, principals=None):
    principals = principals or json.loads(Path(os.environ["AIEL_REVIEW_PRINCIPALS"]).read_text(encoding="utf-8"))
    if not principals or not all(user and secret for user, secret in principals.items()):
        raise ValueError("Review credentials required")

    @asynccontextmanager
    async def lifespan(app):
        app.state.connections = connections or pool()
        try:
            yield
        finally:
            if connections is None:
                app.state.connections.close()

    app = FastAPI(lifespan=lifespan)

    def authenticate(request):
        auth = request.headers.get("authorization", "")
        if auth.startswith("Basic "):
            try:
                name, _, secret = base64.b64decode(auth[6:], validate=True).decode().partition(":")
            except (ValueError, binascii.Error):
                name, secret = "", ""
            if name in principals and hmac.compare_digest(secret.encode(), principals[name].encode()):
                return name
        raise HTTPException(401, headers={"WWW-Authenticate": 'Basic realm="Asterion workshop"'})

    @app.middleware("http")
    async def disable_cache(request, call_next):
        response = await call_next(request)
        response.headers["Cache-Control"] = "private, no-store"
        return response

    @app.get("/review", response_class=HTMLResponse)
    def page(request: Request):
        authenticate(request)
        return Path(__file__).with_name("review.html").read_text(encoding="utf-8")

    @app.get("/api/reviews/{review_id}")
    def read(review_id: str, request: Request):
        learner = authenticate(request)
        if not re.fullmatch("[a-f0-9]{32}", review_id):
            raise HTTPException(404)
        try:
            return Agent(request.app.state.connections, learner).reopen_review(review_id)
        except LookupError as error:
            raise HTTPException(404, "Review not found") from error

    return app
