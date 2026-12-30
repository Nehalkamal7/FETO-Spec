# FETO-Spec — Client Brief → PRD, User Stories & Sprint Tasks

[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-111113?style=flat-square)](https://nehalkamal7.github.io/FETO-Spec/)
> **Part of the FETO Ecosystem** — *Fast execution · Engineered foundations · Turnkey delivery · Orchestrated workflows*

**FETO-Spec** is a zero-cost, zero-server Technical PM utility that turns messy client notes or WhatsApp messages into:
1. A structured **PRD** (Problem Statement, Goals, Non-Goals, Success Metrics)
2. **User Stories** with Gherkin-style acceptance criteria checklists
3. **Sprint Task Breakdown** exportable as **CSV** (ready for **Odoo**, **Jira**, and **`pmfetoai`**) or **Markdown**

## Preview

![FETO-Spec Preview](docs/screenshot.png)

## Features
- **Voice Note Dictation (EN / AR):** Built-in browser `SpeechRecognition` button to dictate client briefs directly in English or Arabic — zero server, zero cost.
- **100% Free Local Mode (No API Key):** Runs completely offline in your browser with instant deterministic parsing.
- **Optional Gemini 2.5 Flash Mode:** Bring your own free-tier Gemini API key (stored only in browser `localStorage`) for deeper AI synthesis.
- **Odoo JSON-RPC & Jira REST v3 Payload Export:** One-click modal generates ready-to-send JSON payloads for Odoo `project.task` and Jira backlogs (plus **Copy Markdown** and **Export CSV** for `pmfetoai`).
- **Minimalist Monochrome Light & Dark UI:** Matches the `pmfetoai` desktop design system.

## Push Modal (v1.1)

![FETO-Spec v1.1 Odoo and Jira Payload Modal](docs/screenshot-push.png)

## Run Locally (Python CLI + Zero-Dependency Web UI)
- **Web UI (AR RTL / EN LTR):** Open `index.html` in any browser (or use the live GitHub Pages link above). Click **`عربي`** to switch to full Arabic RTL mode.
- **Python CLI:**
  ```bash
  python feto_spec.py --project "بوابة الشحنات" --text "- تتبع الشحنات لحظياً" --format odoo
  pytest -q
  ```
