# 04. CLIP Semantic Re-Ranking with FastEmbed

## Overview
Added optional CLIP-based semantic re-ranking (`mode=ai`) to `/search` using `fastembed` (`clip-ViT-B-32-text` and `clip-ViT-B-32-vision`), cosine similarity via L2-normalized embeddings, and a UI toggle in the frontend.

## What Was Done
1. **Explained Vector & Cosine Similarity Principle**:
   - Converted text queries and candidate thumbnails into 512-dimensional vectors, normalized them to unit length so `v @ q` equals cosine similarity, and re-ordered Openverse candidates by similarity score.
2. **Installed Dependencies & Tested CLIP Embedding**:
   - Installed `fastembed`, `pillow`, and `numpy`, updated `backend/requirements.txt`, and verified 512-dimension embedding output with `backend/clip_test.py`.
3. **Implemented `backend/ranker.py` and Updated `/search`**:
   - Downloaded thumbnails concurrently (`ThreadPoolExecutor`), cached normalized image vectors by item `id`, scored candidates against the query embedding, and returned the top 20 items when `mode=ai` (fetching 40 candidates from Openverse).
   - Used `fastembed` rather than a full heavy PyTorch setup to keep local installation and inference lightweight on the machine.
4. **Added Frontend Toggle & Comparison Artifacts**:
   - Added an `AI ranking (CLIP)` checkbox and `"Ranking with AI..."` status message in `frontend/index.html` and `frontend/app.js`.
   - Captured before/after screenshots with AI ranking off vs. on:
     - Before (AI off): ![AI ranking off](screenshots/ai-off.png)
     - After (AI on): ![AI ranking on](screenshots/ai-on.png)

## Verification & Output
- Confirmed `python backend/clip_test.py` outputs vector length `512` and unit-length norm.
- Confirmed `http://127.0.0.1:8000/search?q=red car at night&mode=ai` returns items with `score` values.
- Compared search results for `a dog running on the beach` in the browser with `AI ranking (CLIP)` unchecked vs. checked.