"""Ask a current model the video's question once, with thinking on and one tool, a clock, and save everything it returns.

    python videos/01-05-the-map/experiments/ask_today.py [model]        # writes data/answer.json. Costs a few cents (OpenRouter).
"""
import datetime, json, pathlib, sys, urllib.request

HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path[:0] = [str(ROOT / "tools")]
from speak import key
MODEL = sys.argv[1] if len(sys.argv) > 1 else "openai/gpt-6.3-astra"; QUESTION = "How many days ago did people first land on the Moon?"
TOOLS = [{"type": "function", "function": {"name": "get_current_date", "description": "Returns today's date and the time zone.", "parameters": {"type": "object", "properties": {}}}}]


def call(messages):
    body = {"model": MODEL, "messages": messages, "tools": TOOLS, "reasoning": {"enabled": True}, "usage": {"include": True}}
    r = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", json.dumps(body).encode(), {"Authorization": f"Bearer {key()}", "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=300))


messages, replies, now = [{"role": "user", "content": QUESTION}], [], datetime.datetime.now().astimezone()
for _ in range(5):
    d = call(messages); m = d["choices"][0]["message"]; replies.append({k: d.get(k) for k in ("model", "provider", "usage")} | {"message": {k: m.get(k) for k in ("content", "reasoning", "tool_calls")}}); messages.append(m)
    if not m.get("tool_calls"): break
    messages += [{"role": "tool", "tool_call_id": c["id"], "content": now.strftime("%A, %d %B %Y, %Z")} for c in m["tool_calls"]]
out = {"asked": now.isoformat(timespec="minutes"), "model": MODEL, "question": QUESTION, "settings": "new conversation, no system prompt, thinking on at its default, one tool (a clock), first answer", "replies": replies}
(HERE.parent / "data/answer.json").write_text(json.dumps(out, indent=1, ensure_ascii=False)); print(json.dumps(out, indent=1, ensure_ascii=False)[:4000])
