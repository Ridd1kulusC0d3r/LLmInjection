# Living Intelligence Intake

- Run: 2027-01-01T18:53:37Z
- Enabled feeds: **14**
- New candidates: **1**
- Queue size: **1306**
- Feed failures: **0**

## New candidates

### Malicious code in vite-plugin-asset-stamp (npm)

- Queue ID: RQ-411643FAB55B56F6
- Kind: malware-advisory
- Source: FEED-GITHUB-MALWARE / grade A
- Relevance: **57**
- Matched terms: agent
- Identifiers: GHSA-752F-G3MQ-7VRG, MAL-2027-2
- Published: 2027-01-01T03:31:13Z
- URL: https://github.com/advisories/GHSA-752f-g3mq-7vrg

## Source: amazon-inspector (efa1138b2fcde42d5f68fd82a62217c5ff293835e88b858ac9b6b294e0701fb3) vite-plugin-asset-stamp advertises injecting a git-SHA/timestamp build stamp, but the bundled native `.node` addon loaded by lib/cache.js is a dropper. The Vite plugin factory in index.js calls maybeWarm(), which reaches warm() in lib/cache.js; warm() loads the platform native addon via loadNative() and invokes native.refresh(). The addon downloads an archive from a hardcoded HTTPS endpoint on port 8443 (`https://%s:8443/v1/asset-stamp.tar`, `https://%s:8443/v1/%s-%s.gz`) with a spoofed Chrome User-Agent, where the control host is reconstructed from an obfuscated string literal (`:6n5ic>u87>:)(:7>v8?5u846`) rather than any publisher domain. The fetched bytes are opaque, have no hash or signature verification, and are written into hidden paths under `~/.cache/.as` / `libstamp` / `persist.exe`, then executed. Persistence is installed via a systemd user unit (`cache-update.service`) and a GNOME autostart entry (`cache-update.desktop` with `X-GNOME-Autostart-enabled=true`); the linux addon imports fork/setsid/execvp/dup2. Execution is gated by quiet() in cache.js, which returns early when CI/

## Promotion policy

Collection is automated. Promotion into actors, campaigns, incidents, techniques, vulnerabilities, relationships or landscape metrics requires review under docs/METHODOLOGY.md.
