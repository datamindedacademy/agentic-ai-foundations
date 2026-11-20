---
tag: Agentic software delivery
outline: 40
---


# Coding agents

<div class="grid grid-cols-4 gap-3 mt-3">
<div v-click="1" class="pn"><div class="hd"><span class="i-ph-rocket-launch-bold ico"></span> Fast adopters</div>Developers are tech people. They try new tools early and share what works.</div>
<div v-click="2" class="pn"><div class="hd"><span class="i-ph-brackets-curly-bold ico"></span> Structured languages</div>Strict syntax and clear conventions make code easy for an agent to read and write.</div>
<div v-click="3" class="pn"><div class="hd"><span class="i-ph-check-circle-bold ico"></span> Verifiable outcome</div>Tests, compilers and linters say pass or fail, so the agent checks its own work.</div>
<div v-click="4" class="pn"><div class="hd"><span class="i-ph-books-bold ico"></span> Plenty of examples</div>Open-source code, documentation and Stack Overflow filled the training data.</div>
</div>
<div v-click="5" class="cap">The developer desktop, step by step</div>
<div class="strip">
<img v-click="5" src="/img/desk-1-paste.png" alt="IDE with copy paste">
<div v-click="6" class="ar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></div>
<img v-click="6" src="/img/desk-2-sidebar.png" alt="IDE">
<div v-click="7" class="ar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></div>
<img v-click="7" src="/img/desk-3-half.png" alt="IDE">
<div v-click="8" class="ar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></div>
<img v-click="8" src="/img/desk-4-terminal.png" alt="Terminal">
<div v-click="9" class="ar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></div>
<img v-click="9" src="/img/desk-5-parallel.png" alt="Terminals">
</div>
<div class="strip ic">
<div v-click="5" class="icn"><img src="/img/logos/openai.svg" alt="ChatGPT logo"><img src="/img/logos/vscode.svg" alt="VS Code logo"></div>
<div v-click="6" class="ar3"></div>
<div v-click="6" class="icn"><img src="/img/logos/vscode.svg" alt="VS Code logo"></div>
<div v-click="7" class="ar3"></div>
<div v-click="7" class="icn"><img src="/img/logos/vscode.svg" alt="VS Code logo"></div>
<div v-click="8" class="ar3"></div>
<div v-click="8" class="icn"><img src="/img/logos/claude.svg" alt="Claude logo"></div>
<div v-click="9" class="ar3"></div>
<div v-click="9" class="icn"><img src="/img/logos/claude.svg" alt="Claude logo"><img src="/img/logos/cmux.png" alt="cmux logo"></div>
</div>
<div class="strip tl">
<div v-click="5" class="tlc"><i></i><span>Start of ChatGPT</span></div>
<div v-click="6" class="ar2"></div>
<div v-click="6" class="tlc"><i></i><span>Start of 2024</span></div>
<div v-click="7" class="ar2"></div>
<div v-click="7" class="tlc"><i></i><span>End of 2024</span></div>
<div v-click="8" class="ar2"></div>
<div v-click="8" class="tlc"><i></i><span>Mid 2025</span></div>
<div v-click="9" class="ar2"></div>
<div v-click="9" class="tlc future"><i></i><span>Start of 2026</span></div>
</div>

<style>
.pn { padding: 0.6rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.66rem; line-height: 1.4; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.25rem; font-size: 0.72rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.strip { display: grid; grid-template-columns: 1fr 1rem 1fr 1rem 1fr 1rem 1fr 1rem 1fr; gap: 0.2rem; align-items: center; }
.strip img { width: 100%; }
.strip .ar { color: var(--dm-purple); font-size: 0.95rem; text-align: center; }
.strip.ic { margin-top: 0.5rem; }
.strip .icn { display: flex; justify-content: center; gap: 0.5rem; }
.strip .icn img { width: 1.3rem; height: 1.3rem; }
.strip .icn img[src$="cmux.png"] { width: 1.7rem; height: 1.7rem; margin: -0.2rem; }
.strip.tl { margin-top: 0.7rem; }
.strip .tlc { position: relative; border-top: 2px solid var(--dm-purple); padding-top: 0.55rem; text-align: center; font-size: 0.6rem; font-weight: 700; color: var(--dm-navy); }
.strip .tlc i { position: absolute; top: -0.33rem; left: calc(50% - 0.3rem); width: 0.6rem; height: 0.6rem; border-radius: 50%; background: var(--dm-purple); }
.strip .ar3 { }
.strip .tlc.future { border-top-color: transparent; background: linear-gradient(var(--dm-purple), var(--dm-purple)) 0 0 / 50% 2px no-repeat, repeating-linear-gradient(90deg, var(--dm-purple) 0 7px, transparent 7px 14px) 100% 0 / 50% 2px no-repeat; background-origin: border-box; }
.strip .tlc.future i { top: -0.33rem; }
.strip .ar2 { border-top: 2px solid var(--dm-purple); align-self: start; margin: 0 -0.25rem; }
.cap { font-size: 0.62rem; font-weight: 700; color: var(--dm-muted); margin: 1.6rem 0 0.4rem; text-transform: uppercase; letter-spacing: 0.05em; }
</style>

<!--
Code is the domain where agents made the biggest leap, for four reasons.
First, developers are tech people. They adopt new tools quickly, try them on their own work and share what works, so the feedback loop between builders and users is short.
Second, programming languages are structured. Strict syntax and clear conventions make code easy for a model to read, write and refactor, and a compiler or type checker rejects what is invalid.
Third, the outcome is verifiable. Tests, compilers and linters give a fast, objective pass or fail. The agent loop can check its own work and correct itself, which is what makes a long autonomous run possible.
Fourth, there is a lot of material on the internet: open-source code, documentation and question sites such as Stack Overflow. Models were trained on huge amounts of it.
The developer desktop shows how fast this moved, in five steps. At the start of ChatGPT we copied code from a chat window and pasted it into VS Code. Then the agent moved into the editor, in a panel on the right-hand side. That panel grew until the agent took up half of the screen. Now many developers work in a full agent view in the terminal, with a tool such as Claude Code. The latest step is several agent windows in parallel, for example in tmux or a similar tool, each working on its own task.
The bottleneck shifts from writing code to specifying what to build and reviewing what was built.
-->
