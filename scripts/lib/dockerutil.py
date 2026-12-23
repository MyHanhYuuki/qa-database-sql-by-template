"""Docker CLI calls of the scripts (no shell): the database container, its image and the port it publishes.

Every call names the Docker context: QA_DOCKER_CONTEXT, default "default" (the engine of docker-compose.yml on this
machine). Another current context (a remote engine, Docker Desktop with several engines) is never used by accident.
Before db/load_snapshot.py feeds psql through docker exec, and before an official run, verify() checks that the
container runs the image digest pinned in docker-compose.yml and publishes 5432 on the host:port of the target
(QA_DB_HOST, QA_DB_PORT), so docker exec reaches the same server as the guarded connections (DB-14)."""
import json
import os
import re
import subprocess
from pathlib import Path

CONTEXT = "QA_DOCKER_CONTEXT"
LOOPBACK_IPS = {"127.0.0.1", "::1"}


def context():
    return os.environ.get(CONTEXT) or "default"


def cmd(*args):
    return ["docker", "--context", context(), *args]


def pinned_image(root):
    p = Path(root) / "docker-compose.yml"
    m = re.search(r"^\s*image:\s*(\S+@sha256:[0-9a-f]{64})", p.read_text(encoding="utf-8"), re.M) if p.is_file() else None
    return m.group(1) if m else None


def container_info(container):
    """Image id, repo digests and port bindings of the container; {"error": …} when docker cannot tell."""
    try:
        r = subprocess.run(cmd("inspect", "--format", "{{.Image}}|{{json .HostConfig.PortBindings}}", container),
                           capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            return {"container": container, "context": context(), "error": r.stderr.strip()[:200]}
        iid, ports = r.stdout.strip().split("|", 1)
        dg = subprocess.run(cmd("image", "inspect", "--format", "{{json .RepoDigests}}", iid),
                            capture_output=True, text=True, timeout=30)
        return {"container": container, "context": context(), "image_id": iid,
                "repo_digests": json.loads(dg.stdout or "[]") if dg.returncode == 0 else [],
                "ports": json.loads(ports or "null") or {}}
    except (OSError, subprocess.TimeoutExpired, ValueError) as e:
        return {"container": container, "context": context(), "error": str(e)[:200]}


def verify(info, pinned, host, port):
    """Problems (list of text) of the container against the pinned image and the target host:port."""
    if info.get("error"):
        return [f"container {info.get('container')} (context {info.get('context')}): {info['error']}"]
    issues = []
    if not (pinned and any(d.split("@")[-1] == pinned.split("@")[-1] for d in info.get("repo_digests", []))):
        issues.append(f"container {info['container']} không chạy ảnh ghim {pinned} ({info.get('repo_digests')})")
    binds = (info.get("ports") or {}).get("5432/tcp") or []
    # GitHub Actions publishes service ports on every interface of the runner, which lives only for the job
    wildcard = {"", "0.0.0.0", "::"} if os.environ.get("GITHUB_ACTIONS") == "true" else set()
    ok_ip = LOOPBACK_IPS | wildcard
    if not any(str(b.get("HostPort")) == str(port) and (b.get("HostIp") or "") in ok_ip for b in binds):
        issues.append(f"container {info['container']} không mở 5432 ở {host}:{port} (cổng công bố: {binds or 'không có'})")
    return issues
