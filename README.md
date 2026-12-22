# CloudLab Works

![CloudLab Works: Evidence over claims. Pink and purple rain from real benchmark JSON.](assets/json-rain.gif)

Independent lab in Duvall, WA. We build tools that check what AI agents actually did, test where their tools break, and measure what fits on small hardware.

[cloudlabworks.dev](https://cloudlabworks.dev) · [Alex Alvord](https://github.com/issaquahd) · [LinkedIn](https://www.linkedin.com/in/alexalvord/)

## Open-source projects

| Project | What it does |
|:--|:--|
| [Cited Knowledge Bench](https://github.com/cloudlabworks/cited-knowledge-bench) | Compares keyword, vector, and hybrid retrieval on pinned passages. Measures evidence completeness and unsupported citations. |
| [Agent Trace Clinic](https://github.com/cloudlabworks/agent-trace-clinic) | Inspects agent traces locally in the browser and exports evidence-linked HTML and JSON reports. |
| [Prove It Done](https://github.com/issaquahd/prove-it-done) | Re-runs receipts against the actual system instead of trusting an agent's completion claim. |
| [MCP Failure Lab](https://github.com/cloudlabworks/mcp-failure-lab) | Tests MCP clients against controlled tool errors, delays, malformed results, and disconnects. |
| [Guetteur](https://github.com/cloudlabworks/guetteur) | Team Drift's depth-only lookout for the OpenCV AI Competition, with re-checkable evidence for its claims. |

[Full project portfolio, including cloud infrastructure and edge tooling](https://cloudlabworks.dev/portfolio#oss)

## Research

**Reproducible benchmark:** [Cited Knowledge Bench release report](https://github.com/cloudlabworks/cited-knowledge-bench/blob/main/RELEASE.md). The holdout comparison separates finding relevant passages from knowing when there is enough evidence to cite. It measures retrieval, not generated answer quality.

**Preprints:**

- [MCP Failure Lab](https://cloudlabworks.dev/papers/mcp-failure-lab): reproducible tool failures and cross-platform traces for testing agent reliability.
- [Predicting AI-System Responses Without Running Them](https://cloudlabworks.dev/papers/predictive-ai-evaluation): a hierarchical test-time update for the NeurIPS 2026 Predictive AI Evaluation Competition.
- [4B vs. 9B on the RK3588 NPU](https://cloudlabworks.dev/papers/rk1-4b-vs-9b-rk3588): a single-board case study in which the smaller model artifact matched or beat the larger one.

[Papers and DOIs](https://cloudlabworks.dev/papers) · [ORCID](https://orcid.org/0009-0008-0614-1636) · [Google Scholar](https://scholar.google.com/citations?user=0Htx4jQAAAAJ)

<sub>Independent projects. Not affiliated with or endorsed by Nutanix, Luxonis or any vendor named here. Banner: <a href="assets/benchmark-output.json">actual benchmark output excerpt</a>, not a live feed.</sub>
