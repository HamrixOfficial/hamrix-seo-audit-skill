# Hamrix Technical SEO Audit Skill

An original, evidence-first Agent Skill for technical SEO reviews, international website QA, search visibility, and lead-conversion engineering. Built by [Hamrix](https://hamrix.com).

## Use it

Copy the `skills/technical-seo-audit/` directory into the skills location supported by your agent. Ask the agent to run the technical SEO audit skill for your authorized website, with a target market and a business goal. See [SKILL.md](skills/technical-seo-audit/SKILL.md) for the workflow.

For local HTML evidence (no network calls):

```sh
python skills/technical-seo-audit/scripts/inspect_html.py snapshot.html --url https://example.com/page
python -m unittest discover -s tests -v
```

The helper extracts markup signals, not rankings, vulnerabilities or real-world performance. The skill separately explains how to inspect HTTP, rendering, index status, field metrics and conversion measurement. No live website changes are made by default. Nothing here guarantees first-page rankings, AI citations, sales or certification.

Official references are linked in [source notes](skills/technical-seo-audit/references/source-notes.md). No real client information, credentials, or production source code is included.
