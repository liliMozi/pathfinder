<div align="center">

<img src="assets/hero-pathfinder.png" alt="Pathfinder — Coordinates into expert latent space" width="100%" />

# Pathfinder

**Unlock the practitioner inside the model — even in fields you know nothing about.**

**English** · [简体中文](README.zh-CN.md) · [How It Changes an Answer](#how-it-changes-an-answer) · [One-Shot Case Study](#one-shot-in-the-wild-one-casual-sentence-to-a-5800-character-short-story) · [Install](#installation) · [The 64 Field Guides](#the-map)

</div>

---

## If You Aren't an Expert, How Do You Unlock the Expert Inside the Model?

There is a persistent story people tell about Claude and other frontier models: *the model quietly adjusts its intelligence to match the person talking to it.*

Watch a master baker, an appellate lawyer, or a distributed-systems engineer sit down in front of the exact same model you use. With two plain sentences and zero prompt tricks, they get back an answer so sharp it reads like a colleague with twenty years in the trade. Then an intelligent layperson asks those *same weights* why their bread came out dense, whether a contract clause can hurt them, or whether an A/B test is ready to ship — and gets back a polite, surface-level encyclopedia summary.

**What separates those two answers is geometry in latent space.**

During training, a language model absorbs two very different worlds: millions of casual web pages where people speak loosely, and dense pockets of practitioner discourse — clinical rounds, appellate briefs, engineering postmortems, culinary science. Those two worlds live in **different neighbourhoods of latent space**, and the framing of your question is the switch between them.

When an expert asks a question, they naturally drop three or four load-bearing concepts:

- A **dense loaf of bread** turns on **hydration, gluten development, proofing, and the windowpane test**.
- A **questionable contract clause** opens with **jurisdiction, void vs. voidable, contract formation, and boilerplate indemnity**.
- A **doubled A/B test metric** hinges on **base rates, absolute vs. relative risk, confidence intervals, and multiple comparisons**.

**Those terms act as coordinates.** They pull attention out of the noisy average of the open web and drop it straight into the specialist manifold — where hard-won distinctions, named methods, and classic failure modes already sit waiting in the weights.

**Here is the catch: nobody commands fifty-four disciplines.**

A staff engineer still has to sign a commercial lease; an appellate lawyer bakes sourdough on Sunday; a founder has to make sense of a clinical trial. The moment you step off your home turf, you lose the coordinates — and your agent quietly downshifts with you.

**Pathfinder is the missing coordinate book.**

Before your agent answers an everyday-worded or unfamiliar question, Pathfinder routes it through a **380-word** Dewey Decimal map to **one to three one-screen field guides** (~360 words each) capturing how a real practitioner in that discipline frames problems: the **key ideas**, the **distinctions experts make**, the **named methods** they reach for, and the **classic traps** outsiders walk into. Your agent reframes the problem inside expert latent space first — and answers you in plain words.

<img src="assets/latent-unlock.png" alt="Casual phrasing stays on the surface; practitioner coordinates illuminate deep latent structure" width="100%" />

---

## How It Changes an Answer

When a question arrives in everyday words or crosses disciplines, Pathfinder loads only the exact mental models needed before reasoning:

| What you ask in everyday words | Guides loaded | What changes inside the agent's reasoning |
| :--- | :--- | :--- |
| *"Why does my homemade bread come out dense?"* | [`cooking`](domains/600-technology/cooking.md) | Diagnoses **hydration and proofing**, **gluten development** (*autolyse*, *windowpane test*), and **weight vs. volume** (grams over cups); checks classic traps like under-kneading or over-proofing. |
| *"Is this contract clause enforceable — and should I sign?"* | [`law`](domains/300-social-sciences/law.md), [`judgment-and-decisions`](domains/100-philosophy-psychology/judgment-and-decisions.md) | Splits two distinct fields hidden in one sentence. Under **law**: asks **jurisdiction** first, checks **contract formation** and **void vs. voidable**, inspects boilerplate indemnity/arbitration clauses, and separates **legal information vs. legal advice**. Under **decisions**: weighs **reversible vs. irreversible** commitment, **opportunity cost**, and runs a **pre-mortem**. |
| *"Conversions doubled in our A/B test (`p = 0.04`). Ship it?"* | [`statistics-and-probability`](domains/500-science/statistics-and-probability.md) | Separates **statistical vs. practical significance** and **relative vs. absolute risk** (*"from 1% to 2%"* is *"doubled"*); asks for the **confidence interval** and **effect size**; checks **multiple comparisons**, **p-hacking**, and **regression to the mean**. |
| *"Players quit our indie game after twenty minutes."* | [`game-design`](domains/700-arts-recreation/game-design.md), [`software-engineering`](domains/000-computing-information/software-engineering.md) | Examines the **core loop**, **depth vs. complexity**, and **difficulty vs. punishment**; reaches for silent **playtesting** and **telemetry**; checks traps like tutorial walls of text or polishing before the core loop is fun. |

---

## One-Shot in the Wild: One Casual Sentence to a 5,800-Character Short Story

<div align="center">

<a href="https://lilimozi.github.io/pathfinder/examples/same-age/en/">
  <img src="assets/oneshot-same-age-en.png" alt="One-shot showcase: a single casual sentence produces the typeset short story The Same Age" width="100%" />
</a>

**[📖 Read the live typeset story in English (*The Same Age*) →](https://lilimozi.github.io/pathfinder/examples/same-age/en/)** · **[📖 阅读中文原版《同岁》→](https://lilimozi.github.io/pathfinder/examples/same-age/)**  
<sub>Raw single-file HTML: <a href="examples/same-age/en/index.html">English</a> · <a href="examples/same-age/index.html">中文</a></sub>

</div>

The entire prompt was a single unpolished sentence in Chinese — *"Write me a damn good short story and put it on my desktop"* (`帮我写一个非常牛逼的小说放在桌面上`) — with zero genre, zero outline, and zero style instructions. With `pathfinder` active, the agent routed the request through [`storytelling-and-fiction`](domains/800-literature/storytelling-and-fiction.md) alongside [`astronomy`](domains/500-science/astronomy.md) and delivered *Same Age* (`同岁`), a 5,800-character sci-fi epistolary story typeset as a standalone book-grade HTML page:

- **The premise**: At twenty-five, a daughter boards a shortcut vessel to Vega, 25 light-years away, leaving her fifty-year-old mother on Earth. Ships take shortcuts; light obeys the speed limit. Because light-mail takes twenty-five years to cross the gap, the letter the mother wrote at twenty-six arrives on the daughter's twenty-sixth birthday — keeping mother and daughter the exact "same age" across fifty-four years of letters, until the mother stops at seventy-nine and the daughter keeps opening her pre-paid letters alone to age one hundred.
- **Practitioner craft unlocked**: **Goal, conflict, and stakes** compress into pure light-speed delay; every early plant — a fountain-pen cap at age one, a crumpled *"I hate you"* note in a school uniform pocket, two unread syllables mouthed at the boarding gate, a retirement thermos — pays off decades later (**setup and payoff**); emotion lives in **subtext** and **scene vs. summary** pacing, grounded in real astronomical detail (Vega's 25.04-light-year distance and 274 km/s equatorial spin).

---

## Context Economy: 380 Words Instead of 23,000

<img src="assets/context-cabinet.png" alt="One card pulled from sixty-four — progressive context loading without prompt bloat" width="100%" />

Stuffing every discipline's mental models into a permanent system prompt would burn tens of thousands of tokens and dilute attention on every turn. Pathfinder uses **two-level progressive disclosure**:

- **Full library on disk**: **64 field guides** (~23,150 words across 10 classes), kept on disk until needed.
- **Always-loaded routing map ([`SKILL.md`](SKILL.md))**: **~380 words** (a single screen).
- **Pulled per task**: **1 guide** (~360 words on average), or **up to 3 guides** via `Related:` bridges when a task spans disciplines.

### The Five-Step Workflow

1. **Name the underlying field.** Look past everyday phrasing to identify the discipline that actually governs the problem.
2. **Pick from the map.** Load the closest subdomain guide, falling back to that class's `overview.md` when no subdomain fits.
3. **Follow `Related:` bridges sparingly.** Cross-disciplinary tasks follow a file's `Related:` header up to **three files total**.
4. **Reframe, then reason.** Restate the problem internally in the field's terms, apply its distinctions, choose a named method, and check classic traps.
5. **Answer in plain words.** Introduce a specialist term only when it carries the answer or gives the reader an exact search handle, explaining it briefly along the way.

---

## Installation

Pathfinder is pure Markdown with zero runtime dependencies and follows the standard [`SKILL.md`](SKILL.md) directory convention. The `scripts/`, `tests/`, and `.github/` directories are optional development tooling for contribution checks; the skill itself needs none of them.

### Codex, Antigravity, Cursor, OpenCode (`~/.agents/skills`)

```sh
# User-wide (available across every project)
git clone https://github.com/liliMozi/pathfinder.git ~/.agents/skills/pathfinder

# Or project-scoped (checked into a single workspace)
git clone https://github.com/liliMozi/pathfinder.git .agents/skills/pathfinder
```

### Claude Code (`~/.claude/skills`)

```sh
# Personal skill
git clone https://github.com/liliMozi/pathfinder.git ~/.claude/skills/pathfinder

# Or project skill
git clone https://github.com/liliMozi/pathfinder.git .claude/skills/pathfinder
```

### Custom Agents

Point your agent's instructions or skill loader at [`SKILL.md`](SKILL.md) with file-read access to `domains/<folder>/<name>.md` relative to the skill root.

---

## The Map

The ten top-level folders follow the **Dewey Decimal main classes (`000`–`900`)** — a top-level partition of human knowledge librarians settled long ago. Inside each class, the **54 subdomains** follow the questions people actually bring to an agent in daily work and life. Every class also carries an `overview.md` fallback.

| Class | Domain & Overview | Subdomains |
| :--- | :--- | :--- |
| **`000`** | **Computing & Information**<br>[`overview`](domains/000-computing-information/overview.md) | [`ai-and-machine-learning`](domains/000-computing-information/ai-and-machine-learning.md) · [`computer-systems-and-networks`](domains/000-computing-information/computer-systems-and-networks.md) · [`cybersecurity`](domains/000-computing-information/cybersecurity.md) · [`data-and-databases`](domains/000-computing-information/data-and-databases.md) · [`journalism-and-media`](domains/000-computing-information/journalism-and-media.md) · [`research-and-sources`](domains/000-computing-information/research-and-sources.md) · [`software-engineering`](domains/000-computing-information/software-engineering.md) |
| **`100`** | **Philosophy & Psychology**<br>[`overview`](domains/100-philosophy-psychology/overview.md) | [`ethics`](domains/100-philosophy-psychology/ethics.md) · [`judgment-and-decisions`](domains/100-philosophy-psychology/judgment-and-decisions.md) · [`knowledge-and-evidence`](domains/100-philosophy-psychology/knowledge-and-evidence.md) · [`logic-and-argument`](domains/100-philosophy-psychology/logic-and-argument.md) · [`psychology`](domains/100-philosophy-psychology/psychology.md) |
| **`200`** | **Religion**<br>[`overview`](domains/200-religion/overview.md) | [`study-of-religion`](domains/200-religion/study-of-religion.md) · [`world-religions`](domains/200-religion/world-religions.md) |
| **`300`** | **Social Sciences**<br>[`overview`](domains/300-social-sciences/overview.md) | [`economics`](domains/300-social-sciences/economics.md) · [`education-and-learning`](domains/300-social-sciences/education-and-learning.md) · [`finance-and-investing`](domains/300-social-sciences/finance-and-investing.md) · [`law`](domains/300-social-sciences/law.md) · [`politics-and-government`](domains/300-social-sciences/politics-and-government.md) · [`sociology-and-culture`](domains/300-social-sciences/sociology-and-culture.md) |
| **`400`** | **Language**<br>[`overview`](domains/400-language/overview.md) | [`language-learning`](domains/400-language/language-learning.md) · [`linguistics`](domains/400-language/linguistics.md) · [`translation`](domains/400-language/translation.md) |
| **`500`** | **Science**<br>[`overview`](domains/500-science/overview.md) | [`astronomy`](domains/500-science/astronomy.md) · [`biology`](domains/500-science/biology.md) · [`chemistry`](domains/500-science/chemistry.md) · [`earth-and-climate`](domains/500-science/earth-and-climate.md) · [`ecology-and-environment`](domains/500-science/ecology-and-environment.md) · [`mathematics`](domains/500-science/mathematics.md) · [`physics`](domains/500-science/physics.md) · [`statistics-and-probability`](domains/500-science/statistics-and-probability.md) |
| **`600`** | **Technology & Applied Fields**<br>[`overview`](domains/600-technology/overview.md) | [`accounting`](domains/600-technology/accounting.md) · [`cooking`](domains/600-technology/cooking.md) · [`engineering`](domains/600-technology/engineering.md) · [`home-repair-and-construction`](domains/600-technology/home-repair-and-construction.md) · [`management-and-strategy`](domains/600-technology/management-and-strategy.md) · [`marketing`](domains/600-technology/marketing.md) · [`medicine`](domains/600-technology/medicine.md) · [`medicines-and-pharmacology`](domains/600-technology/medicines-and-pharmacology.md) · [`mental-health`](domains/600-technology/mental-health.md) · [`nutrition-and-fitness`](domains/600-technology/nutrition-and-fitness.md) |
| **`700`** | **Arts & Recreation**<br>[`overview`](domains/700-arts-recreation/overview.md) | [`architecture`](domains/700-arts-recreation/architecture.md) · [`design`](domains/700-arts-recreation/design.md) · [`film-and-video`](domains/700-arts-recreation/film-and-video.md) · [`game-design`](domains/700-arts-recreation/game-design.md) · [`music`](domains/700-arts-recreation/music.md) · [`photography`](domains/700-arts-recreation/photography.md) |
| **`800`** | **Literature & Rhetoric**<br>[`overview`](domains/800-literature/overview.md) | [`literary-analysis`](domains/800-literature/literary-analysis.md) · [`poetry`](domains/800-literature/poetry.md) · [`storytelling-and-fiction`](domains/800-literature/storytelling-and-fiction.md) · [`writing-and-rhetoric`](domains/800-literature/writing-and-rhetoric.md) |
| **`900`** | **History & Geography**<br>[`overview`](domains/900-history-geography/overview.md) | [`geography`](domains/900-history-geography/geography.md) · [`history`](domains/900-history-geography/history.md) · [`travel`](domains/900-history-geography/travel.md) |

---

## Repository Layout & File Anatomy

```text
pathfinder/
├── SKILL.md                      # Routing guide and two-level map (loaded by the agent)
├── README.md                     # English documentation (kept out of agent context)
├── README.zh-CN.md               # Chinese documentation
├── LICENSE                       # MIT License
├── assets/                       # Feathered editorial illustrations
├── examples/                     # Live one-shot output showcase (GitHub Pages)
├── scripts/                      # Optional contributor validator
├── tests/                        # Optional validator tests
├── .github/workflows/            # Optional CI for the validator
└── domains/
    ├── 000-computing-information/
    │   ├── overview.md           # Fallback when no subdomain fits
    │   ├── software-engineering.md
    │   └── ...
    ├── 100-philosophy-psychology/
    └── ... (through 900-history-geography/)
```

Every field guide shares the same four-part skeleton so an agent can absorb a discipline's posture in one screen:

```markdown
# <Field>
Domain: <one of the ten main classes>
Use for: <one line describing the questions this guide serves>
Related: <folder/name of one to three neighbouring guides for cross-field tasks>

## Key ideas
- **Term**: one line on what it means and why it matters.

## Distinctions experts make
- **A vs B**: one line on the split that changes the answer.

## Named methods
- **Method**: one line on what it does or when to reach for it.

## Classic traps
- One line per mistake that non-experts predictably make.
```

Why these four lenses:

- **Key ideas** establish the load-bearing concepts that organize a problem.
- **Distinctions experts make** split pairs that everyday talk lumps together (`risk vs. uncertainty`, `void vs. voidable`, `baking soda vs. baking powder`).
- **Named methods** point to standard, searchable procedures practitioners actually use (`IRAC`, `git bisect`, `pre-mortem`, `OPQRST`).
- **Classic traps** catch the errors generalists walk into before they reach the final answer.

---

## Extending Pathfinder

Contributions that sharpen existing lines or cover high-demand subdomains are welcome. Every file follows four editorial rules:

1. **Every term must earn its place.** Include a concept only when knowing it changes the answer.
2. **One line each.** Once an entry needs a paragraph, the guide starts turning into a textbook.
3. **Standard names only.** Use the exact term a practitioner would type into a search box.
4. **Keep each file near one screen (~350–450 words).** Small enough that loading three files leaves full room for the user's actual task.

Optional contributor check: run `python scripts/validate.py` from the repository root to validate guide structure, `Related:` links, and README counts.

### Adding a Subdomain

1. Copy the skeleton above into `domains/<folder>/<new-name>.md`.
2. Add `<new-name>` to that folder's list in [`SKILL.md`](SKILL.md), and reference it in the `Related:` header of up to three neighbouring files.
3. **Keep the tree to two directory levels.** Split an overgrown file into two sibling subdomains inside the same class folder.
4. Update the Map table and count literals in both `README.md` and `README.zh-CN.md` to include the new subdomain.

---

## Boundaries

Pathfinder shapes **how an agent frames and stress-tests** a problem. Facts, figures, dates, jurisdictions, and safety-critical claims still demand primary sources — along with a clear referral whenever a doctor, lawyer, accountant, or other licensed professional is needed.

## License

Released under the [MIT License](LICENSE).
