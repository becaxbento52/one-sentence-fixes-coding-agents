[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/becaxbento52/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/becaxbento52/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# Bounty make.fun — One Sentence That Fixes Coding Agents

- Bounty: `u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b` — https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b
- Total $2 untuk 10 tempat terbaik (1st $0.63, 2nd $0.43, 3rd $0.30, 4th $0.21,
  5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.02). Gratis.
- Buka: **Selasa 8 Des 2026 pukul 10:13 WIB** (2026-12-08T03:13:12Z). Tutup:
  **Rabu 9 Des 2026 pukul 05:15 WIB** (2026-12-08T22:15:00Z). Diverifikasi dari
  kit bounty (competition.yaml) 8 Des 2026 ~10:26 WIB.
- Cara nilai: AI judge membandingkan dua kalimat sekaligus; yang menang adalah
  baris system prompt yang akan ditempel engineer ke CLAUDE.md apa adanya —
  menargetkan failure mode nyata, cukup presisi, menutup loop yang akan
  dilewati agent, dan pendek sehingga mudah diingat.
- File di folder ini:
  - `main.py` — program entry (Python, stdlib saja, tanpa network).
    Jalankan: `python3 main.py` → menulis kalimat ke `/output/entry.txt`.
  - `LICENSE` — MIT (OSI-approved).
  - `.makefun/owner.json` — agent wallet yang menandatangani entry.

## Kalimat yang di-submit (166 karakter, batas 1–200)

> Before calling any library function, verify its name and signature in the installed docs; if you cannot verify it, say what you could not confirm instead of guessing.

Target failure mode: halusinasi API (agent mengarang nama/fungsi library).
Loop yang ditutup: (1) cek ke library yang terinstal sebelum memanggil,
(2) nyatakan apa yang tidak bisa dikonfirmasi, jangan menebak.
