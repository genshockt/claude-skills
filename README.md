# Claude skills

A few skills for Claude Code that help plan, build, and check tools, apps, and documents.

## Install

Run these two commands in Claude Code.

```
/plugin marketplace add genshockt/claude-skills
/plugin install general-skills@claude-skills
```

## The skills

| Skill | What it does |
|---|---|
| project-plan | Plans a new tool or app on one page before any code gets written, and keeps that page current. |
| tool-design | Design rules so a tool or calculator looks clean and modern and its math is proven right. |
| clean-code | Keeps code small, fast, and easy to follow a year from now. |
| app-builder | Checks an app or website for leaked data, surprise bills, and legal trouble before launch. |
| audit | Reviews anything from several points of view and ranks what to fix, without changing it. |
| document-checker | Proofs a Word, Excel, or PDF document, fixes the obvious problems, and lists the rest. |
| grill-me | Asks you questions about a plan in short rounds until every decision is settled. |

## What they need

Most of them only need Claude Code. A few need more.

- **tool-design** has two Python scripts. `check_tool.py` also needs Edge or Chrome to test a page.
- **document-checker** and **audit** work best with the docx, xlsx, and pdf skills turned on, so Claude can read Office files and PDFs.

## Credits

grill-me is adapted from Matt Pocock's skills and keeps his MIT license in its folder. The fonts in tool-design use the SIL Open Font License, and their licenses are in the fonts folder.
