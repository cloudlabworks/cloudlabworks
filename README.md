# CloudLab Works

[**All projects**](https://cloudlabworks.dev/projects) · [**Agentic Software Factory**](https://cloudlabworks.dev/software-factory) · [**Open API**](https://cloudlabworks.dev/api) · [**Papers and preprints**](https://cloudlabworks.dev/papers)

[![CloudLab Works. Evidence over claims. Animated results from Cited Knowledge Bench.](assets/json-rain.gif)](https://cloudlabworks.dev)

We’re an independent lab in Duvall, Washington. We build open-source cloud tools, test AI agents, publish scientific research, and turn code into art and music.

## Try the CloudLab Works Open API

Which permissions do Nutanix Cloud Clusters (NC2) nodes need on Google Cloud? Get the documented list and its source without an API key or cloud account.

```sh
curl -fsS https://api.cloudlabworks.dev/v1/nc2/permissions/gcp/nodes-sa
```

In the API playground, [compare console and node permissions](https://api.cloudlabworks.dev/#/playground/gcp) or [test what a backup log proves about a restore](https://api.cloudlabworks.dev/#/playground/restore).

[API source](https://github.com/cloudlabworks/clw-api) · [OpenAPI schema](https://api.cloudlabworks.dev/openapi.json) · [Go client](https://pkg.go.dev/github.com/cloudlabworks/clw-go) · [Terraform](https://registry.terraform.io/providers/cloudlabworks/cloudlabworks/latest) · [OpenTofu](https://search.opentofu.org/provider/cloudlabworks/cloudlabworks/latest)

## Find a tool

[Filter the Software Factory catalog](https://cloudlabworks.dev/software-factory/catalog) by language, registry or project type. [Browse recently updated repositories](https://github.com/cloudlabworks?tab=repositories&type=source&sort=updated).

| Project | What you can do |
| --- | --- |
| [Agent Trace Clinic](https://github.com/cloudlabworks/agent-trace-clinic) | Find failed tool calls and loops locally in the [browser](https://cloudlabworks.dev/oss/agent-trace-clinic/app) or [VS Code](https://marketplace.visualstudio.com/items?itemName=cloudlabworks.agent-trace-clinic). |
| [MCP Failure Lab](https://github.com/cloudlabworks/mcp-failure-lab) | [Replay a failure](https://huggingface.co/spaces/cloudlabworks/agent-reliability-lab) or run the [Docker image](https://hub.docker.com/r/cloudlabworks/mcp-failure-lab) to test how a client handles timeouts and disconnects. |
| [Prove It Done](https://github.com/issaquahd/prove-it-done) | Re-run a check against the system an agent says it changed. |
| [NC2 IAM Preflight](https://github.com/cloudlabworks/nc2-iam-preflight) | Find missing permissions before an AWS, Azure or Google Cloud deployment. [Install from PyPI](https://pypi.org/project/nc2-iam-preflight/). |
| [Home/Lab Access Control](https://github.com/cloudlabworks/home-lab-access) | See which automations depend on an expiring key or certificate. [Download](https://github.com/cloudlabworks/home-lab-access/releases/latest) or install with [Homebrew](https://github.com/cloudlabworks/homebrew-tools) or [npm](https://www.npmjs.com/package/@cloudlabworks/home-lab-access). |
| [Guetteur](https://github.com/cloudlabworks/guetteur) | See how Team Drift’s vision agent uses depth alone to decide where to look next. |
| [Scopekeeper](https://github.com/cloudlabworks/scopekeeper) | Compare revisions to a fictional repair quote and follow the approval process in a local TypeScript demo. |

### Rust command-line tools

[receipt-pack](https://crates.io/crates/receipt-pack) fits excerpts into a token budget and preserves source references. Run [receipt-check](https://crates.io/crates/receipt-check) to see whether a log supports a claim like “tests passed.”

## Everyday apps

[Equal Play](https://cloudlabworks.github.io/everyday-tools/equal-play.html) plans youth sports rotations. [Offcut](https://cloudlabworks.github.io/everyday-tools/offcut.html) plans cuts with room for the blade. [Orbit Beats](https://cloudlabworks.github.io/everyday-tools/orbit-beats.html) turns patterns into downloadable WAV loops.

[Try the apps](https://cloudlabworks.github.io/everyday-tools/) · [Download for offline use](https://github.com/cloudlabworks/everyday-tools/releases/latest) · [Rattle source and WebAssembly build](https://github.com/cloudlabworks/everyday-tools)

## Research and experiments

- **Can a search result support a citation?** [Cited Knowledge Bench](https://github.com/cloudlabworks/cited-knowledge-bench) compares keyword, vector and hybrid search on the same passages. [Read the benchmark report](https://github.com/cloudlabworks/cited-knowledge-bench/blob/main/RELEASE.md).
- **What happens when a tool fails?** Read the [MCP Failure Lab preprint](https://cloudlabworks.dev/papers/mcp-failure-lab) and explore the [recorded traces](https://huggingface.co/datasets/cloudlabworks/mcp-failure-lab-traces).
- **When does a smaller model win?** See our [4B vs. 9B case study on one RK3588 board](https://cloudlabworks.dev/papers/rk1-4b-vs-9b-rk3588) and the limits of that comparison.
- **Can we predict an AI system’s answers without running it?** Read the [predictive evaluation preprint](https://cloudlabworks.dev/papers/predictive-ai-evaluation).

[All publications](https://cloudlabworks.dev/publications) · [ORCID](https://orcid.org/0009-0008-0614-1636) · [Google Scholar](https://scholar.google.com/citations?user=0Htx4jQAAAAJ)

## Explore the lab

Ask [Hiro’s Ocean Lab](https://cloudlabworks.dev/api/kids) about an orca, play an [arcade game](https://cloudlabworks.dev/games), browse the [art collection](https://cloudlabworks.dev/art), or [hear lab activity turned into music](https://cloudlabworks.dev/live).

Follow our [upstream contributions](https://cloudlabworks.dev/software-factory/upstream), including a merged OpenTelemetry naming change and a test proposal for OpenID AuthZEN.

[CloudLab Works](https://cloudlabworks.dev) · [Company LinkedIn](https://www.linkedin.com/company/143919542/) · [Alex Alvord on GitHub](https://github.com/issaquahd) · [Alex on LinkedIn](https://www.linkedin.com/in/alexalvord/)

<sub>CloudLab Works is independent of Nutanix, Luxonis and other named vendors. No vendor endorsement is implied. The banner replays a <a href="assets/benchmark-output.json">recorded benchmark sample</a>.</sub>
