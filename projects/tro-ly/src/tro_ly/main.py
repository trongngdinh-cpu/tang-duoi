"""KHOA=lan:abc MODEL_URL=... MODEL=... MODEL_KEY=... uvicorn tro_ly.main:app"""
import datetime
import os
from functools import partial

import httpx

from .api import CauHinh, tao
from .kho import Kho
from .model import goi

client = httpx.AsyncClient(base_url=os.environ.get("MODEL_URL", "http://127.0.0.1:11434"), timeout=httpx.Timeout(10, read=120),
                           headers={"x-api-key": os.environ.get("MODEL_KEY", "ollama"), "anthropic-version": "2023-06-01"})
khoa = {k: ten for ten, k in (x.split(":", 1) for x in os.environ.get("KHOA", "ban:thu").split(","))}
app = tao(CauHinh(khoa=khoa), Kho(os.environ.get("KHO", "tro-ly.db")), partial(goi, client, os.environ.get("MODEL", "qwen2.5:3b")), lambda: datetime.date.today().isoformat())
