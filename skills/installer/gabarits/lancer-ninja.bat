@echo off
rem Lance ton agent ninja. Laisse cette fenetre ouverte, puis ecris "mission" a ton bot Telegram.
cd /d "%USERPROFILE%\dojo"
claude --chrome --channels plugin:telegram@claude-plugins-official
