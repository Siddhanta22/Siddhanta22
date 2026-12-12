<a href="https://siddhanta22.github.io/siddhantamohanty.github.io/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <img alt="Siddhanta Mohanty. I build agents, developer tools and small apps people actually use." src="assets/header-light.svg" width="100%">
  </picture>
</a>

<p align="center">
  <a href="https://siddhanta22.github.io/siddhantamohanty.github.io/"><img src="https://img.shields.io/badge/portfolio-e8792b?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio"></a>
  <a href="https://linkedin.com/in/siddhanta-mohanty-13aa92222"><img src="https://img.shields.io/badge/linkedin-0f1724?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:siddhantamohanty22@gmail.com"><img src="https://img.shields.io/badge/say_hi-0f1724?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

> I like taking something slow, flaky or annoying and making it fast, predictable or gone.

Hi, I'm Siddhanta. Most of what's here started as *"there has to be a better way to do this,"* and I usually learn the tech I need on the way. These days that's mostly AI agents that behave, developer tools, and small apps that feel good to use.

<br>

## 🔨 On the bench

<table>
<tr>
<td width="58%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/prompt-tracer-dark.svg">
  <img alt="Prompt Tracer catching an OpenAI key in a prompt and redacting it before it is sent" src="assets/prompt-tracer-light.svg" width="100%">
</picture>
</td>
<td width="42%" valign="top">

### [Prompt Tracer 3.0](https://github.com/Siddhanta22/prompt_tracer)

A Chrome extension that catches API keys, passwords and card numbers in your prompt **before** ChatGPT, Claude, Gemini or five other sites get them. One click redacts them. It all runs on your device and makes no network requests.

<sub>It used to be a prompt scorer. Testing showed the score measured keywords, not quality, so I rebuilt it around a problem the AI can't solve for you: once a secret is sent, it's too late.</sub>

</td>
</tr>
</table>

**Also building:** the backend of **Promise Path**, a learning platform for children living in NYC shelters (Django, React, volunteering with Mentor A Promise), and a redesign of [my portfolio](https://siddhanta22.github.io/siddhantamohanty.github.io/).

#### ⚡ Recently shipped <sub>· updates itself every day</sub>

<!-- recent:start -->
- **[siddhantamohanty.github.io](https://github.com/Siddhanta22/siddhantamohanty.github.io)** · [Projects: describe Prompt Tracer as the leak check it is now, with new screenshots](https://github.com/Siddhanta22/siddhantamohanty.github.io/commit/32e43c429bbb2516575002f4650393b699205bf5) <sub>2026-12-12</sub>
- **[prompt_tracer](https://github.com/Siddhanta22/prompt_tracer)** · [Update the README for the panel title, popup status and welcome page](https://github.com/Siddhanta22/prompt_tracer/commit/aef3d608a62ea18b95b83a096949d0d28bbcfff5) <sub>2026-12-12</sub>
- **[yourAIbrief](https://github.com/Siddhanta22/yourAIbrief)** · [Fit the number box's figure to its column so words never break mid-word](https://github.com/Siddhanta22/yourAIbrief/commit/0c0a3babbc0133cb2aeb67a7fa3a162685dd6c28) <sub>2026-12-09</sub>
- **[Rewind](https://github.com/Siddhanta22/Rewind)** · [Add letting recording reuse saved recordings to the README's next steps](https://github.com/Siddhanta22/Rewind/commit/f5de568babc69d12f912d15c5d8ba2212d918ea5) <sub>2026-12-06</sub>
- **[Self-Healing-System](https://github.com/Siddhanta22/Self-Healing-System)** · [Reload on code changes by default, keeping Flask's debugger off](https://github.com/Siddhanta22/Self-Healing-System/commit/5f028d40c1893bc06ee922cfbb52a43f04dc21f0) <sub>2026-11-29</sub>
<!-- recent:end -->

<br>

## 🤖 Agents that behave

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rewind-dark.svg">
  <img alt="Rewind demo workflow: 13.1 seconds with Claude in the loop, 0.41 seconds on replay, 32 times faster" src="assets/rewind-light.svg" width="100%">
</picture>

**[Rewind](https://github.com/Siddhanta22/Rewind)** · Claude works out a web app once, and the successful run is saved as a typed recipe. After that, a plain replay engine reruns it with new inputs and no LLM at all, and an MCP server hands each recipe to other agents as a tool. Agents can replay but never record, so a person has looked at every workflow before it runs unattended.
<br><sub>Python · Playwright · Claude API · MCP · Pydantic</sub>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Siddhanta22/Self-Healing-System"><img src="assets/self-healing-workflow.jpg" alt="Self-Heal workflow: retry, classify, find similar errors, explain, alert in Slack"></a>

**[Self-Heal](https://github.com/Siddhanta22/Self-Healing-System)** · Database errors show up in Slack already explained, matched against past incidents, with a suggested fix. Retries and severity come from fixed rules, never from the LLM.
<br><sub>Flask · LangChain · FAISS · PostgreSQL · Slack</sub>
</td>
<td width="50%" valign="top">

**[Codebase explorer](https://github.com/Siddhanta22/code_editor)** · Upload a repo and ask it questions. It parses Python into a call graph, embeds every symbol into FAISS, and answers "what breaks if I change this?" with a risk level, inside a Monaco editor.
<br><sub>Python AST · FAISS · OpenAI · React · Monaco</sub>

**[AI Transcript](https://github.com/Siddhanta22/AI_transcript)** · Record or upload audio, transcribe it with Whisper, and let an LLM strip the "um"s and "like"s. [Watch the demo](https://www.loom.com/share/da220be0a60640dbbbe3ffa6c4182a31).
<br><sub>FastAPI · Whisper · GPT-4o mini</sub>

</td>
</tr>
</table>

<br>

## 🧰 Tools for people

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Siddhanta22/Scout"><img src="assets/scout-2.jpg" alt="Scout shortlist with a fit score and its reasons"></a>

**[Scout](https://github.com/Siddhanta22/Scout)** · Helps student consulting clubs find nonprofits worth pitching, using public IRS 990 filings. Every prospect gets a 0–100 fit score that shows its reasons. 49 tests.
<br><sub>TypeScript · Express · Prisma · Vitest</sub>
</td>
<td width="50%" valign="top">
<a href="https://your-a-ibrief.vercel.app"><img src="assets/yourAIbrief-1.jpg" alt="yourAIbrief newsletter preview"></a>

**[yourAIbrief](https://github.com/Siddhanta22/yourAIbrief)** · [live ↗](https://your-a-ibrief.vercel.app) · An AI newsletter that writes itself from 50+ sources, on your topics and your schedule, with magic-link sign-in.
<br><sub>Next.js · Prisma · PostgreSQL · Resend</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://swipeflix-alpha.vercel.app"><img src="assets/swipeflix-2.jpg" alt="Swipeflix onboarding quiz"></a>

**[Swipeflix](https://github.com/Siddhanta22/swipeflix)** · [live ↗](https://swipeflix-alpha.vercel.app) · Can't pick a movie? Swipe. A weighted scoring model picks from live TMDB data, tuned by a 5-question quiz.
<br><sub>React · Vite · TMDB API</sub>
</td>
<td width="50%" valign="top">

### 🎲 Just for fun

**[Chess](https://github.com/Siddhanta22/chess_442)** · Play chess against an opponent that thinks three moves ahead with minimax and alpha-beta pruning. Built from scratch in pygame.

**More** in the [repositories](https://github.com/Siddhanta22?tab=repositories), and the stories behind each project on the [portfolio](https://siddhanta22.github.io/siddhantamohanty.github.io/).

</td>
</tr>
</table>

<br>

## 🧭 What I like building

- **Deterministic where it can be, AI where it has to be.** Rewind replays without a model, and Self-Heal never lets the LLM decide severity.
- **Private by default.** Prompt Tracer checks everything on your device, and nothing leaves the browser.
- **Honest about its limits.** Scout shows why it scored a prospect. Prompt Tracer publishes its own [quality report](https://github.com/Siddhanta22/prompt_tracer/blob/main/docs/quality-report.md).

<br>

## 🛠️ What I build with

<p>
  <img src="https://skillicons.dev/icons?i=py,ts,js,cpp,react,nextjs,nodejs,express,fastapi,flask,django,postgres,mongodb,prisma,tailwind,vite,docker,githubactions,vercel&perline=10" alt="Python, TypeScript, JavaScript, C++, React, Next.js, Node.js, Express, FastAPI, Flask, Django, PostgreSQL, MongoDB, Prisma, Tailwind, Vite, Docker, GitHub Actions, Vercel">
</p>

**For AI:** Claude API · OpenAI API · MCP · RAG · LangChain · FAISS · Playwright agents

<br>

<p align="center">
  <sub>Penn State CS ’26. Before this I did GenAI at HCLTech, RL research at Penn State and perception for the Advanced Vehicle Team. The long version is on my <a href="https://siddhanta22.github.io/siddhantamohanty.github.io/">portfolio</a>.<br>
  Building something interesting? <a href="mailto:siddhantamohanty22@gmail.com">I'd love to hear about it.</a></sub>
</p>
