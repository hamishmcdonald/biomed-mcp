"""Line-delimited JSON query embedder used by the api-mcp service.

stdin:  {"id": 1, "text": "..."}
stdout: {"id": 1, "vec": [...]}  (L2-normalised, same model as build_search_index.py)
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

from sentence_transformers import SentenceTransformer  # noqa: E402

model = SentenceTransformer(sys.argv[1] if len(sys.argv) > 1 else "sentence-transformers/all-MiniLM-L6-v2")
sys.stdout.write(json.dumps({"ready": True}) + "\n")
sys.stdout.flush()

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        req = json.loads(line)
        vec = model.encode([req["text"]], normalize_embeddings=True)[0]
        out = {"id": req["id"], "vec": [round(float(x), 6) for x in vec]}
    except Exception as ex:  # keep the sidecar alive on bad input
        out = {"id": req.get("id") if isinstance(req, dict) else None, "error": str(ex)}
    sys.stdout.write(json.dumps(out) + "\n")
    sys.stdout.flush()
