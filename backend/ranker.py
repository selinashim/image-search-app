from concurrent.futures import ThreadPoolExecutor
from io import BytesIO

import httpx
import numpy as np
from fastembed import ImageEmbedding, TextEmbedding
from PIL import Image

_models = {}


def _get_models():
    if not _models:
        _models["text"] = TextEmbedding("Qdrant/clip-ViT-B-32-text")
        _models["image"] = ImageEmbedding("Qdrant/clip-ViT-B-32-vision")
    return _models["text"], _models["image"]

_cache: dict[str, np.ndarray] = {}


def _normalize(v: np.ndarray) -> np.ndarray:
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def _download(url: str):
    try:
        r = httpx.get(url, timeout=10)
        r.raise_for_status()
        return Image.open(BytesIO(r.content)).convert("RGB")
    except Exception:
        return None


def rerank(query: str, items: list[dict]) -> list[dict]:
    text_model, image_model = _get_models()
    need = [it for it in items if it["id"] not in _cache and it.get("thumbnail")]
    with ThreadPoolExecutor(max_workers=8) as pool:
        images = list(pool.map(lambda it: _download(it["thumbnail"]), need))
    ok = [(it, img) for it, img in zip(need, images) if img is not None]
    if ok:
        vecs = np.array(list(image_model.embed([img for _, img in ok])))
        for (it, _), v in zip(ok, _normalize(vecs)):
            _cache[it["id"]] = v

    q = _normalize(np.array(list(text_model.embed([query]))[0]))
    scored = []
    for it in items:
        v = _cache.get(it["id"])
        if v is not None:
            scored.append({**it, "score": round(float(v @ q), 4)})
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored