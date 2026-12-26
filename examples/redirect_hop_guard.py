#!/usr/bin/env python3
"""Valida cada salto de redirect antes de um agente seguir a URL (fetch-mcp, CVE-2026-159632).

Defesa do digest de 2026-12-25. O fetch-mcp checava SSRF só na primeira URL; um redirect para IP literal caía em
loopback, rede privada ou metadados de nuvem e a resposta voltava ao modelo. Aqui cada salto é checado: esquema
http/https, sem credenciais na URL, e o destino (nome resolvido ou IP literal, inclusive IPv6 mapeado em IPv4) não pode
ser loopback, privado, link-local, CGNAT, multicast, reservado ou não especificado. O código decide; o modelo só pede.
Camada de política, não substitui um proxy de saída. Somente stdlib.   python examples/redirect_hop_guard.py <url> [<url> ...]
Saída 1 = algum salto bloqueado.
"""
import ipaddress
import json
import socket
import sys
from urllib.parse import urlsplit

ALLOWED_SCHEMES = {"http", "https"}
CGNAT = ipaddress.ip_network("100.64.0.0/10")


def _blocked_ip(ip: ipaddress._BaseAddress) -> str:
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped:
        ip = ip.ipv4_mapped
    for name in ("is_loopback", "is_link_local", "is_private", "is_multicast", "is_reserved", "is_unspecified"):
        if getattr(ip, name):
            return name[3:]
    if isinstance(ip, ipaddress.IPv4Address) and ip in CGNAT:
        return "cgnat"
    return ""


def check_hop(url: str, resolve=socket.getaddrinfo) -> str:
    """Devolve '' se o salto pode ser seguido, ou o motivo do bloqueio."""
    parts = urlsplit(url)
    if parts.scheme.lower() not in ALLOWED_SCHEMES:
        return f"esquema não permitido: {parts.scheme or '(vazio)'}"
    if parts.username or parts.password:
        return "credenciais embutidas na URL"
    host = (parts.hostname or "").rstrip(".")
    if not host:
        return "sem host"
    try:
        ips = [ipaddress.ip_address(host)]
    except ValueError:
        try:
            ips = {ipaddress.ip_address(info[4][0].split("%")[0]) for info in resolve(host, None)}
        except (OSError, ValueError):
            return f"não resolve: {host}"
    for ip in ips:
        why = _blocked_ip(ip)
        if why:
            return f"destino {why}: {ip}"
    return ""


def check_chain(urls: list[str], resolve=socket.getaddrinfo) -> dict:
    hops = [{"url": u, "blocked": check_hop(u, resolve)} for u in urls]
    return {"hops": hops, "allowed": not any(h["blocked"] for h in hops)}


if __name__ == "__main__":
    report = check_chain(sys.argv[1:])
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(0 if report["allowed"] else 1)
