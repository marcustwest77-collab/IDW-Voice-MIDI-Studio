# Release status (current main)

- [x] Windows Release standalone and VST3 compile
- [x] macOS Release standalone, VST3 and AU compile
- [x] Automated C++ processor regressions pass
- [x] V9.2 editor UI implemented, with custom `IDWLookAndFeel` rotary knobs and an IDW logo header
- [x] V9.2 editor UI builds and renders on Windows and macOS at 1120x932 and 1040x922 — green in runs [45831350866][run-45831350866] and [46146683825][run-46146683825]
- [x] Settings file renamed to `IDW Voice MIDI Studio V9.2`, with a first-run copy of older settings files — green in run [46159643147][run-46159643147]
- [x] Audio Lab regressions pass (54 Python tests, run by `build.yml` on every pull request into `main`, and on a `main` push only when it changes one of that workflow's listed inputs), six of them version guards
- [x] CI parse-checks both PowerShell packaging scripts on windows-latest in run [46163734435][run-46163734435]
- [x] CI runs both packaging scripts end to end on windows-latest against stubs, before the CMake build (run [46267640679][run-46267640679]), and the real bundle too, with a 50 MiB minimum (run [46807245662][run-46807245662])
- [x] `scripts/build-windows.ps1` defaults to `build/`, not the stale `build-win-6`, and CI checks that default, packages the 9.3 MB real build after 11 s, and ships the three docs: run [46306430886][run-46306430886], unpacked in run [46319254279][run-46319254279] and run [46332669066][run-46332669066], green in run [46397815481][run-46397815481] and run [46413374812][run-46413374812], upload race closed in run [46532846327][run-46532846327] (0.3 s early) and run [46534858799][run-46534858799] (3.8 s wait)
- [x] CI compiles `installer/windows/IDWVoiceMIDIStudio.iss` with ISCC on windows-latest against stubs (run [46205133962][run-46205133962]), so a missing `[Files]` source, a script error or a drifting `AppVersion` fails the run
- [x] Version bump checklist: `project(... VERSION)` in `CMakeLists.txt` is the source of truth, and every label below moves with it
- [x] pluginval strictness 5 passes on Windows and macOS
- [x] Audio Unit validated with `auval` on macOS
- [x] Portable Windows and macOS packages are CI artifacts whose contents CI checks: standalone 9.7 MB and VST3 bundle 9.5 MB byte-identical, 3 docs among 8 installed files ([46324034839][run-46324034839], [46326380825][run-46326380825])
- [ ] Code signing / notarization: CI packages are unsigned, and `package.sh` fails on a bad signature (run [46324034839][run-46324034839])
- [ ] Hands-on microphone and FL Studio listening test — still needs a manual pass per release
- [ ] Broader real-voice drum recognition corpus
- [x] `docs/USER_MANUAL.md` is refreshed for V9.2 and covers the current screens, controls and labs
- [x] Editor screenshots reviewed at 1120x932 and 1040x922, green in runs [46146683825][run-46146683825] and [46161427487][run-46161427487]
- [x] `scripts/build-linux.sh` runs unmodified under `xvfb-run` in the `linux` job, all three jobs green in run [46908529159][run-46908529159]
- [x] Per-PR `sccache` caches reviewed and kept: the two `main` push runs finished green in 5m46s and 6m11s ([48787568900][run-48787568900], [48799924294][run-48799924294])
- [x] The workflow sets sccache for both compilers, cancels the older run of the same ref, and is triggered by `push` and `pull_request`, which share one `paths` list of `DAW/**`, `CMakeLists.txt` and `.github/workflows/v14-daw.yml`, so a doc-only push to `main` starts no run ([`32cf233`][commit-32cf233], [`2edb5a2`][commit-2edb5a2])
- [x] `cancel-in-progress` stops the older `main` run: the newer run ended the older one 42 s after start ([48859484929][run-48859484929], [48859554695][run-48859554695])
- [x] `cancel-in-progress` stops the older run in the same pull request 1 min 7 s after start — [pull request 280][pull-280], older run [48862501437][run-48862501437] at [`2927be9`][commit-2927be9], second push [`99fc929`][commit-99fc929], newer run [48862673621][run-48862673621]
- [x] A pull request into `main` starts the workflow 4 s after it opens — [pull request 279][pull-279], run [48820289939][run-48820289939]
- [x] The `Test session model` step needs exactly 101 registered IDWDAW tests, 1 min 25 s in run [48833610551][run-48833610551]
- [x] Cache audit on 2026-12-03: 5,196 caches in 2.67 GB, 1.70 GB of it sccache
- [x] The entries age out after 7 days without a read, and the audit kept them at 1.70 GB against ~8.3 GB of headroom — a cold leg is 42 min 41 s against ~5 min warm in run [47016357114][run-47016357114]
- [x] Access is scope as well as key, and [pull request 278][pull-278] carries the `READ_ONLY` split — commits [`5212098`][commit-5212098], [`346228a`][commit-346228a] and [`d56ee6b`][commit-d56ee6b]
- [x] The push trigger writes the base ref its pull request legs restore, and read-only is measured: [47124426352][run-47124426352] green with 0 merge-ref entries, [47686556101][run-47686556101] filled the base branch at 18:38 to 19:33 UTC ([2edb5a2][commit-2edb5a2]), and [47692268925][run-47692268925] restored it in 5 min 39 s on the Windows job against 71 min 38 s cold ([`c651165`][commit-c651165])
- [x] The 1,759 dead `refs/pull/275/merge` entries were deleted on 2026-12-06, and the two merge refs the audit counted were empty by 2026-12-07 at 1.40 GB ([47887115986][run-47887115986], green 18:08:37–18:08:43 UTC)
- [x] [Pull request 278][pull-278] merged as [`9ddc877`][commit-9ddc877d53e97f5e1b37bf98082b808818fc6a3d], and its push run [47887049207][run-47887049207] began at 18:08:16 UTC and wrote the ref (`event: push`, `Cache mode: write`)
- [x] Run [47887049207][run-47887049207] lost its macOS leg at 18:23:17 to runner acquisition, and the re-run at 23:40 UTC on 2026-12-07 filed its 60 macOS entries and passed at 23:46:19
- [x] Run [48411998721][run-48411998721] lost its macOS leg twice: attempt 2 started 16:15:19 UTC and was cancelled at 16:30:20 after 15m01s with no steps run

## Evidence for each claim

**C++ processor regressions.** The run covers `IDWProcessorRegression`, `IDWSetupDiagnostics`, `IDWHarmony`, `IDWStudioSynth` and `IDWRetrospective`.

**V9.2 editor UI.** The logo is embedded via JUCE binary data.

**Editor UI build and render test.** The larger size is the default and the smaller the minimum. Each run also passed the C++ regressions (editor render and bounds checks), pluginval and auval, and uploaded the `editor-renders-Windows` and `editor-renders-macOS` artifacts.

**Settings file rename.** The first-run copy looks for `IDW Voice MIDI Studio V4.settings`, or `IDW Voice MIDI Studio V9.settings` from unreleased dev builds, preferring the newer one, so a user keeps saved audio and MIDI devices and can roll back; the rename compiles and passes the C++ regressions on Windows and macOS. The `IDWProcessorRegression` test in `Tests/ProcessorTests.cpp` covers this with fake previous files in a fresh temporary folder: the dev-build file wins when both exist, the V4 file is used once it is gone, an existing new file is left alone, and a missing previous file copies nothing. The same test pins the JUCE paths for all three names - `%APPDATA%\IDW Voice MIDI Studio V9.2\IDW Voice MIDI Studio V9.2.settings` on Windows, `~/Library/Application Support/IDW Voice MIDI Studio V9.2/IDW Voice MIDI Studio V9.2.settings` on macOS - which is why `settingsOptions()` asks for the undotted `settings` suffix: JUCE would otherwise store that dotted name. The paths are checked by derivation, not by a real first launch, because CI never launches the standalone GUI.

**Audio Lab regressions.** The Audio Lab `VERSION` must match `project(... VERSION)` in `CMakeLists.txt`, its window title and CLI description must use it, and every shipped hardcoded label must carry that same major.minor; **Version bump checklist** lists those labels. The last test fails when a shipped file holds a `9.2` label that `Tests/test_version_match.py` does not list, and it walks every file except an exclusion list, where an entry whose file is gone fails instead of exempting nothing. The trigger sentence in `README.md` names the same two cases, and [`c1ac8ef`][commit-c1ac8ef] changed only that file and started `build.yml` [49154577668][run-49154577668], so `README.md` is one of the listed inputs.

**PowerShell parse check.** The scripts are `scripts/build-windows.ps1` and `scripts/package-audio-lab.ps1`. The check runs before the scripts themselves (next item), so it now only catches a script that will not load.

**PowerShell packaging scripts end to end.** The steps `Run build-windows.ps1 against stub artefacts` and `Run package-audio-lab.ps1 against stub artefacts` read what the scripts did, not only the exit codes: the `cmake`, `ctest` and `python` stubs record their arguments, a stub EXE answers `--self-test --test-report`, `--preview-path` and `--speech-test`, and `build-windows.ps1`, run with and without `-JucePath`, must build for x64 with testing on, call ctest with `--output-on-failure`, pass `-DIDW_JUCE_PATH` only with `-JucePath`, and zip the standalone, VST3 bundle, Companion, docs, five renders and `Run-IDW.cmd`; `package-audio-lab.ps1` must call the pinned PyInstaller into `audio-lab-dist`, add the speech model and `vosk`, then start the EXE and leave its `PASS packaged Tk GUI startup` report, both previews and `speech-test.wav`. The real bundle runs too, in a step macOS skips: `scripts/check-audio-lab-bundle.py` fails unless the report names the real Basic Pitch inference, the packaged MIDI editing, the bundled Vosk recognition and that gate, the previews are window-sized PNGs and the fixture is a real mono 16-bit WAV; the step deletes the stub outputs first.

**Windows default `build/`.** In a third call with no `-BuildDirectory`, in a copy of the checkout, the run fails unless `cmake` gets `-B build`; the real-build step then runs the script after five regressions and checks its zip as `IDW-Windows-portable`. The next run unpacks the zip: one `IDW-V9.2-Windows-*` folder alone, and a `Run-IDW.cmd` that starts the standalone by `%~dp0`. A later run makes the archive ship the installer's docs, and fails on a fourth. Two more runs stay green after `Tests/test_version_match.py` took over the six doc lists. One run read its upload early (`Artifact not found for name: IDW-Windows-portable`), so a wait step polls first; the last run used it and listed the artifact after the upload. Still by hand: installing the zip on a machine without a compiler.

**ISCC installer compile.** The step is `Compile the Windows installer against a stub build folder`, before the CMake build. A non-zero ISCC exit fails the run, with the message `ISCC could not compile installer/windows/IDWVoiceMIDIStudio.iss (missing or bad [Files] source, or a script error)`, so a missing or renamed `[Files]` source - including the three `docs\` entries it ships (`USER_MANUAL.md`, `FL_STUDIO_SETUP.md`, `V9.2-AUDIO-LAB.md`) and `START-HERE.html`, which are not build output - or a script error stops CI instead of waiting for a hand-run package. The step also fails when ISCC reports success but writes no setup program, and when `#define AppVersion` in the `.iss` differs from `project(... VERSION)` in `CMakeLists.txt`. It compiles against `%RUNNER_TEMP%` stubs and never installs, runs or signs the result, and the macOS job skips the step.

**Version bump checklist.** The labels that move with `project(... VERSION)`: the Audio Lab `VERSION` (its lyrics preview name follows it), the Windows installer's `#define AppVersion`, the macOS `VERSION` in `installer/macos/package.sh`, the `IDW-V9.2-Windows-*` release folder and `Run-IDW.cmd` title, the five `IDW-V9.2-*` render and preview names shared by `Tests/ProcessorTests.cpp`, `scripts/*.ps1` and the CI artifact glob, the START-HERE `V9.2` titles and `docs/V9.2-AUDIO-LAB.md` links (rename the doc, keep older ones as history), the installer's `docs\V9.2-AUDIO-LAB.md` `[Files]` entry and the copy `scripts/build-windows.ps1` makes of it (the version sweep requires both), the editor's `V9.2` badge, saved-preset prefix, setup report and help header, the settings names in `Source/SettingsMigration.h` and the manual, the standalone `getApplicationVersion()`, the manual's version sentence and README's package reference. A renamed Audio Lab doc joins the exclusion list in `Tests/test_version_match.py`.

**Portable packages.** The macOS artifacts are checked from inside the package and the image: the step `Check what the macOS package and DMG actually contain` expands the pkg with `pkgutil --expand-full` and fails unless `PackageInfo` names `com.idwent.idwvoicemidistudio.pkg`, carries the `project(... VERSION)` from `CMakeLists.txt`, installs to `/`, the payload holds only `Applications` and `Library`, the standalone, VST3 and AU binaries and the docs are byte-identical to the build and `docs/`, and both `Info.plist`s are there; the `UDZO` image must then hold only the installer, `README.txt` and those docs, with the installer matching the one built. The Windows installer is checked from outside: the step `Check what the Windows installer actually contains` runs the compiled setup with `/VERYSILENT` into `%RUNNER_TEMP%` and fails unless the installed standalone and VST3 bundle match the build (SHA-256), the manual matches `docs/USER_MANUAL.md`, `START-HERE.html` is there, and `docs\` holds no other file and nothing internal; the uninstaller then runs.

**Code signing and notarization.** No Developer ID certificate or notarization credentials are configured yet. Required before public distribution outside direct download. `installer/macos/package.sh` no longer discards the signing result with `|| true`: it runs `pkgutil --check-signature`, prints the verdict, and fails the run when the signature is anything other than valid or absent — a revoked, expired or damaged signature, or a package `pkgutil` cannot read.

**Hands-on listening test.** CI validates that the plugin builds and loads, not that it sounds correct with a real voice/mic.

**Real-voice drum corpus.** Beatbox-to-drum detection is only covered by synthetic/unit-level tests, not a varied real-voice corpus.

**User manual refreshed.** It now documents the Performance/Studio screens and the IDW logo header, the current control names (Strict scale / Natural vibrato, Harmony off / Major scale / Natural minor, lead 1 / chords 2 / bass 3 / drums 10), Drum Lab pad training, MIDI take recording/export and recovery, Studio Instrument, retrospective capture, song scenes, voice profiles, Setup / Help and Audio Lab. `README.md` and `docs/V9.2-AUDIO-LAB.md` stay current.

**Editor screenshots inspected.** The reviewed renders cover Windows and macOS: Performance at the larger size, plus Studio, Instrument and Connection at the smaller one. In every view the logo is centred in the header (519.5 px in the 1040-wide renders, 559.5 px at 1120), and after the edge-keying change the header shows no dark plate and no hairline edge: 0 of 184 border pixels differ from `(11,14,20)` by more than 2/255. The five artifacts are `IDW-V9.2-Preview`, `-Minimum`, `-Studio`, `-Instrument` and `-Connection`, confirmed in the second run. Re-check those artifacts after any further UI change.

**Linux script executed.** The `linux` job runs the script after installing the JUCE Linux packages, ALSA, X11, freetype, fontconfig, GLU, Mesa and `xvfb`, and its step took 7 min while `linux` took 8 min 45 s. The earlier run [46902585056][run-46902585056] has the same `linux` job green, but lost macOS without a runner. A green exit code alone cannot pass: the next step fails unless `LastTest.log` exists, `LastTestsFailed.log` does not, five tests started with five `Test Passed.` lines, and the suite wrote five `IDW-V*.png` renders; it deletes `Testing` and the restored cache's renders first, so the checks read only this run. Run [47016357114][run-47016357114] shows the cache: the first attempt filled it (script 6 min 27 s, 174.2 MB, created 02:08:20 UTC) and the re-run restored it (`created_at` stayed 02:08:20, `last_accessed_at` moved to 02:14:35), so that step dropped to 23 s. The runner shortage then hit push [`8592765`][commit-85927658d1c292175df0dec9d346d08f5c7abc39]: run [48605883690][run-48605883690] has `linux` in 2 min 40 s and `build (windows-latest)` in 6 min 30 s, but `build (macos-latest)` was cancelled at 17:49:47 UTC after 15m00s, so the run concluded `failure` at 17:49:48.

**Per-PR caches reviewed.** `main` holds two workflows, and only one uses sccache: `build.yml` caches whole build trees, while the object caches come from `.github/workflows/v14-daw.yml`, on `main` since [`68aa46d`][commit-68aa46d]. That workflow had run nothing on `main` while its `push` list named only `feature/**` and its `pull_request` bases had no `main`, so its cache-filling runs were the pushes to the V14 branches and the pull requests built against them; a dispatch run there, [48772793534][run-48772793534] on `main` at `d28d44c`, finished green in 57m11s. On 2026-12-11 `main` joined that `push` list, the first such push run started at 12:59:24Z, and the next one changed only this checklist. Neither run's sccache numbers were read, so this item does not claim where either run filed its entries.

**Workflow settings and triggers.** `.github/workflows/v14-daw.yml` sets `SCCACHE_GHA_ENABLED: "true"`, `SCCACHE_GHA_VERSION: v1`, `mozilla-actions/sccache-action@v0.0.11` pinned to sccache `v0.20.1`, `CMAKE_C_COMPILER_LAUNCHER`/`CMAKE_CXX_COMPILER_LAUNCHER` to `sccache` on windows-latest and macos-latest with `timeout-minutes: 100`, and a `concurrency` block at lines 48-50 that sets `group: ${{ github.workflow }}-${{ github.ref }}` and `cancel-in-progress: true`. The push list had no `paths:` before, so each of the 23 checklist-only commits pushed to `main` from 2026-12-11 to 2026-12-13 started the full matrix: 13 finished green and 10 were cancelled by the next push, the last one, run [49106286539][run-49106286539], starting at 11:53:49 UTC and finishing green by 11:59:50. Three checklist-only pushes to `main` on 2026-12-13 show it: [`af51737`][commit-af51737] started one run, `build.yml` [49127699468][run-49127699468], and no DAW run, while [`407a337`][commit-407a337] and [`23965bc`][commit-23965bc] started no run of either workflow, checked 6 min 30 s and 9 min after their pushes. A week with no DAW push to `main` leaves the next such push to compile cold.

**Older main run cancelled.** Two checklist-only pushes, [`445be61`][commit-445be61] and [`a7239e5`][commit-a7239e5], started the runs at 19:33:41Z and 19:34:04Z. The older run ended `cancelled` at 19:34:23Z, and its already-green `sanitizer` jobs show that only running work stopped. The next push, run [48861028280][run-48861028280] at 19:42:22Z, ended the newer one `cancelled` at 19:42:42Z after 8 min 38 s.

**A second push to one pull request.** A pull request's runs all use the ref `refs/pull/<n>/merge`, so two pushes to one pull request share one group. Pull request 280 was a throwaway draft from `test/pr-cancel-probe` into `main`, two comment lines added to `DAW/ExportOutcome.h`. It opened at 19:50:45Z and started the older run at 19:50:49Z; the second push started the newer run at 19:51:48Z. The older run ended `cancelled` at 19:51:56Z, 8 s after the newer run appeared, and the newer one finished `success` at 20:00:56Z. The pull request closed unmerged at 20:01:00Z and its branch was deleted.

**The `main` pull_request trigger.** Pull request 279 came from `test/main-pr-trigger-probe` at `502da11`. The run started at 16:01:54Z with `event: pull_request`, and finished `success` at 16:10:56Z with all four jobs green (windows-latest 16:01:57–16:08:28, macos-latest 16:06:56–16:10:55, both `sanitizer` jobs green by 16:02:07); the PR closed at 16:02:04Z with its branch deleted, so `main` stayed at `36184fa` and `DAW/ExportOutcome.h` there carries no probe comment.

**The test count gate.** That step does not trust ctest's exit code alone: it runs `ctest --test-dir build-v14 -C Release -R IDWDAW --output-on-failure`, then reads the number of `IDWDAW` tests ctest registers with `--show-only=json-v1` and fails unless that number matches the count `CMakeLists.txt` registers on 2026-12-11, so a removed test leaves the run red. The run's `foundation (windows-latest)` job passed the step in 17:16:25–17:17:50Z, and its notice `IDWDAW tests registered` carries that number; that run's macOS job was still waiting for a runner, so no macOS print was read.

**Cache audit on 2026-12-03.** The repository cache API then, before the cleanup under **Old merge-ref caches removed** below, reported 2,668,235,589 bytes, 27% of the limit. `key: sccache` alone returns 5,190 entries, all on three pull-request merge refs - 2,132 on `refs/pull/272/merge`, 1,881 on `refs/pull/275/merge` and 1,177 on `refs/pull/274/merge` - so the sccache entries are 1,700,527,781 bytes; the other 7 are `refs/heads/main`'s whole-build caches, 967,707,808 bytes in all. Those entry counts sum to 5,197, one more than the 5,196 active caches the audit recorded; the byte counts add up to that total. No other ref holds a sccache entry. Each entry is keyed `sccache/<three hex digits>/<hash>`, about 0.9 KB for a result entry and up to 2.3 MB for a data blob, filed under the cache version sccache derives from `SCCACHE_GHA_VERSION`. They stay because a `pull_request` run writes to its own merge ref, `refs/pull/<n>/merge`, and only a run on that same merge ref - a re-run of that pull request - can restore it, so each entry is unreadable the moment that PR stops running. The API's `total_count` was the count that audit recorded; an earlier listing cut at 100 entries per page had shown ~593, ~300 and ~100 entries per ref.

**How the entries age out.** They are also reaped by oldest-access-first eviction once the repository passes its 10 GB limit, or by hand from Actions → Caches or with `DELETE /repos/{owner}/{repo}/actions/caches/{id}`. Since the audit the totals fell by 583 entries and 60,659,813 bytes (60.7 MB), and all three refs are still present. Raising `SCCACHE_GHA_VERSION` or the action version as "cleanup" would only turn every hit into a miss.

**Scope as well as key.** A run restores from its own ref and the default branch, and a `pull_request` run also from the branch it targets, so sccache's documented `SCCACHE_GHA_RW_MODE: READ_ONLY` lets PR legs read a cache that only pushes to `v14-daw-foundation` write, without adding entries. On `freebuff/sccache-read-only-split`, the workflow's `env` exports `SCCACHE_GHA_RW_MODE: ${{ github.event_name == 'pull_request' && 'READ_ONLY' || 'READ_WRITE' }}`, so a `pull_request` run restores but files nothing, while `push` and `workflow_dispatch` runs keep `READ_WRITE` and write what those pull requests restore.

**The push trigger writes, and `READ_ONLY` is measured.** A push to a feature branch writes that branch's ref, which pull requests targeting it restore; at pull request 278 the push trigger named `v14-daw-foundation` and `feature/**`. Run [47124426352][run-47124426352] (pull request 278) was green with all four jobs passing, its macOS leg logged `cache mode: READ_ONLY`, and `refs/pull/278/merge` held 0 entries afterwards. Because nothing writes a merge ref now, the base branch was filled by hand once: run [47686556101][run-47686556101], a `workflow_dispatch` at [`2edb5a2`][commit-2edb5a2] that predates the mode variable and so wrote, took the base branch's cache from 0 to 1,177 entries. On PR 278's next run, [47692268925][run-47692268925] at [`c651165`][commit-c651165], both legs logged `834 requests, 774 hits, 60 misses, 92.81%`; the Windows job took 5 min 39 s against 71 min 38 s of build in the 76 min 28 s cold Windows job of [47124426352][run-47124426352], and the macOS job took 5 min 59 s.

**Old merge-ref caches removed.** The deletion call `DELETE /repos/{owner}/{repo}/actions/caches?key=sccache&ref=refs/pull/275/merge` removes 30 per call; on 2026-12-06 it deleted the 1,759 dead entries under that ref, leaving it empty and the repository at 1,537 caches in 1,417,526,461 bytes (1.42 GB), the deletion's own total. `refs/pull/272/merge` and `refs/pull/274/merge` both return `total_count: 0`, and a deletion run of the same kind on scratch branch `chore/prune-pull272-pull274-cache` removed nothing, so their entries are gone without a deletion by hand, leaving 1,184 caches in 1,402,554,998 bytes (1.40 GB) at ~18:09 UTC.

**Pull request 278 merged, and its push run wrote the ref.** The merge's push went to `refs/heads/feature/v14-effect-wav-export-20261121`, the writer that ref needed: its Windows job logged `SCCACHE_GHA_RW_MODE: READ_WRITE` before concluding `success` at 18:13:43 after `Report sccache statistics`.

**Run 47887049207 lost its macOS leg, and the re-run restored it.** Its macOS leg was cancelled because GitHub never acquired a hosted runner: the job ran no steps, reports `runner_id: 0` with an empty `runner_name`, and its log endpoint answers `BlobNotFound`, so the run holds no macOS log. Because that leg never started, the push added only the Windows leg's 60 entries and filed no macOS entries, so attempt 1 concluded `failure`. The re-run did acquire a runner (23:40:49): the macOS leg logged 0 write errors and filed its 60 macOS entries, and the cache API then listed the ref at 1,297 entries instead of 1,237; attempt 2 concluded `success`.

**Run 48411998721 lost its macOS leg twice.** The same recovery did not repeat: that `push` run was created 2026-12-09 at 21:41:39 UTC and its macOS leg attempt 1 was also cancelled because GitHub never acquired a hosted runner; re-running only the failed jobs produced attempt 2 on 2026-12-10: its macOS leg started at 16:15:19 UTC, ran no steps, reported `runner_id: 0` with an empty `runner_name`, and was cancelled at 16:30:20 after 15m01s with the same two annotations, so the run finished `failure` again while the Windows and both sanitizer jobs stayed `success` from attempt 1.

[run-45831350866]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/45831350866
[run-46146683825]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46146683825
[run-46159643147]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46159643147
[run-46163734435]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46163734435
[run-46267640679]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46267640679
[run-46807245662]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46807245662
[run-46306430886]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46306430886
[run-46319254279]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46319254279
[run-46332669066]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46332669066
[run-46397815481]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46397815481
[run-46413374812]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46413374812
[run-46532846327]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46532846327
[run-46534858799]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46534858799
[run-46205133962]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46205133962
[run-46324034839]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46324034839
[run-46326380825]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46326380825
[run-46161427487]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46161427487
[run-46908529159]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46908529159
[run-46902585056]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/46902585056
[run-47016357114]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/47016357114
[commit-85927658d1c292175df0dec9d346d08f5c7abc39]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/85927658d1c292175df0dec9d346d08f5c7abc39
[run-48605883690]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48605883690
[commit-68aa46d]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/68aa46d
[run-48772793534]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48772793534
[run-48787568900]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48787568900
[run-48799924294]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48799924294
[commit-32cf233]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/32cf233
[commit-2edb5a2]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/2edb5a2
[commit-af51737]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/af51737
[commit-445be61]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/445be61
[commit-a7239e5]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/a7239e5
[run-48859484929]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48859484929
[run-49106286539]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/49106286539
[run-49127699468]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/49127699468
[run-48859554695]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48859554695
[run-48861028280]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48861028280
[pull-280]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/pull/280
[run-48862501437]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48862501437
[commit-2927be9]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/2927be9
[commit-99fc929]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/99fc929
[run-48862673621]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48862673621
[pull-279]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/pull/279
[run-48820289939]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48820289939
[run-48833610551]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48833610551
[pull-278]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/pull/278
[commit-5212098]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/5212098
[commit-346228a]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/346228a
[commit-d56ee6b]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/d56ee6b
[run-47124426352]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/47124426352
[run-47686556101]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/47686556101
[run-47692268925]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/47692268925
[commit-c651165]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/c651165
[run-47887115986]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/47887115986
[commit-9ddc877d53e97f5e1b37bf98082b808818fc6a3d]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/9ddc877d53e97f5e1b37bf98082b808818fc6a3d
[run-47887049207]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/47887049207
[run-48411998721]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/48411998721
[commit-c1ac8ef]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/c1ac8ef
[run-49154577668]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/actions/runs/49154577668
[commit-407a337]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/407a337
[commit-23965bc]: https://github.com/marcustwest77-collab/IDW-Voice-MIDI-Studio/commit/23965bc
