# HTML review and supporting records

## Deliverables

By default, deliver one offline HTML report for the user and one compact JSON record that supports follow-up review. Add Markdown only on request or when access to the HTML is limited. Avoid redundant PDFs or archives. Use screenshots to resolve a dispute or identify a precise location. Avoid embedding a second full set of large page images.

The HTML must work without external CDNs, web fonts, or online scripts. Escape report text, quotations, filenames, and JSON as data so they cannot execute as markup or script. Use relative paths for required evidence images and include the small image directory. If a single file is necessary, embed only the compressed detail images actually cited.

## Report structure

1. **Version and conclusions.** Give the exact version, time, page count, numbering convention, scope, and extent of completion. Lead with issues that affect delivery. If none are confirmed, say so.
2. **Counts and filters.** Count required corrections, suggested improvements, and items needing verification. Support lookup by page, category, status, and keyword. Count findings and affected pages separately. A single finding may span multiple pages if every location is listed.
3. **Issue cards.** Sort by urgency or page. Use stable IDs and anchors. Clearly distinguish current content from the proposed revision, side by side or in sequence. Long evidence can collapse. Keep key conclusions visible.
4. **Coverage index.** List every in-scope page, whether its text and rendered appearance were checked, and related issue IDs. Distinguish unreviewed pages, pending source checks, and pages with no new findings. Specify coverage of hidden and skipped pages separately.
5. **Outstanding checks and limitations.** Identify the precise missing material and the impact of its absence.
6. **Decisions and review rounds.** Record user decisions, changes, verification, and withdrawn false positives only when they occur.

Use restrained colors, clear Chinese typographic hierarchy, and generous line spacing on both desktop and mobile. Supplement status colors with readable labels. Print styles should expand necessary content. Reset filters before printing or explicitly identify the printed scope so hidden results do not disappear inadvertently. Test the HTML functions beyond printing.

## Minimum issue record

| Field | What to record |
|---|---|
| id | A stable identifier that persists through revisions. |
| pages / titles / location | Current page numbers, titles, and precise positions, such as the upper left, lower right, or a named figure. |
| classification | Correction required, suggested improvement, or verification/decision needed. |
| category | For example, claims and evidence, numbers and graphics, quotation attribution, wording, navigation, or visuals. |
| current | Original text in sufficient context, current metric, or current state of the graphic. |
| problem / impact | What is wrong and how it affects comprehension or delivery. |
| recommendation | Replacement wording or a specific object adjustment, including what must be preserved. |
| evidence | Files, questions, pages, or passages actually inspected, with locations. Mark unchecked sources as pending. |
| confidence / unresolved | Strength of the basis for the finding and any missing materials. Avoid spurious numerical precision. |
| status / decision | Pending, original retained by user, changed and awaiting verification, verified, or withdrawn as a false positive. Preserve the substance of the user's decision. |
| verification | Time, actual item checked, and outcome. Leave blank until verification takes place. |

Adapt fields to the task while retaining location, impact, proposed action, and evidence. Group related fields into readable cards.

## Compact JSON structure

Use top-level keys `meta` for version and numbering conventions, `coverage` for page-level coverage, `issues` for individual findings, and `rounds` for rounds actually conducted. Exclude internal evidence paths by default from publicly distributed versions. A local review for the commissioning user may include them within the agreed permissions.

Track decisions, implementation, and verification as distinct states. If HTML supports comments or accept/retain controls, explain where entries are saved and provide a reliable export. Browser localStorage alone is insufficient as a record and cannot demonstrate that the presentation was updated. Deliver interactive controls only after testing them.

## Validate the HTML itself

- Reconcile page mapping, counts, classification totals, issue IDs, and the coverage index with the JSON.
- Test search, filters, anchors, and evidence links using real findings. Verify that long Chinese passages, long quotations, and findings spanning pages display in full.
- Inspect normal desktop and narrow-screen views for table overflow, obscured text, and undersized type. Syntax checks alone cannot establish readability.
- Confirm the main text remains readable offline. Include local evidence files required by links or identify the missing evidence explicitly.
- Link the HTML in the final response and summarize the principal findings, scope, and unfinished checks. Attribute acceptance to the user, client, or external experts only when they have actually given it.
