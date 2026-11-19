---
tag: Build our own
source: 'agent/mini/j5_02_tools.py · based on learn-claude-code s02'
outline: 32
---

# Step 4: a table of tools

<div class="grid mt-3 tt" style="grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items: start">
<div>

```python
TOOL_HANDLERS = {"bash": run_bash,
                 "read_file": read_file,
                 "write_file": write_file,
                 "edit_file": edit_file}

def run_tool(block):
    # (the y/n prompt comes first, left out here)
    try:
        return TOOL_HANDLERS[block.name](**block.input)
    except Exception as e:  # back to the model
        return f"Error: {e}"
```

</div>
<div class="flex flex-col gap-3">

```python
def safe_path(p):
    path = (WORKDIR / p).resolve()
    if not path.is_relative_to(WORKDIR):
        raise ValueError(f"Path escapes workspace: {p}")
    return path
```

<div class="grid grid-cols-2 gap-3">
<div class="tc"><b>TOOLS</b>What the model sees: name, description, schema</div>
<div class="tc navy"><b>TOOL_HANDLERS</b>What your code runs</div>
</div>
</div>
</div>

<style>
.tt .slidev-code { font-size: 0.74rem !important; line-height: 1.5 !important; margin: 0 !important; }
.tc { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.68rem; color: var(--dm-muted); }
.tc b { display: block; font-family: monospace; font-size: 0.78rem; color: var(--dm-purple); }
.tc.navy { background: var(--dm-navy); border-color: var(--dm-navy); color: #e5e6ff; }
.tc.navy b { color: #fff; }
</style>

<!--
One bash tool can do everything, which is exactly the problem. j5_02 adds read_file, write_file and edit_file. Two pieces: TOOLS is what the model sees (name, description, schema), TOOL_HANDLERS maps each name to a Python function. The model's input becomes the function's keyword arguments, and errors go back to the model as text. safe_path keeps file tools inside the working folder. Note that bash can still read ../.env: lab 4 lets you try.
-->
