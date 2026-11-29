"""Generate the profile README.md (run by hand: python scripts/make_readme.py). Images come from build_profile.py output in assets/gen."""
import html
G="./assets/gen"; S="https://mrzroot.github.io"; R="https://github.com/mrzroot"
def pic(n,alt,extra="",m=False):
    ms=(f'<source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="{G}/{n}-m-dark.svg"><source media="(max-width: 700px)" srcset="{G}/{n}-m-light.svg">') if m else ""
    return f'<picture>{ms}<source media="(prefers-color-scheme: dark)" srcset="{G}/{n}-dark.svg"><source media="(prefers-color-scheme: light)" srcset="{G}/{n}-light.svg"><img alt="{html.escape(alt)}" src="{G}/{n}-light.svg"{extra}></picture>'
FEAT=[ # slug, title, one line, stack
 ("hamyad","hamyad · هم‌یاد","One shared, git-backed project memory for every AI assistant on a codebase (Claude, ChatGPT, Codex, Cursor, Copilot…), over MCP and REST.","TypeScript · MCP · Cloudflare Workers"),
 ("dibs","dibs","Stops AI coding agents from silently reverting the edits you made by hand: briefs, a revert guard, surgical restore.","Python · git · CLI"),
 ("mihanstack","MihanStack · میهن‌استک","LocalStack for Iranian APIs: emulates Zarinpal, Zibal, Kavenegar and SMS.ir with failure scenarios, chaos and record/replay.","TypeScript · Node.js · Docker"),
 ("flowpilot","FlowPilot","Self-hosted, code-first workflow engine: YAML workflows in Git, cron/webhook/RSS triggers, live run dashboard, Telegram steps.","Python · FastAPI · SQLite"),
 ("paknevis","paknevis · پاک‌نویس","Prettier/ESLint for Persian text: half-spaces, Arabic letters, punctuation and digits; Markdown/HTML/LaTeX aware.","Python · pre-commit · GitHub Action"),
 ("marz","marz · مرز","Will your app work in Iran, China and Russia? Scans code for blocked and sanctioned services, with live OONI evidence.","Go · single binary"),
]
def card(s,t,d,st):
    return (f'<td valign="top" width="50%">\n<a href="{R}/{s}">{pic("emblem-"+s,t+" emblem",' width="44" height="44" align="left"')}</a>'
            f'<b><a href="{R}/{s}">{t}</a></b><br><sub>{st}</sub>\n<br clear="left">\n{html.escape(d,quote=False)}<br>\n'
            f'<a href="{S}/{s}/">Live site</a> · <a href="{R}/{s}">Code</a> · <a href="{S}/projects/guide/{s}/">Interactive intro</a>\n</td>')
rows="\n".join("<tr>\n"+card(*FEAT[i])+"\n"+card(*FEAT[i+1])+"\n</tr>" for i in range(0,6,2))
GROUPS=[
 ("AI coding-agent tooling",[("agentforge","one rule source synced to Cursor, Claude Code, Windsurf, Copilot, Aider"),("tokenxray","context-window profiler and context-rot detector"),("mcptape","record/replay and chaos proxy for MCP servers"),("agentcontract","tool-schema linter, fuzzer and breaking-change diff"),("agentfence","dry-run capability firewall with a hash-chained audit log"),("skilltrace","linter for CLAUDE.md / AGENTS.md / Cursor rules"),("slopguard","catches hallucinated packages and APIs"),("promptbisect","binary-search the prompt revision that broke behaviour"),("ganjineh","a shared notebook AI helpers read and write in your repo")]),
 ("Diagnostics that explain why",[("whystuck","why a command hangs, and the non-interactive fix"),("whystale","what is stale when new code behaves the old way"),("whycached","which cache layer serves the old deploy"),("whyenv","which env source wins and which edit is ignored"),("shellparity","your shell vs the agent's shell, with the rc fix")]),
 ("Persian language & RAG",[("parsieval","Persian LLM-output evaluator"),("ragxray","chunk-boundary and retrieval debugger"),("persianprobe","how each language runtime really handles Persian"),("payanlint","Word thesis linter"),("vazhgun","bidi fixes for Persian .docx"),("arjaa","cross-reference and citation checks"),("neveshtar","spoken→written thesis prose aid")]),
 ("Reliable networking in Iran",[("netdoctor-ir","connectivity doctor and mirror switcher"),("sabr","resumable git clone / docker pull (Go)"),("dokhaneh","publish releases to GitHub and Iranian hosts, Ed25519-signed"),("routefall","outage-resilient OpenAI-compatible LLM router")]),
 ("Web apps & design demos",[("planroom","React + FastAPI + PostgreSQL financial-planning demo"),("gharardad-khan","offline Persian contract-risk reader"),("darooyar","drug-interaction checker and daily planner"),("kare-badi","Persian notices → tasks and reminders"),("image-boutique-papeterie","bilingual stationery storefront"),("naghsh-demo","paper-boutique site, two design directions")]),
]
groups="\n".join(f"<details{' open' if i==0 else ''}>\n<summary><b>{g}</b> · {len(it)} projects</summary>\n\n"+"\n".join(f"- [**{s}**]({R}/{s}) — {d}" for s,d in it)+"\n\n</details>" for i,(g,it) in enumerate(GROUPS))
pills="\n".join(f'<a href="{h}">{pic("pill-"+n,a)}</a>' for h,n,a in [(f"{S}/","portfolio","Portfolio"),(f"{S}/resume/","resume","Resume"),("https://linkedin.com/in/mrzroot","linkedin","LinkedIn"),("https://t.me/mrzroot","telegram","Telegram"),(f"{S}/?lang=fa","fa","Persian portfolio")])
out=f'''<p align="center">
<a href="{S}/">{pic("studio-banner","MRZ three-letter metal monogram",' width="100%"')}</a>
</p>

<h1 align="center">Mohammadreza Zare</h1>

<p align="center"><b>Software engineer · Python & TypeScript · developer tools for AI coding agents</b><br>
Mashhad, Iran · open to remote roles and collaboration</p>

<p align="center">
{pills}
</p>

I build **small, well-tested developer tools that explain _why_ something broke**, mostly for teams working with **AI coding agents** and for developers dealing with Iran's network realities. Every flagship ships with a versioned release, documentation, CI and its own interactive website.

- **Backend & tooling:** Python (FastAPI, pytest), TypeScript/Node.js, Go, SQLite/PostgreSQL, Docker, GitHub Actions
- **AI agents:** MCP servers, Claude Code / Codex / Cursor workflows, context and prompt diagnostics
- **Product side:** bilingual (English/Persian, RTL) interfaces, accessible UI, offline-first apps

## Featured work

<table>
{rows}
</table>

## All projects

{groups}

## Stack

<p align="center">
{pic("stack","Python, TypeScript, Go, FastAPI, Node.js, SQLite, Docker, GitHub Actions, pytest, WebGL, MCP, Git, Linux",' width="100%"',True)}
</p>

<p align="center">
{pic("dashboard","Live GitHub numbers for mrzroot: repositories, releases, contributions, pull requests, stars and language mix",' width="100%"',True)}
</p>

<div dir="rtl">

### به فارسی

مهندس نرم‌افزار در مشهد هستم. ابزارهای متن‌باز و تست‌شده با پایتون، تایپ‌اسکریپت و Go می‌سازم؛ بیشتر برای کار با ایجنت‌های کدنویسی هوش مصنوعی و برای برنامه‌نویس‌های ایرانی. هر پروژهٔ شاخص نسخهٔ منتشرشده، مستندات و وب‌سایت تعاملی خودش را دارد. برای همکاری از <a href="https://t.me/mrzroot">تلگرام</a> یا <a href="https://linkedin.com/in/mrzroot">لینکدین</a> پیام بدهید.

</div>

<sub>Images are self-hosted SVGs rebuilt daily by <a href="./.github/workflows/profile-cards.yml">a GitHub Action</a>; motion switches off when your system asks for reduced motion.</sub>
'''
open(__import__("pathlib").Path(__file__).resolve().parent.parent / "README.md","w",encoding="utf-8",newline="\n").write(out)
print(len(out.encode()),"bytes")
