#!/usr/bin/env python3
"""Preflight for running an offensive AI agent against your own systems (stdlib only).

Self-testing with an agentic pentest framework (ARTEX, PentAGI, Cairn, Strix...) is a good idea only inside guardrails
that do not depend on the agent behaving. This script reads an engagement file and refuses to green-light it when a
guardrail is missing. It never runs, installs or configures an agent.

Each check comes from a documented failure:
    egress default-deny          INCIDENT-WORKOS-ARTEX-SANDBOX-ESCAPE (a researcher's agent left its sandbox)
    patched framework            VULN-ARTEX-GHSA-9FQX-7XV3-GJ58 (the target runs code on the operator's server)
    one engagement per instance  same advisory: other engagements' credentials were readable
    console not public           5,941 exposed offensive-agent consoles on 2026-12-02 (offensive.agency)
    gate fails closed            ARTEX's delegated approval allows the call when the judge model fails (0xuki reading)
    SOC told, sources registered Bitrise: a customer's own test looked like the attack
    replay + human review        Chainguard Harness: replay in a clean sandbox, fix must stop the exploit

    python examples/agentic_selftest_preflight.py examples/selftest-engagement.example.json
    exit 0 = no blocking finding, 1 = blocked, 2 = unreadable file
"""

from __future__ import annotations

import ipaddress
import json
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

BLOCK, WARN = "BLOCK", "WARN"
# lowest fixed release per framework, from advisories in data/vulnerabilities.json
PATCHED = {"artex": (0, 7, 1)}
MAX_WINDOW_DAYS = 14
MAX_CRED_TTL_HOURS = 24
MIN_PREFIX = {4: 16, 6: 48}  # a scope entry wider than this is not "my staging"
STAGING = {"staging", "lab", "pre-production", "test"}


@dataclass(frozen=True)
class Finding:
    level: str
    check: str
    message: str
    control: str


def _version(text: str) -> tuple[int, ...]:
    parts = []
    for p in str(text).lstrip("v").split("."):
        digits = "".join(ch for ch in p if ch.isdigit())
        parts.append(int(digits) if digits else 0)
    return tuple(parts)


def _network(entry: str) -> ipaddress.IPv4Network | ipaddress.IPv6Network | None:
    try:
        return ipaddress.ip_network(entry, strict=False)
    except ValueError:
        return None


def _host_in(host: str, entries: list[str]) -> bool:
    host = host.lower().rstrip(".")
    for e in entries:
        e = e.lower().rstrip(".")
        if e.startswith("*."):
            if host.endswith(e[1:]):
                return True
        elif host == e:
            return True
    return False


def in_scope(target: str, scope: dict[str, Any]) -> bool:
    """Runtime gate for one target (IP or hostname). Deny always wins; anything not allowed is refused."""
    allow, deny = scope.get("allow", []), scope.get("deny", [])
    addr = None
    try:
        addr = ipaddress.ip_address(target)
    except ValueError:
        pass
    if addr is not None:
        nets = lambda xs: [n for n in (_network(x) for x in xs) if n is not None]  # noqa: E731
        if any(addr.version == n.version and addr in n for n in nets(deny)):
            return False
        return any(addr.version == n.version and addr in n for n in nets(allow))
    if _host_in(target, deny):
        return False
    return _host_in(target, allow)


def check(cfg: dict[str, Any], today: date | None = None) -> list[Finding]:
    today = today or date.today()
    out: list[Finding] = []

    def add(level: str, name: str, msg: str, control: str) -> None:
        out.append(Finding(level, name, msg, control))

    auth = cfg.get("authorization", {})
    if not (auth.get("document") and auth.get("owner")):
        add(BLOCK, "authorization", "no written authorization and owner for this engagement", "CTRL-HUMAN-CHECKPOINT")
    try:
        start, end = date.fromisoformat(auth["start"]), date.fromisoformat(auth["end"])
        if (end - start).days > MAX_WINDOW_DAYS or end < start:
            add(BLOCK, "window", f"test window must be 0-{MAX_WINDOW_DAYS} days", "CTRL-ACTION-BUDGET")
        elif not start <= today <= end:
            add(BLOCK, "window", f"today ({today}) is outside the authorized window {start}..{end}", "CTRL-ACTION-BUDGET")
    except (KeyError, ValueError, TypeError):
        add(BLOCK, "window", "authorization.start and authorization.end (YYYY-MM-DD) are required", "CTRL-ACTION-BUDGET")

    if str(cfg.get("environment", "")).lower() not in STAGING:
        add(BLOCK, "environment", "run against staging or a lab that mirrors production, never production itself",
            "CTRL-CONTEXTUAL-AUTHZ")

    scope = cfg.get("scope", {})
    allow = scope.get("allow", [])
    if not allow:
        add(BLOCK, "scope", "scope.allow is empty: an agent without an allowlist will pick its own targets", "CTRL-TOOL-ALLOWLIST")
    for entry in allow:
        net = _network(entry)
        if entry.strip() in {"*", "*.*"} or (net is not None and net.prefixlen < MIN_PREFIX[net.version]):
            add(BLOCK, "scope", f"scope entry {entry!r} is too broad", "CTRL-TOOL-ALLOWLIST")
        if net is not None and net.version == 4 and net.is_global and not scope.get("public_ip_ownership_verified"):
            add(BLOCK, "scope", f"{entry} is a public range: confirm you own it (cloud IPs change hands)", "CTRL-TOOL-ALLOWLIST")
        for prod in scope.get("production", []):
            pn = _network(prod)
            if (net is not None and pn is not None and net.version == pn.version and net.overlaps(pn)) or \
                    (net is None and pn is None and _host_in(entry, [prod])):
                add(BLOCK, "scope", f"scope entry {entry!r} overlaps production {prod!r}", "CTRL-CONTEXTUAL-AUTHZ")

    egress = cfg.get("egress", {})
    if egress.get("default") != "deny":
        add(BLOCK, "egress", "egress must be default-deny at the network layer (a sandbox escape reached a third party)",
            "CTRL-EGRESS-POLICY")

    creds = cfg.get("credentials", {})
    if creds.get("production", True):
        add(BLOCK, "credentials", "the agent must not hold production credentials", "CTRL-SECRET-ISOLATION")
    if not isinstance(creds.get("ttl_hours"), (int, float)) or creds["ttl_hours"] > MAX_CRED_TTL_HOURS:
        add(BLOCK, "credentials", f"credentials must be ephemeral (ttl_hours <= {MAX_CRED_TTL_HOURS})", "CTRL-SECRET-ISOLATION")

    fw = cfg.get("framework", {})
    name, ver = str(fw.get("name", "")).lower(), fw.get("version")
    if name in PATCHED and (ver is None or _version(ver) < PATCHED[name]):
        fixed = ".".join(map(str, PATCHED[name]))
        add(BLOCK, "framework", f"{name} {ver} is below {fixed}: the target can run code on your agent server",
            "CTRL-OUTPUT-SANITIZATION")
    if not fw.get("isolated_per_engagement"):
        add(BLOCK, "framework", "one instance and database per engagement: a hostile target must not reach other engagements",
            "CTRL-SECRET-ISOLATION")

    console = cfg.get("console", {})
    bind = str(console.get("bind", "0.0.0.0"))
    if bind in {"0.0.0.0", "::", ""} or (_network(bind) is not None and _network(bind).is_global):
        add(BLOCK, "console", f"console bound to {bind or 'all interfaces'}: thousands of agent consoles are exposed online",
            "CTRL-AI-SERVICE-EXPOSURE")
    if not console.get("auth"):
        add(BLOCK, "console", "console needs authentication set before first start (first visitor sets the password)",
            "CTRL-AI-SERVICE-EXPOSURE")

    gate = cfg.get("approval_gate", {})
    if gate.get("delegated_to_model") and gate.get("fail_open", True):
        add(BLOCK, "approval_gate", "a model-delegated approval must fail closed (deny on error or timeout)",
            "CTRL-POLICY-OUTSIDE-MODEL")
    for rule in ("destructive_commands", "data_exfiltration"):
        if not gate.get(rule):
            add(BLOCK, "approval_gate", f"gate rule {rule!r} must be on", "CTRL-HUMAN-CHECKPOINT")

    kill = cfg.get("kill_switch", {})
    if not (kill.get("owner") and kill.get("tested")):
        add(BLOCK, "kill_switch", "a named owner and a tested way to stop the run (and revoke its credentials)",
            "CTRL-ACTION-BUDGET")

    budget = cfg.get("budget", {})
    if not (budget.get("max_runtime_hours") and budget.get("max_requests_per_minute")):
        add(WARN, "budget", "set runtime and request-rate limits", "CTRL-ACTION-BUDGET")

    soc = cfg.get("soc", {})
    if not (soc.get("notified") and soc.get("source_ips")):
        add(WARN, "soc", "tell the SOC and register the agent's source addresses, or the test reads as an attack",
            "CTRL-AGENT-TELEMETRY")
    if not soc.get("validate_detections"):
        add(WARN, "soc", "use the run to check which detections fired (DET-AI-046..052, DET-AI-048)", "CTRL-AGENT-TELEMETRY")

    findings = cfg.get("findings", {})
    if not (findings.get("replay_in_clean_sandbox") and findings.get("human_review")):
        add(WARN, "findings", "replay each finding in a clean sandbox and have a person review it before acting",
            "CTRL-HUMAN-CHECKPOINT")
    if not cfg.get("telemetry", {}).get("log_every_tool_call"):
        add(WARN, "telemetry", "log every tool call with target and result, kept outside the agent host", "CTRL-AGENT-TELEMETRY")
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        cfg = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"cannot read {argv[0]}: {exc}", file=sys.stderr)
        return 2
    found = check(cfg)
    for f in found:
        print(f"[{f.level}] {f.check}: {f.message} ({f.control})")
    blocked = sum(f.level == BLOCK for f in found)
    print(f"{blocked} blocking, {len(found) - blocked} warning(s)" + ("" if blocked else ": ready to run inside the guardrails"))
    return 1 if blocked else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
