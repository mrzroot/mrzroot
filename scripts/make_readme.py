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
            f'<a href="{S}/{s}/">Live site</a> · <a href="{R}/{s}">Code</a> · <a href="{S}/projects/guide/{s}/">First steps</a>\n</td>')
rows="\n".join("<tr>\n"+card(*FEAT[i])+"\n"+card(*FEAT[i+1])+"\n</tr>" for i in range(0,6,2))
GROUPS = [('AI agents and workflows',
  [('agentforge', 'Sync one set of agent rules across supported editors and assistants'),
   ('hamyad', 'Share Git-backed project memory with coding agents over MCP'),
   ('ganjineh', 'Record project decisions and history in a notebook agents can read'),
   ('dibs', 'Protect hand edits during agent turns and selectively recover changes'),
   ('flowpilot', 'Run YAML workflows with scheduled, webhook and file triggers'),
   ('agentcontract', 'Validate tool schemas and compare their compatibility'),
   ('agentfence', 'Review proposed tool capabilities and inspect the dry-run audit log'),
   ('mcptape', 'Record and replay a local MCP stdio conversation'),
   ('promptbisect', 'Find the prompt revision that introduced a regression'),
   ('skilltrace', 'Lint agent instructions for contradictions and permission risks'),
   ('slopguard', 'Check generated code for unsupported packages and interfaces'),
   ('tokenxray', 'Inspect context use in coding-agent transcripts')]),
 ('Infrastructure and troubleshooting',
  [('dokhaneh', 'Ship a release to two destinations with a signed manifest'),
   ('mihanstack', 'Test Iranian payment and SMS workflows against local emulators'),
   ('sabr', 'Resume interrupted downloads, clones and image pulls'),
   ('hamcache', 'Cache package downloads and export portable offline bundles'),
   ('marz', 'Scan dependencies for regional availability constraints'),
   ('netdoctor-ir', 'Diagnose connectivity and switch development mirrors'),
   ('routefall', 'Exercise fallback routing for OpenAI-compatible endpoints'),
   ('shellparity', 'Compare an interactive shell with an agent’s shell'),
   ('whycached', 'Find the cache layer serving a stale response'),
   ('whyenv', 'Trace which environment-variable source controls a tool'),
   ('whystale', 'Find processes and artifacts older than their inputs'),
   ('whystuck', 'Identify commands stalled on prompts, pagers or connections'),
   ('jenkins', 'Read short declarative pipeline and SCM polling examples')]),
 ('Data, Persian text and interface quality',
  [('dadesaz', 'Generate deterministic synthetic data from Persian relational templates'),
   ('datapak', 'Clean and review CSV or JSON in the browser'),
   ('rtlguard', 'Audit an RTL layout at browser viewport sizes'),
   ('ragxray', 'Inspect document chunk boundaries and compare retrieval rankings'),
   ('parsieval', 'Evaluate bilingual LLM output for Persian writing conventions'),
   ('paknevis', 'Lint ZWNJ, punctuation, letters and digits in Persian text'),
   ('persianprobe', 'Compare Persian text processing across runtimes'),
   ('arjaa', 'Check figure, table and citation references in a thesis'),
   ('neveshtar', 'Review spoken-to-written Persian prose edits in Word'),
   ('payanlint', 'Check Persian thesis typography and formatting'),
   ('vazhgun', 'Inspect and fix bidirectional Word document formatting')]),
 ('Web applications and design studies',
  [('faktoryar', 'Manage inventory, invoices and expenses in a Persian workspace'),
   ('madarekban', 'Organize documents and export expiration reminders'),
   ('kare-badi', 'Extract candidate actions and dates from Persian notices'),
   ('gharardad-khan', 'Flag wording in Persian contracts for manual review'),
   ('darooyar', 'Explore a medication-schedule and interaction prototype'),
   ('planroom', 'Explore a financial-planning workspace demo'),
   ('image-boutique-papeterie', 'Explore the bilingual stationery storefront'),
   ('naghsh-demo', 'Compare two designs for a paper boutique'),
   ('website-portfolio-demos', 'Explore an earlier terminal-inspired portfolio')]),
 ('Browser extensions and community resources',
  [('gosast', 'Interact with a webpage as movable paper strips'),
   ('page-smash', 'Explore a page-smashing browser extension'),
   ('universal-video-downloader', 'Inspect supported media requests visible to the browser'),
   ('awesome-persian-developer-resources', 'Browse a curated directory for Persian developers')])]

def project_group(title, projects):
    lines = [f"<details>\n<summary><b>{title}</b> · {len(projects)} projects</summary>\n"]
    for slug, description in projects:
        lines.append(f"- **{slug}** — {description}. [Website]({S}/{slug}/) · [Source]({R}/{slug})")
    lines.append("\n</details>")
    return "\n".join(lines)


groups = "\n\n".join(project_group(title, projects) for title, projects in GROUPS)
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

I build **small, well-tested developer tools that explain _why_ something broke**, mostly for teams working with **AI coding agents** and for developers dealing with Iran's network realities. Start with a live project site below, or inspect its source to see what’s shipped, documented, and tested.

- **Backend & tooling:** Python (FastAPI, pytest), TypeScript/Node.js, Go, SQLite/PostgreSQL, Docker, GitHub Actions
- **AI agents:** MCP servers, Claude Code / Codex / Cursor workflows, context and prompt diagnostics
- **Product side:** bilingual (English/Persian, RTL) interfaces, accessible UI, offline-first apps

## Featured work

<table>
{rows}
</table>

## Browse by goal

- **Diagnose a dev environment:** [ShellParity](https://mrzroot.github.io/shellparity/) compares a terminal with an agent’s shell; [WhyCached](https://mrzroot.github.io/whycached/) explains stale web responses.
- **Test an AI integration:** [MCPTape](https://mrzroot.github.io/mcptape/) walks through synthetic record, replay and schema changes; [TokenXRay](https://mrzroot.github.io/tokenxray/) profiles a fictional session. The guided examples use sample data.
- **Turn a Persian notice into an actionable reminder:** [Kare Badi](https://mrzroot.github.io/kare-badi/) finds candidate actions, dates and locations. Check them against the source before exporting a reminder.

## Recent additions

| Project | What to try | Links |
| --- | --- | --- |
| **FaktorYar · فاکتوریار** | Explore a Persian-first workspace for inventory, invoices, and profit and loss. | [Project site](https://mrzroot.github.io/faktoryar/) · [Code](https://github.com/mrzroot/faktoryar) |
| **MadarekBan · مدارک‌بان** | Track local document-expiry dates and export calendar reminders. | [Project site](https://mrzroot.github.io/madarekban/) · [Code](https://github.com/mrzroot/madarekban) |
| **DataPak · دیتاپاک** | Inspect, clean and mask patterns in CSV/JSON inside the browser; review the output before sharing. | [Project site](https://mrzroot.github.io/datapak/) · [Code](https://github.com/mrzroot/datapak) |
| **Hamcache · هم‌کش** | Reuse package downloads and bundle dependencies for offline builds. | [Project site](https://mrzroot.github.io/hamcache/) · [Code](https://github.com/mrzroot/hamcache) |
| **Dadehsaz · داده‌ساز** | Create reproducible synthetic Persian test data with seeded relational templates. | [Project site](https://mrzroot.github.io/dadesaz/) · [Code](https://github.com/mrzroot/dadesaz) |
| **RTLGuard · گارد راست‌به‌چپ** | Check a Persian or RTL interface for layout, typography, and overflow issues. | [Project site](https://mrzroot.github.io/rtlguard/) · [Code](https://github.com/mrzroot/rtlguard) |

## Project directory

Browse live project sites and source by topic, or use the [searchable project atlas]({S}/projects/).

{groups}

## Stack

<p align="center">
{pic("stack","Python, TypeScript, Go, FastAPI, Node.js, SQLite, Docker, GitHub Actions, pytest, WebGL, MCP, Git, Linux",' width="100%"',True)}
</p>

<p align="center">
{pic("dashboard","GitHub activity snapshot for mrzroot: repositories, releases, contributions, pull requests, stars and language mix",' width="100%"',True)}
</p>

<div dir="rtl">

### به فارسی

مهندس نرم‌افزار در مشهد هستم. ابزارهای متن‌باز و تست‌شده با پایتون، تایپ‌اسکریپت و Go می‌سازم؛ بیشتر برای کار با ایجنت‌های کدنویسی هوش مصنوعی و برای برنامه‌نویس‌های ایرانی. از <a href="https://mrzroot.github.io/projects/?lang=fa">فهرست پروژه‌ها</a> می‌توانید معرفی‌ها، دموهای تعاملی و پیوند مخزن هر پروژه را ببینید. برای بررسی داده، دیتاپاک و گارد راست‌به‌چپ؛ برای زیرساخت و تست، هم‌کش و داده‌ساز را ببینید. برای همکاری از <a href="https://t.me/mrzroot">تلگرام</a> یا <a href="https://linkedin.com/in/mrzroot">لینکدین</a> پیام بدهید.

</div>

<sub>Images are self-hosted SVGs rebuilt daily by <a href="./.github/workflows/profile-cards.yml">a GitHub Action</a>; motion switches off when your system asks for reduced motion.</sub>
'''
open(__import__("pathlib").Path(__file__).resolve().parent.parent / "README.md","w",encoding="utf-8",newline="\n").write(out)
print(len(out.encode()),"bytes")
