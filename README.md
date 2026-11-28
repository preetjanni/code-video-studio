# 🎬 code-video-studio

> **Code se video banao — story, voiceover, animation, editing, self-check. Sab free. Sab automatic.**

[![License: MIT](https://img.shields.io/badge/License-MIT-00E5FF.svg)](LICENSE)
![Free Only](https://img.shields.io/badge/100%25%20Free-8B5CF6.svg)
![Claude](https://img.shields.io/badge/Claude-Code-D97757.svg)
![ChatGPT](https://img.shields.io/badge/ChatGPT-10A37F.svg)
![Muse](https://img.shields.io/badge/Muse-00E5FF.svg)

**code-video-studio** ek skill hai jo code se video banati hai. Tum ek chhoti si kahani ya hint do — skill poori video bana degi: character sheets, Hindi voiceover (human-type), action-synced animation, mood-based background music, editing, aur frame-by-frame self-check.

- 📖 **Story modes** — apni kahani do, ek-line hint do, ya kuch mat do (skill khud trending topic research karke video banayegi)
- 🎭 **Character sheets locked** — sher billi jaisa nahi lagega, chuha kutta jaisa nahi lagega; har scene mein same character
- 🎙️ **Human-type Hindi voiceover** — real human jaisi awaaz, natural pauses, emotions; free TTS ladder (Azure → Google Chirp → Gemini → Piper)
- 🎞️ **Action-synced animation** — jo voice bole, wahi screen par hota dikhe (paw strike, bhaagta chuha, rassi kaat-ta jaal)
- 🎵 **Mood-based music** — har video mein alag music, video ke mood ke hisaab se
- 🔍 **Self-check** — har scene ka frame dekh kar check, galti mile to khud theek kare, tabhi final video de
- 🔁 **Reference / Version 2 / Upgrade modes** — kisi video ka link do to same-to-same style mein video; version 2 banao; apni video ko upgrade karo
- 📈 **Daily research + self-upgrade** — roz trending topics, viral videos aur trending GitHub repos research karega; skill khud ko upgrade karti rahegi
- 🪙 **Token-efficient** — kam tokens, zyada kaam; free plan par bhi chale

## 🚀 Install (ek hi baar mein sab kuch)

Koi bhi banda hamari skill ka URL copy karke apne Claude mein daale aur bole **"install karo"** — ek hi baar mein sab kuch install ho jayega.

### Claude Code

```bash
npx skills add preetjanni/code-video-studio -g -a claude-code
```

### ChatGPT / Muse

Repo ke `README` aur `INSTALL.md` mein platform-wise steps hain — ek hi skill, teeno platforms par.

## 🎥 Pipeline

```
Story / Hint / Trending Topic
        ↓
Character Sheets (locked JSON)
        ↓
Hindi Script (6–8 segments)
        ↓
Voiceover (free TTS ladder, human-type)
        ↓
Action-Synced Animation (Remotion / Canvas + FFmpeg)
        ↓
Editing (1080×1920, 30fps+, −14 LUFS, mood music)
        ↓
Self-Check (frame-by-frame, fix loop)
        ↓
final.mp4 ✅
```

## 📦 Repo Structure

```
code-video-studio/
├── SKILL.md            # Skill (compact, <5k tokens)
├── lib.md              # Saara code (scripts, templates, examples)
├── .claude-plugin/     # Claude plugin files
├── scripts/            # setup, tts, sync, render, mix, check, qa, daily research
├── references/         # voices, moods, specs, publish pack
├── templates/          # character-sheet.json, scene-manifest.json
├── README.md
├── INSTALL.md
├── LICENSE
└── CHANGELOG.md
```

## 🆓 Free-Only

Koi paid API, plan, credits ya subscription nahi. Sab kuch free tools se: Remotion, FFmpeg, free TTS voices, Pixabay / YouTube Audio Library music. Copyright-safe — trending gaana copy nahi, mood-matched licensed sound-alike.

## 📌 Status

🚧 **Skill code ban raha hai** — repo shell + README ready hai; poori skill files (SKILL.md, lib.md, scripts) jald aa rahi hain.

## 👤 Author

**Preet Jani** — [@preetjanni](https://github.com/preetjanni) · Instagram [@preet.pb8](https://www.instagram.com/preet.pb8)

## 📄 License

MIT — [LICENSE](LICENSE)
