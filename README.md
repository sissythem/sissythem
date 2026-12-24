### Hi, I'm Sissy 👋

I build the platforms that let **AI agents** do real work in production, on **scalable, distributed backends**. Staff Software Engineer based in Athens, Greece, with over 10 years of designing backend and distributed systems, and lately agentic platforms where AI agents and human experts work together.

More on [what I build and selected work](https://sissy.themeli.me/).

**What I'm working on**

- 🏗️ At [Unitary](https://www.unitary.ai/) I architected the **Workflow Orchestrator**, a Temporal-based platform for agentic workflow automation in insurance and healthcare. Workflows are execution graphs in our own DSL, and customer code runs in isolated workers.
- 🤝 I designed the decision flow that brings in human experts when the AI is uncertain.
- 🤖 I build **AI coding agents** that turn a customer's procedures into running workflows and generate reusable connectors to their systems, with a focus on context and harness engineering.
- 🔭 I also look after the platform tooling: tracing and replay testing, a versioned workflow registry with rollback, shared CI/CD components and end-to-end observability.

**Open source**

- 🔍 [tiered-review](https://github.com/sissythem/tiered-review) (Python): AI pull-request reviews for GitHub that spend effort in proportion to risk. A calibrated classifier triages each pull request, Claude Code reviews it at the depth it needs, and deterministic code decides what is posted, approved and merged.
- 🛡️ [taintguard](https://github.com/sissythem/taintguard) (TypeScript): data-flow control for AI agents. A proxy between an agent and its MCP tools that stops untrusted data, such as text from an email or a web page, from reaching sensitive tool arguments: it allows a value only when it is proven trusted, asks the person when the policy says to, and blocks and logs the rest.
- 🧠 [brain-kit](https://github.com/sissythem/brain-kit) (Go): long-term memory for Claude Code, kept in separate compartments for an employer's work, a side project and personal life, each with its own Claude profile, vault of notes and rules about which way content may move.
- 🕵️ [exposure-check](https://github.com/sissythem/exposure-check) (Python, in early development): a command-line check to run before publishing a story. It will list what in the story's files and draft could identify a source, such as GPS positions, author names in tracked changes and details that narrow a source down to a few people, and will run entirely on your machine.

**Before that**

Tech lead at a fintech (KYC and B2B data), researcher at NCSR Demokritos on e-science platforms and argument mining, and engineer on voice bots and Java backends.

**Stack I reach for**

Python · Go · Temporal · Kubernetes · AWS · PostgreSQL · ClickHouse · RabbitMQ · OpenTelemetry · Grafana · Claude Code and the Agent SDK

**Writing**

Featured:

<!-- featured:start -->
- ⭐ [Orchestrating AI agents for many customers on one platform](https://sissy.themeli.me/writing/orchestrating-ai-agents-across-customers/), 2026
- ⭐ [Building an AI reviewer that is allowed to merge](https://sissy.themeli.me/writing/ai-reviewer-allowed-to-merge/), 2026
- ⭐ [A second brain for Claude Code, kept in compartments](https://sissy.themeli.me/writing/second-brain-in-compartments/), 2026
<!-- featured:end -->

Latest:

<!-- latest:start -->
- ✍️ [The tooling around a workflow platform, for engineers and coding agents](https://sissy.themeli.me/writing/workflow-platform-tooling/), 2026
- ✍️ [Code review is the new bottleneck](https://sissy.themeli.me/writing/ai-code-review-bottleneck/), 2026
- ✍️ [Reusable GitLab CI across many repositories](https://sissy.themeli.me/writing/reusable-gitlab-ci-across-repositories/), 2026
<!-- latest:end -->

[All writing →](https://sissy.themeli.me/writing/)

**Publications**

- 📄 [A study of text representations for Hate Speech Detection](https://link.springer.com/chapter/10.1007/978-3-031-24340-0_32), Springer, 2023. Code in [hate-speech-detection](https://github.com/sissythem/hate-speech-detection)
- 📄 [DARE platform: workflows-as-a-service for e-science on the cloud](https://joss.theoj.org/papers/10.21105/joss.02664.pdf), JOSS, 2020

**Elsewhere**

[sissy.themeli.me](https://sissy.themeli.me) · [About and experience](https://sissy.themeli.me/about/) · [LinkedIn](https://www.linkedin.com/in/sthemeli/) · [Google Scholar](https://scholar.google.com/citations?user=Z617qUsAAAAJ) · Pronouns: she/her

**Outside work**

- 🐧 Free and open-source software: I run Linux day to day and prefer open tools wherever I can
- 🔒 Online privacy: I care about who holds our data, and I try to choose services that respect it
