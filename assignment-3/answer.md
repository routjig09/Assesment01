# Assignment 3

Project: DESIQO AI engine
source: https://github.com/routjig09/DESIQO-AI
team project; my part is the Python AI module

Why it was hard:
1. An LLM supervisor picks each next step, so Python guards stop it skipping steps or revising endlessly.
2. Posters combine AI images with text, so the code checks contrast, overlap and clipping before human review.
3. Publishing must be safe: only approved content is scheduled, and idempotency keys prevent duplicate scheduling.