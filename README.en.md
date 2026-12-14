# ISLANDO · Full-stack web development and tools for coding agents

[简体中文](README.md) · [日本語](README.ja.md) · **English**

I take web projects from requirements and interface design through frontend and backend development, deployment, and ongoing maintenance. My work spans 3D product customization, e-commerce, and cross-border trade. Several of these sites are in production today.

## Websites and business applications

I’ve omitted company names, site URLs, and internal data from these project descriptions.

### 3D product configurator · Three.js, WebGL, Firebase Hosting

Customers can choose packaging materials and colors, upload a logo, and drag it into place on a 3D model. The quote request automatically includes their selections, so they don’t have to describe the design all over again.

I kept the quoting flow independent of the renderer. Customers on devices without WebGL can still select specifications and request a quote. I also automated deployments to Firebase Hosting with GitHub Actions.

### Online store and order management · Next.js, TypeScript, React

I built product search, wishlists, checkout, and an order management interface. At checkout, the server retrieves current prices from the catalog and calculates the total using quantities, shipping, tax, and coupon discounts. An outdated price in the customer’s cart won’t carry over to the order.

### Other web projects

- **Multilingual automotive services website** · I built localized pages with Next.js and next-intl. The site validates and records vehicle preferences and purchase requirements, then emails the team. A dashboard shows quotation and confirmation status for each inquiry.
- **B2B wholesale website** · I built a catalog organized by brand, saved products, and a bulk quote request form. The confirmation page, database record, and notification email share one reference number so staff can match requests across channels.
- **AI-assisted prospecting tool** · I brought prospect search, website research, fit scoring, and email drafting into one workspace. Staff can review each draft and request revisions before deciding whether to send it.

## Public projects · Tools for coding agents

| Project | Question | Tools |
| --- | --- | --- |
| [Whiplash](https://github.com/qw1840317740/whiplash) | How can I check an agent’s claim that the work is done? | Python, Claude Code, Codex, GitHub Actions |
| [Branch Map](https://github.com/qw1840317740/branch-map) | After exploring several options, how can I recover the reasoning behind a decision? | Python, Graphviz, JavaScript, Markdown |

### Whiplash · Run an acceptance check before the agent stops

For a bug fix, I can specify a regression test as the acceptance check. When the agent tries to finish, a Stop hook checks the task list and runs the configured command. Even if every box is checked, a failing test prompts the agent to keep working.

**Which session should get that prompt?** One session might be fixing tests while another edits CSS in the same directory. Codex lists installed tools in multiple sessions. Matching the word `whiplash` alone could interrupt the CSS edit.

The regression test gives three sessions separate transcripts and checks which one can claim a task started from the terminal.

| Transcript | Expected behavior |
| --- | --- |
| Only discusses CSS | Let the session finish and leave the task unassigned |
| Includes the automatically listed Whiplash description | Let the session finish and leave the task unassigned |
| Runs `whiplash.py status` with work still on the checklist | Assign the task to this session and prompt it to continue |

[Session logic](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [Regression test](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [CI history](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)

### Branch Map · Pick up a decision where you left off

With four weeks to test demand for a quote management tool, what would you try first? Build a web importer, organize old quotes by hand, or ask customers to fill out a spreadsheet?

In [this example](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-map.md), customers will share old quotes but resist filling out a long form. The spreadsheet becomes an internal tool for comparing fields. The team will start building the importer if at least four of five sample quotes fit the same set of fields.

Branch Map gives each option a stable ID and saves the evidence and decision criteria in Markdown. A new session can return to the manual review branch and pick up the field comparison.

**The live preview should change while earlier chat images stay intact.** The renderer generates PNG and SVG from one model and uses a content hash to identify each revision. Chat messages reference versioned snapshots. The preview reads from stable filenames. Writing each file to a temporary location before replacing it keeps the browser from reading a partial image.

[Rendering and snapshots](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L62-L98) · [Full walkthrough](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)
