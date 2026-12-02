# Research Report Delivery

Research Report Delivery is a Codex plugin for designing consulting presentations, reviewing research reports before delivery, and polishing client-facing deliverables. The workflows and installation guide are written in English. The current release is **0.2.0**.

| Skill | Use it to |
| --- | --- |
| `consulting-slide-design` | Create or redesign a consulting deck. Confirm the template and typefaces, compare five palettes tailored to the template, then build and review the deck. |
| `report-preflight-review` | Review a research report in PowerPoint, PDF, or Word and produce an HTML review that points to the exact pages and elements to revise. |
| `research-deliverable-polish` | Improve the wording and readability of Chinese research reports, slides, and Excel workbooks while preserving the findings and how the data was measured. |

The workflows support Chinese-language reports and follow the language specified for each deliverable. For example, you can ask Codex, “Use Research Report Delivery to review this deck before it goes to the client. Show me which pages need changes.”

The repository includes an editable [neutral PowerPoint template](plugins/research-report-delivery/skills/consulting-slide-design/assets/templates/neutral-base.pptx) and [consulting slide examples](plugins/research-report-delivery/skills/consulting-slide-design/references/examples.md). Noto Sans SC Regular and Bold are bundled under the SIL Open Font License. If your chosen typefaces include Nexa for English text and numerals, use a licensed copy on your device or confirm a substitute before production. The optional palette-card script requires Python 3 and Pillow.

## Install

Follow the [setup guide](team-setup/README.md) on each computer where you use Codex. The public repository provides the **Research Delivery Team** marketplace (`research-delivery-team`) and the **Research Report Delivery** plugin (`research-report-delivery`). You need to sign in to Codex. You can install and refresh the plugin without a GitHub account or repository invitation.

To install directly from Codex, send this prompt:

> Install Research Report Delivery from https://github.com/li00yang/research-delivery-plugin using the main branch. Follow team-setup for my operating system and verify that presentation design, report preflight review, and research deliverable polishing are available.

## Release updates

Update the workflows or assets in this repository, increment the version in [the plugin manifest](plugins/research-report-delivery/.codex-plugin/plugin.json), and merge the changes into `main`. Keep the marketplace and plugin IDs stable. Refresh the marketplace on a test installation and verify the changed workflow in a new Codex chat using a sample deliverable.

The team setup scripts schedule a marketplace refresh for the current user at login and daily at 10:00 a.m. local time. Updates require an internet connection to reach the public repository. For an immediate refresh, run:

```sh
codex plugin marketplace upgrade research-delivery-team
```

Open a new Codex chat after the refresh. See the [team setup guide](team-setup/README.md#check-for-updates) for verification and troubleshooting.

## License

The original workflows, scripts, and documentation are available under the [MIT License](LICENSE). The bundled Noto Sans SC fonts use the SIL Open Font License 1.1. See the [asset notices](plugins/research-report-delivery/NOTICE.md).
