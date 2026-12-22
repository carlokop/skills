#!/usr/bin/env python3
"""B1-proef: schrijft de hook-invoer naar een logbestand. Modus 'log' (exit 0) of 'deny'
(weigert alles waar VERBODEN in het pad of commando staat). Geen netwerk, schrijft alleen in de proefmap."""
import json, os, sys, time
mode = sys.argv[1] if len(sys.argv) > 1 else "log"
proef = os.environ.get("B1_PROEF_DIR") or os.path.dirname(os.path.abspath(__file__))
raw = sys.stdin.read()
try:
    data = json.loads(raw)
except Exception:
    data = {"_onleesbaar": raw[:500]}
rec = {"t": time.time(), "mode": mode, "proces_cwd": os.getcwd(),
       "env_CLAUDE_PROJECT_DIR": os.environ.get("CLAUDE_PROJECT_DIR"), "invoer": data}
with open(os.path.join(proef, f"hook-{mode}.jsonl"), "a") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
if mode == "deny":
    ti = json.dumps(data.get("tool_input", {}))
    if "verboden" in ti.casefold():
        if os.environ.get("B1_DENY_STIJL") == "json":
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                "permissionDecision": "deny", "permissionDecisionReason": "B1 proef: VERBODEN (json)"}}))
            sys.exit(0)
        print("B1 proef: VERBODEN (exit 2)", file=sys.stderr)
        sys.exit(2)
sys.exit(0)
