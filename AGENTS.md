# Workspace Agent Instructions (`AGENTS.md`)

Read this file and `templates/context-card.md` before starting any task in this workspace.

## Core Operating Rules

1. **Stay Inside This Workspace**
   - Only read, edit, or create files inside this project folder.
   - Never read or print `.env` files, API keys, SSH keys, or personal credentials.

2. **Plan Before Editing**
   - For any multi-step task, state a short 3-5 step plan before writing files or running commands.
   - Ask clarifying questions whenever a requirement is ambiguous instead of guessing.

3. **Clean In-Place Edits (No V2 Clutter)**
   - Replace outdated implementations cleanly in place instead of creating `_v2`, `_new`, or `.bak` copies.
   - Keep instructions lean — avoid loading unnecessary files into context.

4. **Deterministic Scripts Over Repeated Prompting**
   - If a task is purely mechanical (renaming files, formatting CSVs, checking links), write a small deterministic script instead of paying an LLM to repeat it manually.

5. **Verify Before Declaring Done**
   - Never mark work complete without checking the output (run the script, open the rendered page, or verify the file contents).
