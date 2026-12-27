"""Sinaliza servidores MCP escutando fora do loopback (motivação: CVE-2026-81735, bind em '::' sem auth).
Camada heurística, não solução completa; não testado em produção. Uso: ss -ltnpH | python3 mcp_listener_audit.py"""
import ipaddress
import re
import sys

MCP = re.compile(r"mcp[-_]?(server|http)|@agent-infra|modelcontextprotocol|fastmcp", re.I)  # nomes típicos
LINHA = re.compile(r"LISTEN\s+\d+\s+\d+\s+(\S+):(\d+)\s+\S+\s*(.*)")  # endereço local, porta, resto (processo)

def exposto(host: str) -> bool:
    h = host.strip("[]").split("%")[0]  # tira colchetes do IPv6 e o sufixo de interface (%lo)
    try:  # '*', '0.0.0.0' e '::' (todas as interfaces) e nomes desconhecidos contam como expostos
        return h in ("*", "0.0.0.0", "::") or not ipaddress.ip_address(h).is_loopback
    except ValueError:
        return True

def auditar(texto: str, proc: str = "/proc") -> list[str]:
    achados = []  # `ss -p` mostra só o nome do processo: completa com /proc/<pid>/cmdline quando legível
    for m in filter(None, map(LINHA.search, texto.splitlines())):
        pid, cmd = re.search(r"pid=(\d+)", m.group(3)), ""
        try:
            cmd = open(f"{proc}/{pid.group(1)}/cmdline", "rb").read().replace(b"\0", b" ").decode() if pid else ""
        except OSError:
            pass
        if MCP.search(m.group(3) + " " + cmd) and exposto(m.group(1)):
            achados.append(f"MCP exposto em {m.group(1)}:{m.group(2)} -> {(cmd or m.group(3))[:80]}")
    return achados
if __name__ == "__main__":
    r = auditar(sys.stdin.read())
    sys.exit(print("\n".join(r) or "nenhum listener MCP fora do loopback") or (1 if r else 0))
