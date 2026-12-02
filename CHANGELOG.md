# Changelog - dev_standards

All notable changes to the development standards specification and tooling are documented in this file.

## [1.9.0] - 2026-12-03

### Added
- No Dead Parameters rule (§3): every control a user can change acts, in every case; a control that cannot act is hidden or disabled with its reason; computations rerun and caches invalidate on their complete input set, never a hand-maintained subset; a limit is enforced in every mode or labelled as a preference, and the closest result names the broken limit; replaced or ignored typed values say so; a rerun never resets a user-set value; verification by a control sweep per mode and variant; installed clients keep a changed meaning only behind an explicit opt-in.
- Done Definition (§12): every control touched by a change acts in every mode.
- Audio DSP & Acoustics addendum §4 (`STD-ADD-ACOUSTICS-V1.1`): physics-first optimization — physical limits enforced in every strategy, no arbitrary preference defaults, maximum performance within the limits, one criterion per physical quantity across optimizer, sizing, warnings, exports and API, measured impact before changing a criterion.

### Changed
- Synchronized the specification header, identifier, revision history, `VERSION`, and README badge to `1.9.0`.

### Validation
- `git diff --check` passed; checked the `1.9.0` references with `grep`. Application tests were not run because this patch changes documentation only.

## [1.8.0] - 2026-11-30

### Added
- Page Usability rule (§3): no page scrolls in its default or working state at the supported viewports (including the owner's real window); elastic areas take the space actually left, measured and idempotent, with a static fallback; an action gives feedback within about half a second and shows live output in place of what it replaces; starting or ending a run never makes content vanish, jump or go blank; verification by a click-to-result timeline, unused-space check and every user role.
- Streamlit & SaaS addendum §5 (`STD-ADD-STREAMLIT-V1.2`): feedback first and one fixed slot for the run; stale elements (element containers only) and scoping leftover-hiding CSS to a current live element; no widget removal to make room; no empty handoff render; a measuring fit script evaluated in the parent page with a `ResizeObserver`; the caption's hanging 1rem margin; local guest checks via `--secrets.files`.
- UI Visual Restraint addendum §3 (`STD-ADD-UI-RESTRAINT-V1.1`): one-line notes with tooltips and one-line onboarding tips on working screens.

### Changed
- Synchronized the specification header, identifier, revision history, `VERSION`, and README badge to `1.8.0`.

### Validation
- `git diff --check` passed; checked the `1.8.0` references with `grep`. Application tests were not run because this patch changes documentation only.

## [1.7.0] - 2026-10-23

### Added
- Stable UI rule (§3): the interface is never redrawn or resized needlessly. An interaction reruns only what it changes; selection never changes the geometry of charts, tables or panels; details live in contextual windows (tooltips, popovers, dialogs) rather than inline panels that appear and disappear; only actions that leave the view rerun the whole app.
- Streamlit & SaaS addendum §4 (`STD-ADD-STREAMLIT-V1.1`): fragments per interactive region, no `st.rerun()` inside a fragment after a selection, `on_click` + `st.rerun()` for exits, reserved geometry, and browser verification of selection at supported viewports.

### Changed
- Synchronized the specification header, identifier, revision history, `VERSION`, and README badge to `1.7.0`.

### Validation
- `git diff --check` passed; checked the `1.7.0` references with `grep`. Application tests were not run because this patch changes documentation only.

## [1.6.0] - 2026-10-07

### Added
- Secrets, External Actions & User Data (§18): no committed secrets and rotation on leak; explicit per-action authorization for deploy, publish, push, messaging, payments and shared/production changes; preservation of user data and persisted formats. Added to the done definition and as Rule 5 of the `AGENTS.md` template.
- UI Visual Restraint addendum (`addenda/UI_VISUAL_RESTRAINT.md`): one accent reserved for primary action, focus, selection and data; one neutral gray token ramp; no gradients, glows, pulsing animations, hover lift or backdrop blur; quiet calls to action and copy; a usable phone first screen with fully collapsing drawers; browser-based visual verification and a grep-able regression scan. Referenced from §15, the README and the `AGENTS.md` template.

### Changed
- Branching (§1): a dedicated branch per change is no longer mandatory. Projects declare a trunk-based or task-branch model; task branches remain required for multi-day, data/migration, billing/account/security and result-changing work and for experiments. Updated the `AGENTS.md` template.
- `scripts/sync_standards.py` now synchronizes the project's addenda, refuses to downgrade a newer local edition, and detects locally edited copies at the same version (exit codes 0/2/3/4).
- §11 no longer names another agent's edit tools; §0 accepts an explicit non-default documentation layout.
- The sync check is now mandatory at the start of every session (previously "new major task"): synchronize the core and declared addenda when the canonical version is newer, read them, and check the planned work for compliance. Projects should enforce it with a session-start hook; local edits to the standard are not a substitute for canonical changes.
- Synchronized the specification header, identifier, revision history, `VERSION`, and README badge to `1.6.0`.

### Validation
- `git diff --check` passed; checked the new addendum links and `1.6.0` references with `grep`; exercised `sync_standards.py` on an empty target (exit 2 → sync → exit 0), a locally edited addendum (exit 3, overwrite refused) and a newer local edition (exit 4). Application tests were not run because this patch changes documentation only.

## [1.5.0] - 2026-09-29

### Added
- The antirez Style (§17): mandatory minimalism, near-zero dependencies, efficiency, and zero complexity, inspired by Salvatore Sanfilippo (antirez), creator of Redis. Four pillars (antirez minimalism, antirez zero dependencies, antirez efficiency, antirez zero complexity), ten antirez rules of code, and antirez application and review criteria.
- A prominent antirez style mandate callout at the top of `GOLDEN_STD.md` and a new ``Rule 4: antirez style`` in the `AGENTS.md` template so AI agents never forget the name **antirez**.
- An **antirez style reminder** repeating the core directive (minimalism, near-zero dependencies, efficiency, zero complexity) at the head of every substantive section (§0–§16) and every addendum, plus explicit antirez style obligations in the agent operating rules (§11) and the done definition (§12), so the directive is re-acquired wherever an agent reads.

### Changed
- Synchronized the specification header, identifier, revision history, `VERSION`, and README badge to `1.5.0`.

### Validation
- `git diff --check` passed; reviewed the new §17 and the antirez style cross-references in `GOLDEN_STD.md`, `README.md`, and `templates/AGENTS.md.template` with `rg`. Application tests were not run because this patch changes documentation only.

## [1.4.0] - 2026-09-15

### Added
- Source of Truth & Generated Artifacts (§16): projects must declare hand-editable versus generated artifacts; hand-edited generated artifacts become the source of truth and must not be overwritten wholesale unless regeneration is explicitly requested.
- Mandatory snapshot before modifying a declared source of truth, verification after the change, and a drift report (live versus freshly generated output) before any authorized regeneration.

### Changed
- Extended the `AGENTS.md` template with a source-of-truth rule and synchronized the specification header, identifier, revision history, `VERSION`, and README badge to `1.4.0`.

### Validation
- `git diff --check` passed; version references checked across `GOLDEN_STD.md`, `README.md`, `VERSION`, and this changelog. Application tests were not run because this patch changes documentation only.

## [1.3.2] - 2026-09-10

### Changed
- Require module documentation review after each patch, with edits only for missing or inaccurate information.
- Keep reusable test procedures in module docs and individual execution outcomes in patch reports or PRs.
- Scale local validation to impact; retain full-suite checks before integration or application release, including CI on the final code state.
- Use task branches with a project-defined integration target.
- Move firmware details into the embedded addendum and use the existing audio and Streamlit addenda as domain references; document separate addendum synchronization.
- Align the agent template and synchronize the specification header, identifier, revision history, `VERSION`, and README badge to `1.3.2`.

### Validation
- `git diff --check` passed; a Ruby read-only link check validated the six local links in the core and updated addenda, plus the README synchronization anchor.
- Reviewed cross-references and validation requirements with `rg`. Application tests were not run because this patch changes documentation only.

## [1.3.1] - 2026-09-08

### Changed
- Required a version bump for application patches only, exempted documentation/test-only changes, and aligned completion criteria and the agent template.
- Clarified that specification editions are versioned on publication; editing the standard alone does not require a bump.
- Assigned lifecycle declarations and release criteria to individual projects, preserving existing version series.
- Added documentation-only validation requirements and aligned handoff and firmware guidance; executable changes retain code validation requirements.
- Synchronized specification and repository version metadata to `1.3.1`.

### Validation
- `git diff --check` passed; reviewed the diff and verified version consistency and section references with `rg`.
- No local link targets changed. No documentation lint/build configuration is present; application tests were not run because this patch changes documentation and version metadata only.

## [1.3.0] - 2026-09-08

### Added
- Initial modular development contract: clear responsibilities, explicit interfaces, adequate source comments, and one dedicated Markdown document per logical module.
- Explicit source-to-doc mapping in `docs/INDEX.md` and post-patch obligations covering affected modules, comments, validation, and module lifecycle changes.

### Changed
- Aligned the agent instructions template, code comment requirements, and done criteria with the module documentation contract.
- Synchronized the specification header, `VERSION`, and README badge to `1.3.0`.

## [1.1.0] - 2026-08-30

### Added
- Central synchronization directive and `scripts/sync_standards.py` tool.
- Universal context and conflict-resolution disclaimer for AI agents.
- Section 3: UI State Key Isolation (`btn_` / `action_` vs model params).
- Section 7: Streamlit headless `AppTest` validation.
- Section 8: Formal release workflow and SemVer tagging guidelines.
- Section 10: Conventional Commits standard (`feat:`, `fix:`, `docs:`, `test:`, `release:`).
- Section 14: Audio DSP & Acoustic Test Benches Addendum (`addenda/AUDIO_DSP_ACOUSTICS.md`).
- Addenda for Embedded Firmware (`addenda/EMBEDDED_FIRMWARE.md`) and Streamlit/SaaS (`addenda/STREAMLIT_SAAS.md`).
- Project templates for `AGENTS.md` and `CHANGELOG.md`.

## [1.0.0] - 2026-08-30

### Added
- Initial baseline specification: branching strategy, documentation contract, token-efficient reading, change scope, tiered testing, error handling, and embedded firmware addendum.
