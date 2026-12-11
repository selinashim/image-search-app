# 00. Development Environment & Repository Setup

## Overview
Set up the core development tools on macOS, created a remote GitHub repository, and initialized the local project workspace with version control.

## What Was Done
1. **Installed Package Manager & Core Tools**:
   - Installed Homebrew via Terminal (`Command + Space` -> Terminal).
   - Installed Git and Python (`brew install git python`) and verified both with `git --version` and `python3 --version`.
2. **Installed Code Editor**:
   - Downloaded and installed Visual Studio Code (`code.visualstudio.com`).
3. **Configured Git & GitHub**:
   - Created a GitHub account and configured global Git identity:
     - `git config --global user.name "<name>"`
     - `git config --global user.email "<email>"`
4. **Initialized Project Repository**:
   - Created a public GitHub repository named `image-search-app` with a `README.md` and a Python `.gitignore`.
   - Cloned the repository into `~/Documents` (`git clone <repo-url>`) and opened it in VS Code (`code .`).
5. **Recorded Initial Documentation**:
   - Created `docs/00-setup.md` and pushed the initial commit (`docs: add setup chapter`).

## Verification & Output
- Confirmed `git --version` and `python3 --version` return valid version numbers.
- Confirmed the local repository is linked to GitHub and visible online with the initial folder layout (`backend/`, `frontend/`, `docs/`, `tests/`, `README.md`).