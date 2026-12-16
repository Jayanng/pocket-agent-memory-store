import os, sys
os.environ.setdefault("MEMORY_DB", "/tmp/memory.db")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app import Handler as handler
