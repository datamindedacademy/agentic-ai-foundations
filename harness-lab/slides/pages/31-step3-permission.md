---
tag: Build our own
source: 'agent/mini/j5_01_bash.py · agent/maxi/j5_01_bash.py (the blocklist)'
outline: 31
---

# Step 3: ask before you run

<div class="grid mt-3 perm" style="grid-template-columns: 1.25fr 1fr; gap: 1.4rem; align-items: start">
<div>

```python {2-3}
def run_bash(command):
    if input(f"$ {command}\nRun? (y/n) ") != "y":
        return "Denied by user"
    r = subprocess.run(command, shell=True,
        capture_output=True, text=True, timeout=120)
    return (r.stdout + r.stderr)[:50000] or "(no output)"
```

<div class="callout mt-4">A "no" is a tool result too: the model reads it and tries something else.</div>
</div>
<div class="bl">
<div class="hd"><span class="i-ph-prohibit-bold"></span> Why not a blocklist?</div>

```python
dangerous = ["rm -rf", "sudo", "shutdown", …]
```

<div class="lb">These all pass:</div>
<div class="ok"><code>rm -r -f .</code></div>
<div class="ok"><code>find . -delete</code></div>
<div class="ok"><code>python -c "import shutil; …"</code></div>
</div>
</div>

<style>
.perm .slidev-code { font-size: 0.78rem !important; line-height: 1.5 !important; }
.perm .highlighted { font-weight: 700; background: #e5e6ff; }
.bl { padding: 0.8rem 1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; display: flex; flex-direction: column; gap: 0.4rem; }
.bl .slidev-code { font-size: 0.68rem !important; margin: 0 !important; }
.bl .hd { display: flex; align-items: center; gap: 0.4rem; font-weight: 700; color: var(--dm-navy); font-size: 0.9rem; }
.bl .hd [class^="i-ph"] { color: #fc6b51; font-size: 1.2rem; }
.bl .lb { font-size: 0.62rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: #fc6b51; margin-top: 0.3rem; }
.bl .ok { padding: 0.25rem 0.6rem; border-left: 3px solid #fc6b51; background: #fff; border-radius: 4px; font-size: 0.75rem; }
</style>

<!--
The model only asks; your code runs it, on your machine. So j5_01 asks y/n before every bash command, and a "no" goes back to the model as the tool result, so it can try something else. maxi also has a substring blocklist (rm -rf, sudo, shutdown…). Ask the room to beat it: rm -r -f, find . -delete, or a Python one-liner all pass. A blocklist catches typos, not intent. Real harnesses use allow rules per tool, a sandbox, or a person.
-->
