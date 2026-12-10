#!/usr/bin/env bash
# Usage: ./push_to_github.sh <your-github-username>
set -e
git init
git add .
git commit -m "Add Language Translation Tool (CodeAlpha Task 1)"
git branch -M main
git remote add origin https://github.com/$1/CodeAlpha_LanguageTranslationTool.git
git push -u origin main
