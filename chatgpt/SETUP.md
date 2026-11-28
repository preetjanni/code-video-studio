# Custom GPT setup — code-video-studio

## 1. Start the local actions server (on your PC)

```bash
git clone https://github.com/preetjanni/code-video-studio
cd code-video-studio
python3 scripts/gpt_actions_server.py 8787
# -> http://127.0.0.1:8787 (local only)
```

The server runs only this skill's own scripts. It never sends credentials
anywhere. For remote use, put it behind your own auth — never expose port
8787 to the internet without it.

## 2. Create the Custom GPT

1. Open ChatGPT → Explore GPTs → Create.
2. **Name:** Code Video Studio.
3. **Instructions:** paste the whole of `chatgpt/CUSTOM_GPT_INSTRUCTIONS.md`.
4. **Actions:** Create new action → Import from URL → paste the contents of
   `chatgpt/actions-openapi.yaml` (or paste the YAML directly).
5. **Auth:** None (local server). The server is on your machine, so the GPT
   reaches it only while the server is running on a machine the GPT can reach
   — for the ChatGPT website this means exposing it via your own tunnel with
   auth (e.g. `ngrok http 8787` + a token check), or running the steps
   locally and pasting results back. The actions server is designed for
   local-first use; it is NOT a public API.

## 3. Test it

Ask the GPT: "Make a 60-second Hindi story video about a lion and a mouse."
It should first write a plan, then run the actions in order
(plan → tts → render → check → publish), and show you the publish pack.
