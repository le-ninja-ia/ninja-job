#!/bin/zsh
# Lance ton agent ninja. Laisse cette fenêtre ouverte, puis écris « mission » à ton bot Telegram.
cd ~/dojo && caffeinate -i claude --chrome --channels plugin:telegram@claude-plugins-official
