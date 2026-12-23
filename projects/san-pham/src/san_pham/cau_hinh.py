import os

DB = os.environ.get("DB", "postgresql://app@127.0.0.1/app")
REDIS = os.environ.get("REDIS", "redis://127.0.0.1:6379/0")
MODEL_URL, MODEL, NHUNG = os.environ.get("MODEL_URL", "http://127.0.0.1:11434"), os.environ.get("MODEL", "qwen2.5:3b"), os.environ.get("NHUNG", "bge-m3")
CHIEU = int(os.environ.get("CHIEU", "1024"))
KHOA_MODEL = os.environ.get("MODEL_KEY", "ollama")
