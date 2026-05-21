"""
app.py — gdwpublic dependency mirror stub.

Imports every library from the itsv5 private monorepo so Dependabot can
surface CVEs against the full library surface on a public repo.
No business logic lives here.
"""
# noqa: F401 — imports are intentional (Dependabot surface)
import fastapi                          # REST API framework
import httpx                            # Async HTTP client
import sqlmodel                         # ORM / SQL layer
import pydantic_settings                # Config management
import psycopg2                         # PostgreSQL driver (sync)
import psycopg                          # PostgreSQL driver (async)
import polars                           # DataFrame analytics
import xmltodict                        # XML parsing
import itsdangerous                     # Cookie / token signing
import argon2                           # Argon2 password hashing
import google.auth                      # GCP authentication
import google.cloud.secretmanager       # Secret Manager client
import streamlit_cookies_controller     # Streamlit cookie helper
import streamlit as st                  # UI framework

st.set_page_config(
    page_title="gdwpublic · dependency mirror",
    page_icon="📦",
    layout="centered",
)

st.title("📦 gdwpublic")
st.caption(
    "Public dependency mirror. Dependabot scans this repo to surface "
    "CVEs across the full itsv5 library stack."
)
st.info(
    "There is no deployable application here. "
    "All imports are intentional — they exist solely to give Dependabot "
    "a public surface to scan.",
    icon="ℹ️",
)

st.markdown("### Libraries tracked")
st.table(
    {
        "Package": [
            "fastapi", "httpx", "sqlmodel", "pydantic-settings",
            "psycopg2-binary", "psycopg[binary]", "polars", "xmltodict",
            "itsdangerous", "argon2-cffi",
            "google-auth", "google-cloud-secret-manager",
            "streamlit-cookies-controller", "streamlit",
        ],
        "Import": [
            "fastapi", "httpx", "sqlmodel", "pydantic_settings",
            "psycopg2", "psycopg", "polars", "xmltodict",
            "itsdangerous", "argon2",
            "google.auth", "google.cloud.secretmanager",
            "streamlit_cookies_controller", "streamlit",
        ],
        "Role": [
            "REST API framework", "Async HTTP client", "ORM / SQL layer", "Config management",
            "PostgreSQL driver (sync)", "PostgreSQL driver (async)", "DataFrame analytics", "XML parsing",
            "Cookie / token signing", "Password hashing",
            "GCP authentication", "Secret management",
            "Cookie helper", "UI framework",
        ],
    }
)
