# AgentShield — build progress (SLAY HACKS 2026)

- [x] index.html — single-file app (inline CSS+JS, dark/light, 5 presets incl. 3 required + well-guarded + blank, dynamic tool editor with permission + approval gate, deterministic rule engine ~20 rules, 0–100 score + grade, findings grouped Critical/High/Medium/Low with evidence + concrete fix, blast-radius panel, one-click hardened prompt with unsafe-sentence removal, copy/download/apply-&-re-audit, JSON report export). Works from file:// (no external deps).
- [x] JS syntax verified: `node --check` on extracted script = OK.
- [x] Rule engine tested in Node against all presets:
  - shopping: score 0 (F), 10 findings (2 Critical: payment-no-gate, injection-surface)
  - coding: score 0 (F), 14 findings (3 Critical: exfil-chain, injection-surface, shell-tool)
  - support: score 24 (F), 9 findings (1 Critical: exfil-chain)
  - hardened (well-guarded preset): score 97 (A), 1 Low finding
  - blank: score 54 (D), blast radius 0/Small (no tools)
  - Hardened-prompt re-audit (Apply & re-audit flow): shopping 0 → 97, coding 0 → 75 (exfil-chain correctly remains — prompt text cannot fix a tool-architecture risk), support 24 → 79.
  - Secret-in-prompt case correctly flagged Critical (secret-in-prompt).
- [x] README.md + LICENSE (MIT)
- [x] SUBMISSION.md (Devpost draft — title, tagline, full About sections, built-with, try-it steps)
- [x] Screenshots (5 PNG in screenshots/, captured with Playwright-core + Chromium headless; gauge 97 confirmed in-browser after Apply flow)
- [x] Demo video (demo.mp4) — 95.9s, 1920×1080, H.264+AAC, 3.9 MB. edge-tts host unreachable from VM (connection timeout ×2), so narration uses offline Piper TTS (en_US-lessac-medium) with burned-in captions; decode-verified with ffmpeg, frame-checked visually.
- [x] git init + first commit (local only — parent pushes to GitHub kocredaka)
