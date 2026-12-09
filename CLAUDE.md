# CLAUDE.md

Context for Claude Code working on LandLens.

## Read first, in this order
1. `GLOSSARY.md`
2. `docs/adr/` (every ADR, newest decisions win)
3. `docs/ARCHITECTURE.md`
4. `docs/DESIGN.md`
5. `docs/MILESTONES.md`

ADRs and ARCHITECTURE win over `docs/PRD.md` if they conflict.

## What this is
A land-cover classification demo: fine-tune a pretrained ResNet-18 on EuroSAT in PyTorch, serve it as a Gradio demo on Hugging Face Spaces. Portfolio piece for a DOST-ASTI AI engineer application. Hard deadline 15 Dec 2026. Work milestone by milestone, M0 first.

## Project rules
- **No Claude attribution anywhere.** No `Co-Authored-By`, no session links, no "Generated with Claude Code" in commits or PR text. Before committing, check `git config user.name` and `user.email`; if it is not Kester, do not commit from that environment.
- **No em dashes** in code comments, docs, UI copy or commit messages.
- **Conventional commits:** `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, etc.
- **Never commit secrets.** No tokens in git. Any Hugging Face token lives in HF Space secrets only. `.env*` is gitignored.
- Keep the class order identical between training and serving (see ARCHITECTURE invariants). `model.pt` and `metrics.json` always ship from the same run.
- Record the real test accuracy. Do not hardcode or assume a number for the CV.

## Build target
Follow `docs/MILESTONES.md`. Start with M0. Say "start M0" to begin.
