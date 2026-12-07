# Change and backup timeline

Derived from configuration backups and dated maintenance artifacts. Existence does not prove success.

| Modified (UTC) | Artifact | Type | Size |
|---|---|---|---:|
| 2026-10-21T02:14:27.235970+00:00 | server.properties.before-mtr-rail-distance.bak | file | 0.0 MiB |
| 2026-10-21T23:17:07.127884+00:00 | config/DistantHorizons.toml.before-manual-lod-2026-10-22.bak | file | 0.0 MiB |
| 2026-10-21T23:58:32.121852+00:00 | maintenance/lod-coverage-2026-10-22.csv | file | 0.3 MiB |
| 2026-10-22T00:02:10.866086+00:00 | maintenance/lod-coverage-2026-10-22.html | file | 0.6 MiB |
| 2026-10-22T00:03:13.105698+00:00 | maintenance/lod-coverage-2026-10-22.md | file | 0.0 MiB |
| 2026-10-22T00:09:22.347744+00:00 | config/vss-server-config.yaml.before-manual-lod-2026-10-22.bak | file | 0.0 MiB |
| 2026-10-22T01:52:42.811246+00:00 | server.properties.before-stutter-tuning-2026-10-22.bak | file | 0.0 MiB |
| 2026-10-22T02:57:21.371445+00:00 | maintenance/world-trim-preview-2026-10-22.csv | file | 0.5 MiB |
| 2026-10-22T02:57:21.377451+00:00 | maintenance/world-trim-preview-2026-10-22-mask.json | file | 0.1 MiB |
| 2026-10-22T02:57:22.183212+00:00 | maintenance/world-trim-preview-2026-10-22.png | file | 0.2 MiB |
| 2026-10-22T03:30:53.958559+00:00 | maintenance/world-trim-preview-2026-10-22.md | file | 0.0 MiB |
| 2026-10-22T03:32:43.583980+00:00 | maintenance/world-trim-result-2026-10-22.md | file | 0.0 MiB |
| 2026-10-22T03:40:00.167335+00:00 | config/c2me.toml.before-stutter-tuning-2026-10-22.bak | file | 0.0 MiB |
| 2026-10-23T20:17:22.009199+00:00 | start-server.bat.before-java26-zgc.bak | file | 0.0 MiB |
| 2026-10-24T05:48:54.865961+00:00 | config/vss-server-config.yaml.before-vss-reenable-20261103.bak | file | 0.0 MiB |
| 2026-10-25T02:50:08.460035+00:00 | config/DistantHorizons.toml.before-dh-channel-20261025.bak | file | 0.0 MiB |
| 2026-11-02T22:42:00.063264+00:00 | config/DistantHorizons.toml.before-100fps-baseline-20261103.bak | file | 0.0 MiB |
| 2026-11-03T00:23:09.180774+00:00 | config/DistantHorizons.toml.before-vss-reenable-20261103.bak | file | 0.0 MiB |
| 2026-11-06T23:21:14.396206+00:00 | maintenance/world-backup-before-feature-recycler-20261025-1700 | directory | 23394.6 MiB |
| 2026-11-06T23:22:06.386740+00:00 | stutter-audit-backup-20261024-064230 | directory | 1106.3 MiB |
| 2026-11-06T23:26:17.658982+00:00 | stutter-audit-backup-20261024-181925 | directory | 5882.8 MiB |
| 2026-11-06T23:26:41.662544+00:00 | stutter-optimization-backup-20261025 | directory | 29.3 MiB |
| 2026-11-07T02:48:25.999044+00:00 | start.sh.before-single-instance-20261116.bak | file | 0.0 MiB |
| 2026-11-14T03:45:07.524599+00:00 | maintenance/lod-repair-20261114-034507 | directory | 0.1 MiB |
| 2026-11-14T04:07:39.842755+00:00 | maintenance/startup-repair-20261114-040739 | directory | 0.5 MiB |
| 2026-11-16T01:01:59.725749+00:00 | config/DistantHorizons.toml.before-lod-sync-20261116-191319.bak | file | 0.0 MiB |
| 2026-11-16T01:39:05.764227+00:00 | maintenance/lod-cache-reuse-20261116-013746 | directory | 3703.8 MiB |
| 2026-11-16T19:41:04.376454+00:00 | config/DistantHorizons.toml.before-on-demand-lods-20261116.bak | file | 0.0 MiB |
| 2026-11-16T22:44:29.546210+00:00 | config/DistantHorizons.toml.before-range-validation-20261116.bak | file | 0.0 MiB |
| 2026-11-16T23:01:00.073403+00:00 | maintenance/vss-restore-audit-20261116 | directory | 5.9 MiB |
| 2026-11-16T23:06:49.471740+00:00 | maintenance/vss-restore-20261116 | directory | 5131.8 MiB |
| 2026-11-16T23:57:48.089487+00:00 | config/vss-server-config.yaml | file | 0.0 MiB |


## Operational events (UTC; 20–21 November 2026)

| Time | Event | Verified result / limitation |
|---|---|---|
| 2026-11-20 14:24:39 | systemd-oomd host memory-pressure action | PollyMC scope marked for termination at 97.21% memory and 90.01% swap; 233 processes in that scope were killed |
| 2026-11-20 14:42 | Temporary JVM memory trial | Server and client soft maximum changed from 10 GiB to 8 GiB; uncommit delay from 300 to 60 seconds; no controlled A/B result |
| 2026-11-20 14:52:30–15:09:34 | Temporary memory sampling window | 16 observations; minimum MemAvailable 875.3 MiB; maximum swap used 11,992.2 MiB; PSS fields all zero and excluded |
| 2026-11-20 15:10 | Memory experiment closed | Sampler timer disabled; persistent server/client settings observed restored to 10 GiB soft maximum / 300-second delay |
| 2026-11-20 15:27:42–15:28:10 | Server boot-start unit execution | Dashboard start requested; server confirmed accepting connections; one successful run, not a complete reboot/failure test |
| 2026-11-21 04:02 | Read-only runtime and automation check | Server/client processes present with 10 GiB / 300-second ZGC settings; root daily update timer not installed; memory sampler disabled |


## Operational events (UTC; 21–22 November 2026)

| Time | Event | Verified result / limitation |
|---|---|---|
| 2026-11-21 16:45:10 | User-level server boot-start unit | Bridge reported that Minecraft was accepting connections; one successful invocation only |
| 2026-11-21 22:56:10 | Distant Horizons config file modified | Real-time radius and maximum generation/sync request distances are now 256; rate limits and bandwidth settings also differ from the earlier public config snapshot; `generatorPlan` is `DISABLED` (no distant terrain generated). No performance test |
| 2026-11-21 23:44:57 | Latest server log update | Ends with console-handler input/output exception; no explicit clean-stop marker; process-exit cause unknown |
| 2026-11-22 00:02:05–00:02:19 | Daily client inventory service | Exited successfully; 100 client mods, 14 resource-pack entries (12 active), 2 shader packs; generated three profile archives |
| 2026-11-22 04:04–04:05 | Read-only host audit | No Java server process present; no OOM event found in the inspected journal window; latest crash report dated 1 November |
| 2026-11-22 04:33 | Read-only VSS/DH and client-archive recheck | VSS config enables service and LOD storage while generation/backfill are disabled; no Java server process; three profile ZIPs pass CRC/SHA; client CSV matches 100/100 files; no runtime performance test |
| 2026-11-22 04:47 | Server inventory CSV reconciliation | Rebuilt CSV from 82 current JARs, removed three stale entries; 81 metadata records parse and Feature Recycler remains malformed; CSV and Markdown inventories now both contain 82 rows |


## Operational events (UTC; 23 November 2026)

| Time | Event | Verified result / limitation |
|---|---|---|
| 00:02:05-00:02:49 | Daily client inventory/profile job | Completed successfully; 100 client JARs, 14 resource-pack entries (12 active), 2 shader packs and 3 profiles with 71/70/70 mods |
| 02:12:07 | Host boot | System boot timestamp recorded |
| 02:12:17-02:12:42 | User-level server boot helper | Start requested and bridge confirmed Minecraft accepting connections; server process remained present at 04:35 UTC |
| 02:12:44 | Server Distant Horizons config rewritten | Parsed setting values match the published 22 November snapshot; no functional key/value change identified |
| 02:12:45-02:12:46 | SeedGen/DH initialization | DH 3.3.3 and SeedGen 0.9.1 loaded; two SeedGen mixins skipped on API/constant mismatch; generation messages conflict with DISABLED/serverGeneration=false settings |
| 02:12:46-02:12:48 | VSS startup | Request-processing service started and LOD store became active; no client transfer measured |
| 02:13:05 | Latest server log update | Startup log contains 3,000 PostProcessing warning-pattern matches and five Seed Renderer feature-growth warnings; cause unknown |
| 04:35:24 | Read-only audit | Server process and listener present; server/client inventory CSVs match 82/82 and 100/100 local JAR rows; profile ZIP CRC/SHA checks passed; no performance benchmark |

| 2026-11-23 05:03:48 | Read-only status, memory and inventory recheck | Minecraft status protocol answered with 1.21.1/protocol 767 and 0/20 players; server process reported 10.09 GiB RSS / 10.08 GiB PSS / 0.24 GiB swap; host MemAvailable 9.24 GiB, zram use 7.27 GiB, memory PSI averages 0.00; published inventory SHA-256 rows match 82/82 server and 100/100 client JARs; status ping is not a tick/performance test |

| 2026-11-23 05:13:25 | Runtime and profiler follow-up | Status ping still answered 1.21.1/protocol 767, 0/20; 11 world data files changed in prior 5 min and GC log advanced at 05:12:48; PSS 10.45 GiB, host MemAvailable 8.91 GiB, zram 7.28 GiB, PSI averages 0.00; Spark background JFR remained open/incomplete; no TPS/MSPT profile or OOM action observed |

## Operational events (UTC; 26 November 2026)

| Time | Event | Verified result / limitation |
|---|---|---|
| 00:01:08-00:01:15 | Daily inventory/profile job | Inventory and profile metadata generated; 82 server / 100 client JAR rows later matched the published CSVs; all four standard archives and three profiles passed SHA-256 and ZIP CRC checks |
| 00:34:18 | Server latest.log timestamp | Latest log file's modification time; it remained unchanged during the 04:13 audit |
| 00:54:13-00:54:19 | Dashboard bridge file/service | Bridge source modification and user service start; service remained active at the 04:13 audit |
| 01:04:38-01:13:26 | Local dashboard assets | Owner-console UI and HTML panel present on disk; local app.js and service-worker syntax checks passed |
| 04:13:15 | Server GC log | GC log modification time advanced; this is not a TPS/MSPT measurement |
| 04:13:39 | Read-only runtime audit | Minecraft status handshake returned 1.21.1/protocol 767, 0/20; process uptime 3 h 40 min; PSS/RSS 10.33/10.33 GiB, process swap 0.27 GiB, host MemAvailable 14.51 GiB, PSI some averages 0.00; no gameplay benchmark |
| 04:13 UTC | Dashboard security review | Static page and public endpoint returned 200; unauthenticated /logs returned 401; service-worker dynamic caching, unused CSP host allowance, wildcard CORS and public PID/port identified for draft hardening |

## Source-code review and validation (UTC; 29 November 2026)

| Time | Event | Verified result / limitation |
|---|---|---|
| 04:04:37 | Owner-console stop-state patch committed | Seven-file source-only change on draft PR #4; adds fail-closed gating shared by the Admin-tab and console stop controls, authenticated status refresh during console polling, a shared state helper, service-worker cache v6, and six Node behavioral cases |
| 04:08:35–04:08:43 | GitHub Actions validation on final PR head | Run 46223476867 completed successfully: Python compilation, dashboard security validator, JavaScript syntax, six console stop-state cases, forbidden-file checks, secret scan, personal/machine identifier scan, and private-evidence check |
| 04:05 UTC | Deployment boundary | Desktop Commander reported no connected devices. No host files, server process, Minecraft world, or production configuration were accessed or changed; no live stop action was tested |


## Stop-control state ownership follow-up (UTC; 30 November 2026)

| Time | Event | Verified result / limitation |
|---|---|---|
| 03:57 | Source review and local regression check | Identified that `lockAdmin()` could clear the pending flag while a stop POST remained unresolved. The new stateful gate's Node state and pending/auth-lock lifecycle checks passed locally in Node 22.16.0 |
| 04:02–04:03 | Follow-up published to draft PR #5 | Pending state is encapsulated; `begin()` rejects a second acquisition and only the request's `finally` path calls `finish()`. Both Admin-tab and console stop actions use the same gate |
| After 04:03 | Final-head GitHub Actions validation | Run [46350867293](https://github.com/TheGoldiestGoldy/goldcraft-server-ops/actions/runs/46350867293) passed on head `8a8d2bd`: Python compilation, dashboard security validation, JavaScript syntax, stop-state regression tests, forbidden-file checks, secret scanning, identifier scanning, and private-evidence checks |
| 04:03 | Deployment boundary | Desktop Commander had no connected devices. No live browser, bridge, Minecraft process, world, or production configuration was accessed or changed |


## Dashboard static-asset route correction (UTC; 1 December 2026)

| Event | Verified result / limitation |
|---|---|
| Source cross-check | Found that `index.html` loads `control-state.js` and the service worker caches it, but the bridge's explicit static route map omitted `/control-state.js`; the bridge would return 401 Unauthorized because the path misses the static map and falls through to the bearer-auth check when serving the dashboard |
| Draft PR #6 | Added the missing static mapping and validator checks requiring all local HTML `src`/`href` assets to exist in both the bridge route map and service-worker static cache |
| Deployment boundary | The authorized home computer was disconnected. No live HTTP response, browser behavior, bridge process, Minecraft process, world, or production setting was accessed or changed; the fix remains unmerged and undeployed |


## Bridge-side graceful-stop idempotency (2 December 2026)

| Event | Verified result / limitation |
|---|---|
| Source review | Found that the bridge serialized POST handlers but did not reject a second `/stop` request for the same still-running JVM PID; the browser gate only coordinates one dashboard instance |
| Draft PR #7 | Added PID-scoped pending-stop state, HTTP 202 for duplicate requests against the same process, a pure decision helper, and five Python regression cases |
| CI / deployment boundary | [GitHub Actions run 46807200903](https://github.com/TheGoldiestGoldy/goldcraft-server-ops/actions/runs/46807200903) passed on head `e4835256a548da30caa103b44fed9fd8de3d5275`, including Python compilation, dashboard validation, JavaScript syntax, both stop-state tests, forbidden-file checks, secret scanning, identifier scanning, and private-evidence checks. The authorized home computer is disconnected; no live HTTP request, bridge process, Minecraft process, world, or production configuration was accessed or changed |
