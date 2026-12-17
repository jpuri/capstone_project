import os, sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

os.environ["USE_FAKE"] = "false"
os.environ.setdefault("OPENAI_API_KEY", "test-key-not-used-network-is-mocked")
