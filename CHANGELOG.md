# Changelog

All notable changes to Noisegate are documented here. Release notes are generated from this file.

## [Unreleased]

## [0.3.5] - 2026-12-29

Noisegate 0.3.5 stops two ways of quietly losing information. A script that swallows an error and still exits with 0 no longer has that error cut out of the middle of its output, so an agent can see that something went wrong. `noisegate wrap` also stops corrupting accented letters, currency signs, and emoji that happen to fall on a pipe-read boundary.

### Fixed

- Keep explicit failure lines, such as tracebacks, `error:` lines, `ERROR`/`FATAL` log levels, and `Permission denied`, when a generic command such as `./nightly.sh`, `make build`, or `terraform apply` exits with 0. The final lines stay visible too. Success counters such as `0 failed` and names such as `error_handler.c` do not trigger it, and output for other exit codes is unchanged.
- Rank failure lines in linear time when an `error:` line is padded with a long run of whitespace.
- Preserve UTF-8 characters split across pipe reads in `noisegate wrap`, while keeping byte-based capture limits and replacement of malformed input.

## [0.3.4] - 2026-12-18

Noisegate 0.3.4 is a focused performance fix for agent-written shell scripts. Classifying a command used to take exponential time in the number of unquoted pipes, so a multi-line script with ten or more piped lines could stall the Hermes hook for tens of seconds. Hermes abandons the hook after its timeout, but the worker thread kept burning CPU and slowed every later tool call. Classification now reuses results for repeated pipeline prefixes; the outcome of every classification stays exactly the same.

### Fixed

- Stop exponential classification time on multi-pipe and multi-line scripts by memoizing the pure command-classifier predicates with a bounded cache, and skip a quadratic numeric-redirection scan. Ten pipes now classify in about 0.1 s instead of more than 30 s.

## [0.3.3] - 2026-09-17

Noisegate 0.3.3 closes two small but important real-world gaps. `install-hermes` now recognizes a valid distlib polyglot launcher when its virtualenv is reached through a symlink, while still rejecting different-venv and malformed lookalikes. `reduce-json` also restores the artifact trust boundary: piped documents can tune only inline compaction budgets and can no longer enable raw persistence or select artifact paths.

The release path is sturdier too. PyPI metadata 2.5 is accepted, and a partially published immutable tag can be retried through the canonical trusted-publishing workflow without rebuilding or moving that tag.

### Security

- Prevent untrusted `reduce-json` envelopes from enabling artifact persistence, selecting artifact directories or caps, disabling protection, changing mode, or controlling future non-allowlisted options.

### Fixed

- Accept symlink-addressed virtualenvs for validated absolute pip/distlib polyglot Hermes launchers while preserving same-venv and fail-closed checks.

### Release / Packaging

- Accept PyPI metadata 2.5 in the release compatibility gate.
- Support frozen-tag partial-release recovery through the canonical `release.yml` trusted-publisher identity.

## [0.3.2] - 2026-08-13

Noisegate 0.3.2 is a small compatibility release for real Hermes installations. It preserves complete Perseus Vault preparation evidence and fixes `install-hermes` for standard pip/uv polyglot launchers without widening the shell parser.

@prismatic7: please update to 0.3.2 and rerun `noisegate install-hermes --dry-run` in the pip/uv environment from #46. If that looks correct, please run the normal installer and confirm `noisegate doctor` passes.

### Fixed

- Preserve complete direct `perseus-vault prepare` terminal output, including JSON envelopes, across both Hermes terminal hook paths while leaving maintenance and non-owning command text compactable.
- Accept the standard pip/uv polyglot Hermes launcher while still requiring its exact adjacent-venv Python shape and a validated embedded Hermes entrypoint.

## [0.3.1] - 2026-07-19

Noisegate 0.3.1 is a focused exact-output and contract release. It closes two small but important gaps where structured terminal evidence or Hermes session listings could be mistaken for generic noise, while keeping the existing fail-open and no-artifact defaults intact.

The release also freezes a provider-neutral consumer contract and portable test vectors for future post-redaction lossless recovery. That is a contract and test pack, not a speculative production adapter: the Hermes host seam remains separately owned and must exist before Noisegate can consume it.

### Highlights

- **Strict JSON stays parseable.** A complete JSON document crossing the early terminal hook now passes through byte-exact instead of risking malformed head/tail output.
- **Session listings stay evidence.** `hermes sessions list` and `hermes sessions browse` are now protected retrieval commands across supported wrappers and hook paths.
- **Lossless recovery has a frozen target.** Portable vectors define ref integrity, stage ordering, exact fallback, canary containment, and artifact separation without coupling Noisegate to an unaccepted host API.
- **Release tests travel better.** Artifact recovery tests no longer depend on the host's temporary-path length.

### Fixed

- Complete strict JSON documents crossing the early Hermes terminal-output hook now stay exact instead of being compacted as generic text.
- Preserve terminal output from `hermes sessions list` and `hermes sessions browse` as exact retrieval evidence while leaving session mutation and maintenance commands under their existing behavior.
- Make artifact CLI and recovery tests independent of long pytest temporary roots without weakening recovery-notice budgets or artifact safety.

### Documentation

- Added the provider-neutral post-redaction lossless-recovery consumer contract, language-neutral fixtures, and a strict test-only truth-table validator.
- Made contribution and incoming-review guidance explicitly risk-aware, with proportionate evidence requirements and stronger untrusted-code safety checks.

## [0.3.0] - 2026-07-15

Noisegate 0.3.0 gets much better at telling noisy execution apart from evidence an agent must be able to trust. Background process logs and oversized write diagnostics can now shrink without flattening process state, generated source, patches, or structured metadata. At the same time, MCP and memory-retrieval paths are handled more conservatively: when ownership or content is ambiguous, Noisegate keeps its hands off.

Artifact storage also gets a tighter bouncer. Secret-, credential-, and private-key-looking output is refused even when artifact mode is enabled. No configuration migration is required, Hermes-LCM remains optional, and the existing fail-open contract stays intact.

### Highlights

- **Process noise, minus the amnesia.** Poll/log/wait output can compact while `session_id`, status, exit details, and useful failure anchors survive.
- **Source and diagnostics can coexist.** Write/patch results may bound known lint and type-check fields without touching source, diffs, metadata, or unknown values.
- **Retrieval stays evidence.** MCP, Hindsight, LCM, session, and memory-retrieval output remains exact; indexing and maintenance slop can still compact.
- **Artifacts are pickier on purpose.** Obvious secrets and private keys are never persisted as recovery artifacts.
- **Contributing has a front door.** A new contributor guide and PR checklist make the product-fit, safety, testing, and AI-assistance bar explicit before review starts.

### Added

- Conservative MCP policy coverage now locks `mcp_*` / `mcp__*` results, MCP exact-evidence categories, discovery metadata, and generic wrapper calls to exact-output defaults.

### Changed

- Generic `tool_call` wrappers now use the wrapped tool name when it is unambiguous, allowing wrapped terminal noise to compact while wrapped MCP/source tools and ambiguous ownership stay exact.
- Hermes write/patch-like JSON results may now compact only known diagnostic string fields while preserving source, content, diffs, patches, metadata, and unknown parsed values exactly; the plugin hook and `reduce-json` CLI share this scoped, inline-only contract, reject non-strict or non-UTF-8 candidates, and never store diagnostic artifacts.
- Memory indexing, import, API-retry, and LCM maintenance progress remains compactable while retrieval and expansion commands are classified as exact evidence.
- Secret/header-looking raw output is refused for artifact storage even when artifact mode is enabled.

### Fixed

- Hermes background `process` poll/log/wait payloads now preserve process metadata while safely compacting command- or content-identified Docker, journalctl, `systemctl status`, dmesg, and follow-mode tail streams from known log targets; commandless non-diagnostic previews, followed source/config files, `systemctl show` properties, source, diff, and patch payloads remain exact.
- LCM, Hindsight, session-search, and memory-retrieval tool and CLI surfaces now pass through unchanged instead of being mistaken for indexing or maintenance noise.

### Documentation

- Added a public contributor guide and pull request checklist covering Noisegate product fit, exact-output and artifact safety, validation evidence, responsible AI assistance, and disclosure boundaries.

## [0.2.0] - 2026-07-14

Noisegate 0.2.0 is a safety and signal-quality release. Compacted output keeps more of the details that help an agent recover from a failure, while source, patches, retrieval results, and other exact evidence are handled more conservatively. The goal is not simply shorter output; it is smaller output that remains trustworthy.

This release also hardens the boundary between Noisegate and Hermes. Installer target detection, JSON envelopes, command aliases, exit hints, and artifact decisions now have stricter regression coverage. No config migration is required, the noisy-tool allowlist has not been broadened, and raw artifact storage remains opt-in.

### Highlights

- **More useful failure output.** Tight budgets now favor assertion messages, tracebacks, chained exceptions, `BaseExceptionGroup` headers, concrete dependency-resolution errors, and other actionable anchors over repetitive progress lines.
- **Exact context stays exact.** Direct source reads, V4A patches, `git show REV:path`, attached `fd`/`fdfind` read consumers, protected `execute_code` output, and Hermes-LCM recovery references are preserved instead of being mistaken for noisy logs.
- **A safer Hermes boundary.** `reduce-json` now handles mixed and nested host envelopes, conflicting command aliases, structured `argv`, exit-status precedence, metadata-key collisions, and artifact no-gain paths without corrupting valid JSON or claiming recovery data that was not stored.
- **Better operator visibility.** Diagnostic metadata can be sent to stderr without changing stdout, and `noisegate doctor` exposes the effective runtime configuration and artifact limits more clearly.

### Added

- `noisegate reduce`, `reduce-json`, and `wrap` accept `--metadata` / `--debug` for out-of-band diagnostic JSON on stderr.
- Regression contracts define why `execute_code` remains protected by default and how command-aware routes can deliberately compact known terminal-style output instead.
- Product-contract and adversarial tests cover exact-output ownership, shell and package-runner wrappers, Docker/build noise, dependency failures, malformed host payloads, and recovery-handle preservation.

### Changed

- `noisegate install-hermes` now accepts only a real Hermes console script or supported Hermes shim inside a virtual environment. Ambiguous or unrelated Python launchers fail closed.
- `install-hermes --dry-run` explicitly reports that install, enable, doctor, and Hermes restart/reload actions are not performed.
- Plugin enablement is idempotent and removes a stale `noisegate` entry from `plugins.disabled` without rewriting an already-correct configuration.
- Unchanged reductions report more precise reason codes and attempted reducers; `noisegate doctor` now shows effective config, artifact location, size limits, and environment fallback warnings.

### Fixed

- Pytest and Python diagnostics retain the assertion, traceback, task, chained-exception, and exception-group details most likely to explain the failure under tight line or character budgets.
- `uv run pytest` distinguishes resolver failures that happen before pytest starts from resolver-like text printed by a real test run.
- Source-like content remains exact even when it contains strings such as `FAILED`, `ERROR`, `Traceback`, or `npm ERR!`; exact passthrough no longer depends on whether the content happens to resemble a log.
- Hermes-LCM `externalized_ref` values and recovery placeholders survive compaction without requiring Noisegate artifacts. If every distinct recovery handle cannot be retained, Noisegate fails open.
- Complete JSON envelopes make artifact decisions transactionally: no-gain paths write nothing, accepted recovery IDs resolve to the stored raw text, and multi-artifact envelopes avoid partial or orphaned writes.

### Documentation

- Clarified Noisegate's ground-up Hermes positioning and corrected the Tokenjuice attribution link used for background context.

## [0.1.2] - 2026-07-07

### Changed
- README install/update guidance is clearer and more human, with the canonical Hermes install command shown up front.
- npm package README now documents install and update behavior, dry-run usage, and the wrapper's relationship to the Python package.
- Release notes generation now includes update instructions, merged PRs by category, PR authors, release ranges, and first-time contributors since the previous release.
- PyPI package metadata now includes homepage, repository, issues, and changelog links.

### Fixed
- Release workflow reruns now update existing GitHub Release notes as well as replacing assets.
- Standalone PyPI publish retries now tolerate already-published immutable files.

## [0.1.1] - 2026-07-07

### Added
- `noisegate doctor` now reports invalid Noisegate environment values instead of silently falling back.
- CI now validates GitHub Actions workflow syntax and uses explicit job timeouts.
- `noisegate install-hermes` to install and enable Noisegate inside the same Python environment as Hermes, with a dry-run mode for safe operator review.
- PyPI trusted-publishing workflow foundation for `noisegate-hermes`.
- npm installer-wrapper package foundation for reserving `noisegate` and delegating to the Python package without postinstall scripts.
- npm trusted-publishing/provenance workflow foundation for the installer wrapper.

### Changed
- Contributor checks now ignore merge commits, normalize GitHub noreply author emails, resolve the `git` executable before release contributor checks, and wrap `git log` failures with clearer troubleshooting messages.
- README now presents PyPI as the canonical distribution path and documents the npm wrapper as installer-only.

### Security
- Pin GitHub Actions dependencies to reviewed commit SHAs to reduce mutable-tag supply-chain risk.

### Fixed
- Fail open for unusably tiny compaction budgets instead of emitting marker-only output that can obscure the original command result.
- Handle concurrent same-content artifact writes without false collision errors.

## [0.1.0] - 2026-07-06

### Added
- Standalone Hermes Agent plugin and CLI for deterministic terminal/tool-output compaction.
- CI/CD automation for linting, tests, builds, package smoke tests, release metadata checks, and contributor checks.
- GitHub release workflow that bumps version files, promotes changelog notes, creates tags, and publishes GitHub Releases with built artifacts.
- Release helper scripts for version consistency, changelog extraction, and contributor verification.
- Hermes hooks for `transform_terminal_output` and `transform_tool_result`.
- `noisegate wrap`, `reduce`, `reduce-json`, `doctor`, `cat`, and artifact inspection commands.
- Optional private artifact storage with validation, size limits, and symlink-safe containment.
- Exact-output protection for file reads, patch/diff output, context retrieval tools, MCP tools, web/search tools, and unknown future tools.

### Changed
- Hermes hook compaction now uses an explicit noisy-tool allowlist: `terminal`, `process`, `read_terminal`, and `browser_console`.
- Early terminal hook disables raw artifact storage because Hermes calls it before terminal redaction.
