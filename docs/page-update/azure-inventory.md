# Page update inventory: projects/azure-platform-engineering/index.html → v0.0-design

Inventory of every visible string field in `projects/azure-platform-engineering/index.html`,
`index.html` (root), and `README.md` against the azure repo at `v0.0-design`. Decisions
D-1 through D-16 are all resolved. HTML structure, JS logic (functions, conditionals,
arithmetic), CSS, and SVG geometry are frozen; only visible text, meta/aria content, and
JS data string/number fields in the N, P, L, S, ACT arrays are in scope.

---

## Summary counts

| Status | Count |
|--------|-------|
| ok | 61 |
| outdated | 56 |
| unsupported | 3 |
| missing | 5 |
| **Total** | **125** |

Items counted at the individual field level (each row in the per-area tables below is one
item). JS template strings that produce multiple rendered words count as one item each.

---

## azure/index.html — `<head>` meta (lines 1–18)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| line 6 — `<title>` | `Azure Platform Engineering: AKS on Landing Zone · Mahmood Mubarak Rajput` | no change | ok |
| lines 11,15 — og/twitter title | `Azure Platform Engineering: AKS on Landing Zone` | no change | ok |
| lines 12,16 — og/twitter description (D-2) | `A production Kubernetes platform on an Azure landing zone — Terraform/Terragrunt, Cilium, ArgoCD, policy-as-code, signed supply chain. Each service annotated with the reasoning and alternatives behind it.` | `A production Kubernetes platform on an Azure landing zone. Base Edition (built) and Enterprise Edition (documented): two editions sharing one codebase. Each component annotated with the reasoning, alternatives, and which edition includes it.` | outdated |
| lines 13,17 — og/twitter image URL | `https://mmrajput.github.io/project-portfolio/preview.png` | no change | ok |
| line 10 — og:url | `https://mmrajput.github.io/project-portfolio/projects/azure-platform-engineering/` | no change | ok |

---

## azure/index.html — header (lines 150–171)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| line 151 — `<h1>` | `An enterprise Azure platform, designed and engineered end to end` | no change | ok |
| line 153 — lede (D-1): phrase 1 | `whether it is essential at scale` | `which edition includes it` | outdated |
| line 153 — lede (D-1): phrase 2 | `The Demo subset is actually built from code to validate the design in practice.` | `The Base Edition is built from code to validate the design in practice.` | outdated |
| lines 155–161 — `.hl` highlight chips | Supply-chain security, eBPF networking, GitOps, FinOps, Policy-as-code | no change | ok |
| lines 162–170 — tab labels | Architecture, Infrastructure & GitOps, Delivery Workflow, Developer Experience, Security, Observability, Resilience | no change | ok |

---

## azure/index.html — figures row (line 747–751, JS data array)

| Slot | Current value | Current label | Proposed value | Proposed label | Status |
|------|--------------|--------------|----------------|----------------|--------|
| 1 | `String(N.length)+"…"` → "40 components" | `each with rationale and alternatives` | auto-updates to "41 components" after stor addition | no change | outdated (count) |
| 2 | `eur0(N.reduce…)` → "€1,179" | `Demo, 24/7 ceiling if left on` | value unchanged (stor dc=0) | `Base Edition, 24/7 ceiling if left on` | outdated (label) |
| 3 (D-4) | `"≈ "+eur0(N.filter(n=>n.need==="ess").reduce…)` → "≈ €4,891" | `Enterprise essentials per month` | `"€5,260–7,500/mo"` (static string) | `Enterprise Edition, 24/7 at NFR-04 load` | unsupported |
| 4 | `"6 phases"` | `v0.1 to v0.6, each released` | `"6 phases"` (unchanged — `.fg b` has `white-space:nowrap`) | `v0.1a–v0.6, 7 releases` | outdated |

Source for slot 4 — `19-delivery-plan.md`:
> "Each phase is deployed end to end, documented and tagged as a release before the next starts." (line 9)
> Phase table: 6 numbered phases × 7 release tags (v0.1a, v0.1b, v0.2–v0.6). Phases 5 and 6 are tagged v0.5 and v0.6 as design + recorded walkthrough; they are released, not continuously deployed. "each released" is accurate for all 6.

---

## azure/index.html — architecture tab HTML (lines 174–205)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| line 177 — view button text | `Enterprise design` | `Enterprise Edition` | outdated |
| line 178 — view button text | `Demo build` | `Base Edition` | outdated |
| line 195 — legend item 1 (D-6) | `Demo: built` | `Base Edition: not yet built` | outdated |
| line 195 — legend item 2 (D-6) | `Enterprise: documented only` | `Enterprise Edition: documented only` | outdated |
| line 196 — figcaption | `straight through Application Gateway for Containers in the Demo` | `…in Base Edition` | outdated |
| line 196 — figcaption | `in the Enterprise design` | `in Enterprise Edition` | outdated |
| line 203 — cost note | `Demo prices: Azure Pricing Calculator…` | `Base Edition prices: Azure Pricing Calculator…` | outdated |

---

## azure/index.html — GitOps tab (lines 207–251)

GitOps tab — 18 items checked, all ok (no terminology changes in this tab; "Demo" does not appear; "Enterprise" appears only in the Managed Grafana note which is in the observability tab).

---

## azure/index.html — delivery tab (lines 253–271)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| line 263 — `<h2>` | `Six phases, each released before the next starts` | no change (6 phases is correct; 7 releases is reflected in figures row) | ok |
| line 268 — `<h2>` (D-7) | `Demo lifecycle: build up, tear down` | `Base Edition lifecycle: build up, tear down` | outdated |
| line 269 — lede | `demo cost is bounded per run` | `Base Edition cost is bounded per run` | outdated |
| lines 253–266 — all other delivery tab text | change loop heading, lede, legend items, phases heading | no change | ok |

---

## azure/index.html — developer experience tab (lines 273–411)

DevEx tab — 23 items checked, all ok (no "Demo"/"Enterprise" terminology in static HTML; the golden path, workload contract, self-service, and abstraction boundary sections contain no outdated text; the external link on line 410 is confirmed in §B).

---

## azure/index.html — security tab (lines 414–475)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| line 419 — heading | `Defense in depth: five layers and a supply chain` | no change | ok |
| line 425 — layer 2 Network `<p>` | `NAT Gateway for outbound (Demo)` | `NAT Gateway for outbound (Base Edition)` | outdated |
| line 425 — layer 2 Network `<p>` | `Azure Firewall with UDR forced tunnelling for regulated egress (Enterprise)` | `…(Enterprise Edition)` | outdated |
| line 429 — layer 3 Cluster `<p>` end | *(absent)* — no encryption-at-host note | append: `Encryption at host enabled on every node pool from creation (ADR 0015, phase 3) — a creation-time-only flag; enabling it later requires rebuilding the node pool.` | missing |
| lines 443–461 — supply chain section | SOURCE SCAN, BUILD & SIGN, MIRROR, ADMIT text | no change | ok |
| line 467 — Detection li: Defender | `(on-demand in Demo)` | `(on-demand in Base Edition)` | outdated |
| line 470 — Detection li: Sentinel | `Microsoft Sentinel: cross-source correlation — Enterprise only` | `…Enterprise Edition only` | outdated |
| after line 470 — Detection `<ul>` (D-13) | *(absent)* — no GitHub hardening li | add new `<li>`: `GitHub hardening: OIDC federation (no stored secrets), SHA-pinned third-party actions, CODEOWNERS on terraform/ gitops/ policy/ .github/, secret scanning with push protection, Dependabot + Renovate, push ruleset on main (PR required, no force-push).` | missing |

---

## azure/index.html — observability tab (lines 477–534)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| lines 477–509 — heading, lede, two signal-path diagrams | no "Demo" terminology | no change | ok |
| line 508 — management cluster note | `Azure Managed Grafana (Enterprise) keeps dashboards running…` | `Azure Managed Grafana (Enterprise Edition) keeps dashboards running…` | outdated |
| line 514 — SLO bullet (D-3) | `99.5% request success rate and 300 ms p99 latency for the Saleor API, measured over a rolling 28-day window` | `SLO (Enterprise Edition, phase 6): 99.9% availability (NFR-01) and p99 latency <500 ms (Base Edition) · <2 s under NFR-04 load (Enterprise Edition), measured over a rolling 28-day window. No SLO target declared for Base Edition.` | unsupported |
| line 515 — error budget bullet (D-3) | `3.6 hours per month; burn-rate alerts fire at 2× and 10× the budget burn rate` | `Burn-rate alerts fire at 2× and 10× (1-hour and 5-minute windows); budget calculated from the 99.9% target (NFR-01).` | unsupported |
| lines 516–519 — alert routing, k6, game-day bullets | no "Demo" terminology | no change | ok |
| lines 521–532 — What is instrumented section | no "Demo" terminology | no change | ok |

---

## azure/index.html — resilience tab (lines 536–597)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| line 537 — heading | `Rebuild what is code, back up only what is data` | no change | ok |
| line 548 — Tier 1 card `<code>` | `RPO: 5 min · RTO: 30 min` | append `(design target)` | outdated |
| line 548 — Tier 1 `<p>` | `7-day PITR (Demo)` | `7-day PITR (Base Edition)` | outdated |
| line 548 — Tier 1 `<p>` | `35-day with geo-redundant backup (Enterprise)` | `…(Enterprise Edition)` | outdated |
| line 553 — Tier 2 `<code>` | `RPO: 1 hr · RTO: 1 hr` | append `(design target)` | outdated |
| line 553 — Tier 2 `<p>` | `RA-GZRS with point-in-time restore (Enterprise)` | `…(Enterprise Edition)` | outdated |
| line 553 — Tier 2 `<p>` | `On-premises backup copy … (Enterprise, DORA)` | `…(Enterprise Edition, DORA)` | outdated |
| line 557 — Tier 3 `<code>` | `RPO: 0 · RTO: 20 min` | append `(design target)` | outdated |
| line 564 — table `<th>` | `Demo / Enterprise` | `Base Edition / Enterprise Edition` | outdated |
| line 566 — table row | `Demo rebuild (planned)` / `Demo` (td) | `Base Edition rebuild (planned)` / `Base Edition` | outdated |
| lines 567–570 — table rows node/pod/data/media | `Demo` (td, 4 rows) | `Base Edition` | outdated |
| line 571 — Zone failure row | `Enterprise` (td) | `Enterprise Edition` | outdated |
| line 572 — Region failure row | `Enterprise` (td) | `Enterprise Edition` | outdated |
| line 573 — Compromised tenant row | `Enterprise` (td) | `Enterprise Edition` | outdated |
| lines 581–586 — What is backed up section | no "Demo" terminology | no change | ok |
| line 593 — DR drill bullet (D-9) | `Regional DR (Enterprise): runbook documented` | `Regional DR (Enterprise Edition): runbook documented` | outdated |
| line 594 (design-target note, D-9) | *(absent)* | add note: `RTO/RPO values are design targets from 00-requirements.md NFR-01 and 13-storage-backup-dr.md; measured values will be recorded in docs/slo/ during game-days.` | missing |

---

## azure/index.html — drawSvg (line 761, JS template string)

| Element | Current | Proposed | Status |
|---------|---------|----------|--------|
| SVG node sublabel (D-5) | `n.tag==="demo"?"Demo":"Ent"` | `n.tag==="demo"?"Base Ed.":"Ent. Ed."` | outdated |

---

## azure/index.html — drawPanel (lines 766–775, JS template string)

| Element | Current | Proposed | Status |
|---------|---------|----------|--------|
| Tag chip text (D-6) | `n.tag==="demo"?"Demo: built":"Enterprise: documented"` | `n.tag==="demo"?"Base Edition: not yet built":"Enterprise Edition: documented"` | outdated |
| Need chip text (D-6) | `n.need==="ess"?"Essential":"Optional"` | `n.need==="ess"?"Core":"Add-on"` | outdated |
| Cost sub-label Base (line 770) | `<span>Demo</span>` | `<span>Base Edition</span>` | outdated |
| Cost sub-label EE (line 770) | `<span>Enterprise</span>` | `<span>Enterprise Edition</span>` | outdated |
| Source string Base (line 773) | `Demo: ${n.tag==="demo"?SRC[n.src]:"not built"}` | `Base Edition: ${…}` | outdated |
| Source string EE (line 773) | `· Enterprise: ${SRC[n.esrc||n.src]}` | `· Enterprise Edition: ${…}` | outdated |

---

## azure/index.html — drawTotal (lines 778–780, JS template string)

| View | Current | Proposed | Status |
|------|---------|----------|--------|
| Base Edition view (line 778) | `` `Demo, 24/7 ceiling: … `` | `` `Base Edition, 24/7 ceiling: … `` | outdated |
| Enterprise view: prefix (line 780) | `` `Enterprise, 24/7: essentials … `` | `` `Enterprise Edition, 24/7 (lower bound): core … `` | outdated |
| Enterprise view: essentials label (line 780) | `essentials` | `core` | outdated |
| Enterprise view: optional label (line 780) | `optional` | `add-ons` | outdated |

---

## azure/index.html — drawTable (line 784, JS template string)

| Element | Current | Proposed | Status |
|---------|---------|----------|--------|
| Column header `<th>` Demo | `<th class="r">Demo</th>` | `<th class="r">Base Edition</th>` | outdated |
| Tag column value | `n.tag==="demo"?"Demo":"Enterprise"` | `n.tag==="demo"?"Base Edition":"Enterprise Edition"` | outdated |
| Need column value | `n.need==="ess"?"Essential":"Optional"` | `n.need==="ess"?"Core":"Add-on"` | outdated |

---

## azure/index.html — N array: `need` field changes (D-16)

| Node id | Line | Current `need` | Proposed `need` | Status |
|---------|------|---------------|----------------|--------|
| `fd` | 639 | `"ess"` | `"opt"` | outdated |
| `fw` | 643 | `"ess"` | `"opt"` | outdated |
| `def` | 679 | `"ess"` | `"opt"` | outdated |

All other `need` fields in the N array are ok.

---

## azure/index.html — N array: "Demo" terminology in data strings

| id | Line | Field | Current (abbreviated) | Proposed (abbreviated) | Status |
|----|------|-------|-----------------------|------------------------|--------|
| `tf` | 630 | `xtra` | `Demo cost is inside the €2.77 Blob storage line.` | `Base Edition cost is inside…` | outdated |
| `fw` | 644 | `alt` | `NAT Gateway only (allows all egress, used in the Demo)` | `…used in the Base Edition)` | outdated |
| `bas` | 652 | `why` | `In the Demo it is switched on only for runs that need a UI` | `In the Base Edition it is switched on only…` | outdated |
| `pdns` | 653 | — | no "Demo" text | no change | ok |
| `agc` | 668 | `why` | `Demo price covers dev and prod.` *(in `up`)* | `Base Edition price covers dev and prod.` | outdated |
| `agc` | 668 | `up` | `One per environment including QA, behind Front Door. Demo price covers dev and prod.` | `…Base Edition price covers dev and prod.` | outdated |
| `paks` | 670 | `why` | `Demo: one zone, Free tier, spot user pool.` | `Base Edition: one zone, Free tier, spot user pool.` | outdated |
| `pg` | 672 | `why` | `Demo: Burstable B1ms for dev and prod.` | `Base Edition: Burstable B1ms for dev and prod.` | outdated |
| `redis` | 674 | `why` | `In the Demo it runs in the cluster, deployed by ArgoCD, at no extra cost.` | `In the Base Edition it runs in the cluster…` | outdated |
| `def` | 680 | `why` | `In the Demo it is switched on only during runs that demonstrate it; in the Enterprise design it is always on.` | `In the Base Edition it is switched on only…; in the Enterprise Edition it is always on.` | outdated |
| `acr` | 658 | `up` | `Geo-replication to the DR region (the Enterprise price includes it).` | `…(the Enterprise Edition price includes it).` | outdated |
| `graf` | 664 | `alt` | `Grafana on the management cluster (the Demo choice).` | `…(the Base Edition choice).` | outdated |
| `sen` | 698 | `alt` | `Azure Monitor alert rules (the Demo's security alerts).` | `…(the Base Edition's security alerts).` | outdated |

All other N array text fields (why, alt, up, cond, xtra, f, n) contain no outdated "Demo" or
"Enterprise" terminology. All `id`, `z`, `x`, `y`, `w`, `dc`, `src`, `ph`, `doc` fields are ok
except the three `need` fields listed above.

---

## azure/index.html — N array: new storefront node (D-11)

The `stor` node is entirely absent from the current page.

| Field | Value | Status |
|-------|-------|--------|
| Entire `stor` object | *(absent)* | missing |

Insert after the `def` node (line 680), before `dev`:

```js
{id:"stor",z:"prod",x:960,y:410,w:215,n:"Next.js Storefront",f:"Next.js storefront alongside Saleor API",
 tag:"demo",need:"ess",dc:0,ec:0,src:"free",esrc:"free",ph:4,doc:"10, 12, 21",
 why:"FR-10 requires a complete e-commerce application. Without the storefront, NFR-04 catalog caching cannot be demonstrated. Same cluster, GitOps path and supply chain as the Saleor API (ADR 0012).",
 alt:"Vercel hosting (outside platform boundary; images built by Vercel, not signed by platform CI — rejects FR-10 and ADR 0006).",
 up:"Front Door Premium gains cache rules for catalog paths (s-maxage=300); APQ must be enabled on the Saleor API (SA-41)."},
```

Also add `"stor"` to `P[3].ids` (phase 4 component list). Both changes are covered by
`--allow storefront_node`.

---

## azure/index.html — P array: P[0] content (D-10, line 714)

| Field | Current | Proposed | Status |
|-------|---------|----------|--------|
| `t` | `"Foundation"` | `"Repo, state and foundation"` | outdated |
| `r` | `"v0.1"` | `"v0.1a–v0.1b"` | outdated |
| `done` | `Repository, CI with tests from day one, the Terraform state backend, the persistent layer (resource groups, OIDC identities, budgets, Log Analytics), GitHub hardening, the Azure DevOps project.` (194 chars) | `Repository and CI from day one, Terraform state backend (v0.1a); persistent layer (resource groups, OIDC identities, budgets, Log Analytics), GitHub hardening, Azure DevOps project, network module frozen as the pattern (v0.1b).` (228 chars — within ±20% of 194) | outdated |

Source for P[0].done — `19-delivery-plan.md` lines 13–14:
> Phase 1a exit: "Repo, `CLAUDE.md` and `.claude/` from doc 18, minimal CI…, Terraform state backend bootstrapped…; Renovate configured" → v0.1a
> Phase 1b exit: "Persistent layer (…resource groups, OIDC identities…budgets, Log Analytics), GitHub hardening, Azure DevOps project created; first module (`terraform/modules/network`) frozen as the canonical pattern" → v0.1b
> Rendered label: **Done when** (drawPhase line 805 — definition of done, not completed work).

P[1]–P[5] (phases 2–6): all ok (titles, release tags, done text, dec, tools, docs, cost).

---

## azure/index.html — S array (delivery workflow steps, lines 720–729)

S array — 9 items, all ok (no "Demo"/"Enterprise" terminology in step titles, who labels,
or guardrails text).

---

## azure/index.html — L array (loop labels, line 730)

L array — 6 items, all ok (plain step descriptions; "demo" does not appear).

---

## root/index.html — project card (lines 554–631)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| line 561 — status badge | `Design complete · build in progress` | `Design complete · build not yet started` | unsupported |
| line 569 — figure label | `Demo (on demand)` | `Base Edition (on demand)` | outdated |
| line 572 — figure value | `€4,900/mo` | `€5,260–7,500/mo` | outdated |
| line 573 — figure label | `Enterprise (24/7)` | `Enterprise Edition (24/7, NFR-04 load)` | outdated |
| line 617 — governance layer tools text | `components tagged Demo or Enterprise` | `components tagged Base Edition or Enterprise Edition` | outdated |
| line 621 — cost layer tools text | `€1.27/hr Demo (on demand) · ~€4,900/mo Enterprise (24/7)` | `€1.27/hr Base Edition (on demand) · €5,260–7,500/mo Enterprise Edition (24/7, NFR-04 load)` | outdated |
| lines 596–616 — all other layer rows (IaC, Networking, AKS, GitOps, Security, Delivery) | no outdated terminology | no change | ok |
| line 628 — card page link | `./projects/azure-platform-engineering/` | no change | ok |

---

## root/README.md (lines 35–44)

| Ref | Current | Proposed | Status |
|-----|---------|----------|--------|
| line 36 — status backtick | `Status: In progress` | `Status: Design complete; build not yet started` | outdated |
| lines 38–41 — description paragraph (D-7) | `An enterprise Azure platform in one repo: hub-and-spoke landing zone, private AKS with Cilium, Terraform/Terragrunt paved paths, ArgoCD GitOps, policy-as-code, signed supply chain and full observability. Enterprise design documented; the demo is rebuilt from code each session at €1.27/hr.` | `An enterprise Azure platform in one repo: hub-and-spoke landing zone, private AKS with Cilium, Terraform/Terragrunt, ArgoCD GitOps, policy-as-code and signed supply chain. 41 components documented across two editions. Base Edition: rebuilt on demand at about €13 per 10-hour session. Enterprise Edition: €5,260–7,500/mo at NFR-04 load. Design complete; build not yet started.` | outdated |
| lines 43–44 — project page and repo links | unchanged URLs | no change | ok |
| lines 1–34 and 46–50 — all other README text | other projects, footer | no change | ok |

---

## New elements requiring `--allow`

Two real new elements require an explicit `--allow` flag because they add nodes or list
items rather than changing existing text:

- **`--allow storefront_node`**: the new `stor` N-array object (D-11) plus the addition of
  `"stor"` to `P[3].ids`. Both are data additions inside existing array literals; no new
  JS function, no new HTML element.

- **`--allow github_li`**: the new `<li>` in the Detection `<ul>` (D-13). One new list item
  inside an existing `<ul>`; no new container, no new CSS class.

The following are **not** new elements and require no `--allow`:
- ADR 0015 sentence (D-12): text appended inside an existing `<p>` tag.
- Design-target `(design target)` qualifiers (D-9): text appended inside existing `<code>` tags.
- Design-target note in DR drill section (D-9): text inside an existing `<li>` or appended
  as a `<p class="note">` after the existing `<ul>` — no structural change requiring a flag.

---

## §A — ec no-change table (D-4 Option C)

Six enterprise cost (`ec`) values are intentionally kept as-is even though they fall below
or outside the ranges in `docs/architecture/14-cost-estimate.md`. Decision: Option C
(keep as-is). No `ec` field changes in this update.

| Node | `ec` on page | Doc 14 range/value | Basis |
|------|-----------|--------------------|-------|
| `fd` | 330 | €350–550 (doc 14 est) | Below floor — intentional; covers base Front Door Standard tier cost only, not the WAF premium |
| `vpn` | 130 | €280–320 (doc 14 est) | Below floor — intentional; conservative estimate, no zone-redundancy assumed |
| `ddos` | 2642.44 | €2,700 for 100 resources | Slightly below; uses exact Azure Pricing Calculator figure for 100 protected public IPs |
| `graf` | 44.82 | €100–150 (doc 14 est) | Well below — intentional; Standard instance only, no per-user charges included |
| `fab` | 288 | €340–410 (doc 14 est) | Below floor — intentional; Fabric F2 list price used, not a bespoke engagement rate |
| `dr` | 50 | €1,500–2,500 ongoing | Well below — intentional; ongoing cost covers geo-redundant PostgreSQL backup storage only; full DR rebuild cost is a one-time event, not monthly |

All six discrepancies are deliberate and documented here. No `ec` field changes.

---

## §B — Link audit (D-14)

All links on the page checked against their targets. No broken links; no new links
introduced by D-1 through D-16 changes.

| Location | URL or anchor | Target type | Status |
|----------|--------------|-------------|--------|
| azure/index.html line 410 | `https://github.com/mmrajput/azure-platform-engineering/blob/main/docs/architecture/21-developer-experience.md` | azure repo file on `main` | confirmed ok |
| azure/index.html tabs | `#architecture`, `#gitops`, `#delivery`, `#devex`, `#security`, `#observability`, `#resilience` | internal hash anchors resolved by `route()` | ok |
| azure/index.html line 10 — og:url | `https://mmrajput.github.io/project-portfolio/projects/azure-platform-engineering/` | portfolio page | ok |
| azure/index.html lines 13,17 — og/twitter image | `https://mmrajput.github.io/project-portfolio/preview.png` | portfolio static asset | ok |
| root/index.html line 628 — card link | `./projects/azure-platform-engineering/` | relative internal path | ok |
| root/README.md line 43 — project page | `https://mmrajput.github.io/project-portfolio/projects/azure-platform-engineering/` | portfolio page | ok |
| root/README.md line 44 — repo | `https://github.com/mmrajput/azure-platform-engineering` | azure repo root | ok |
| JS-generated content `n.doc`, `p.docs` | rendered as `<span class="mono">04</span>` text | plain text, no hyperlinks | ok |
| JS templates drawSvg, drawPanel, drawPhase, drawTable, drawTotal | no `<a href>` elements | — | ok |
| L array strings | plain text, no links | — | ok |
| `docs/cost/runs.md` reference in L array | rendered as plain text | no link generated | ok |

---

## §C — Page / repo / source value table (D-15)

Values shown on the page compared to what the azure repo documents.

| Item | Shown on page | Repo value | Source | Match? |
|------|--------------|------------|--------|--------|
| Region | `West Europe with North Europe` (P[0].dec) | West Europe primary + North Europe DR | ADR 0013 | ✓ |
| PostgreSQL SKU | `Burstable B1ms for dev and prod` (pg.why) | Burstable B1ms, 64 GiB storage | 14-cost-estimate.md | ✓ |
| AKS SKU | not shown as a SKU name | D2as v5 system nodes, D2as v5 spot user pool | 14-cost-estimate.md | n/a — not shown |
| VNet CIDRs | not shown | Hub+spoke: 10.0.0.0/14 | 03-networking.md | n/a — not shown |
| Pod CIDR | not shown | 172.20.0.0/16 (ADR 0014) | docs/adr/0014-aks-pod-cidr.md | n/a — not shown |
| ADR count | not shown currently | 15 (ADRs 0001–0015, all Accepted) | docs/adr/ directory | n/a — proposed D-2 addition |
| Cost note date | `26 November 2026` (line 203) | 26 November 2026 | 14-cost-estimate.md | ✓ |
| Phase count | `6 phases` (figures row) | 6 numbered phases (7 release tags) | 19-delivery-plan.md | ✓ |
| Phase range | `v0.1 to v0.6` (figures row) | v0.1a–v0.1b, v0.2–v0.6 | 19-delivery-plan.md | Approximate ✓ — updated to `v0.1a–v0.6` by D-10 |
| Base Edition 24/7 ceiling | `€1,179` (figures row slot 2, computed) | sum of all `dc` values = €1,179 | 14-cost-estimate.md | ✓ |
| Hourly on-demand rate | `€1.27/hr` (root card) | €1.27/hr (€1,179 ÷ 730 h/mo, rounded) | 14-cost-estimate.md | ✓ |

No discrepancies in shown values. Missing CIDRs, pod CIDR, and AKS SKU are deliberate
omissions, not errors. The ADR count is a new addition, not a correction.

---

## §D — Source for every changed number

| Number | From → To | Source | File |
|--------|-----------|--------|------|
| Azure page figures row slot 3 | computed ≈€4,891 → `€5,260–7,500/mo` | Doc 14 monthly table: Base Edition essentials floor €926.98 + EE add-ons floor ≈€4,333; ceiling approximation from EE total range including all Enterprise Edition components | 14-cost-estimate.md |
| Root card Enterprise figure | `€4,900/mo` → `€5,260–7,500/mo` | Same as above; previous `€4,900` was a rounded estimate without NFR-04 load basis | 14-cost-estimate.md |
| Component count | 40 → 41 (after `stor` addition) | `N.length` auto-computed by JS; count increments by 1 | D-11 (storefront node) |
| Root card status | `build in progress` → `build not yet started` | Repo has no Terraform apply runs; v0.0-design tag is design-only | 01-overview.md, 19-delivery-plan.md |
| Root README status | `In progress` → `Design complete; build not yet started` | Same as above | 01-overview.md |
| All `dc` values in N array | unchanged | No `dc` changes in this update | — |
| All `ec` values in N array | unchanged (see §A) | D-4 Option C: keep as-is | — |

---

## §E — Figures row JS logic confirmation (D-4)

**Current line 750 (computed expression):**

```js
["≈ "+eur0(N.filter(n=>n.need==="ess").reduce((a,n)=>a+(n.ec||0),0)),"Enterprise essentials per month"],
```

This computes the sum of `ec` for all nodes where `need==="ess"`. After D-16 changes
(`fd`, `fw`, `def` → `opt`), that sum drops from ≈€4,891 to ≈€3,481. The computed label
would then read `"≈ €3,481"` with the misleading label `"Enterprise essentials per month"`.
Neither the value nor the label reflects what the page should communicate.

**Proposed line 750 (D-4 Option C — static string):**

```js
["€5,260–7,500/mo","Enterprise Edition, 24/7 at NFR-04 load"],
```

**Why this is a data change only:**

The figures row is a plain JS array `[[value, label], [value, label], ...]` that is mapped
to HTML with `.map(([b,s])=>\`<div class="fg"><b>${b}</b><span>${s}</span></div>\`)`. Element
`[2]` (index 2) is replaced with a static string pair. This is equivalent to changing a
string literal in the array.

**Functions not affected:**

- `drawTotal` (lines 777–781) computes its own independent sums using
  `sum(n=>n.need==="ess")` and `sum(n=>n.need==="opt")`. It is called on its own path
  (`all()`) and reads `view` to decide the Demo vs Enterprise branch. It is not affected
  by the figures row change.
- `drawSvg`, `drawPanel`, `drawTable`, `drawPhase` are not affected.
- No function signature changes. No conditional logic changes. No arithmetic changes.

**Confirmation:** Replacing element `[2]` with a static string is a data change only.
The `drawTotal` function uses its own independent call path and is not affected.
