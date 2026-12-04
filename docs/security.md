# Security

Live addresses, credentials, authentication mode, access-control state and firewall rules are private operational data. They are deliberately absent from this public repository.

## Public operating rules

1. Keep credentials and control tokens outside the repository.
2. Keep raw logs, player records, UUIDs, IP addresses and account caches private.
3. Distribute the Minecraft connection address only through the intended community channel.
4. Review authentication, admission control and firewall exposure privately before changing network access.
5. Keep the dashboard control API protected by a bearer token; the public status endpoint remains read-only.
6. Review mod, resource-pack and shader redistribution licences before publishing archives.
7. Run the repository sanitizer and validation checks before every public update.

## Reporting

Report security problems privately through the repository's security policy. Do not open a public issue containing a live address, token, player identity or exploit procedure.


## Public dashboard-origin remediation (4 December 2026)

A repository audit found that the default branch embedded the private dashboard origin in the README, joining guide, browser API base, and Content Security Policy. The remediation branch removes the origin from public documentation and uses same-origin API requests with `connect-src 'self'`. The private player-dashboard link remains distributed through the community channel. This is a source change only; the hosted dashboard was not deployed or live-tested as part of this remediation.
