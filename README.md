# ROB RUN Purple Mod Menu — GitHub build

This repository contains a standalone visual UI demo. It does not connect to ROB RUN,
read or modify game memory, inject code, automate gameplay, or bypass anti-cheat.
All controls are local UI placeholders.

## Build the Windows EXE without installing Python on your PC

1. Sign in to GitHub and create a **new public or private repository**.
2. Upload `main.py` and the `.github/workflows/build.yml` file, keeping the folders exactly as shown.
   Easiest: use **Add file → Upload files** and drag the files/folder from this ZIP.
3. Commit the files to the `main` branch.
4. Open the repository's **Actions** tab.
5. Select **Build Windows EXE** on the left. If needed, click **Run workflow**.
6. Wait for the run to finish successfully.
7. Open the completed run and scroll to **Artifacts**.
8. Download `ROB_RUN_Purple_Demo_Windows.zip` and extract `ROB_RUN_Purple_Demo.exe`.

GitHub builds the EXE on its Windows runner. Python is installed only on GitHub's build machine,
not on your computer. The EXE is a standalone interface demo and does not interact with the game.
