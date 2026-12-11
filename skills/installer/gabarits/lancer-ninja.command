#!/bin/zsh
# Lance ton agent ninja. Laisse cette fenêtre ouverte, puis écris « mission » à ton bot Telegram.
export PATH="$HOME/.bun/bin:$HOME/.local/bin:$PATH"  # un double-clic ne charge pas ton .zshrc : sans ça, Bun (bot Telegram) et claude sont introuvables
cd ~/dojo && caffeinate -i claude --chrome --channels plugin:telegram@claude-plugins-official
