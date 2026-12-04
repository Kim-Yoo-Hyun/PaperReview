#!/usr/bin/env python3
"""PreToolUse hook: block installs and builds of experiment code on the host.

CLAUDE.md (실행 환경) keeps baseline code, simulators, training/evaluation code
and their dependencies inside local Docker. This regex-level check is a safety
net, not isolation. Commands run inside a container (docker/podman ...) pass.
MCP servers and skill tools are out of scope: `uvx`, `uv tool run|install`,
`npx` and `pipx` are not blocked. The user can still run anything with `!`.
"""

from __future__ import annotations

import json
import re
import shlex
import sys

CONTAINER = {"docker", "podman", "nerdctl", "singularity", "apptainer"}
WRAPPERS = {"sudo", "env", "command", "nohup", "time", "nice", "exec"}
SHELLS = {"bash", "sh", "zsh", "dash"}
OPERATORS = {"&&", "||", ";", "|", "&", "\n", ";;", "|&"}
PYTHON = re.compile(r"^python(\d+(\.\d+)?)?$")


def blocked(tokens: list[str]) -> str | None:
    """Return the matched rule for one simple command, or None."""
    while tokens and (tokens[0] in WRAPPERS or re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tokens[0]) or tokens[0].startswith("-")):
        tokens = tokens[1:]
    if not tokens:
        return None
    prog = tokens[0].rsplit("/", 1)[-1]
    args = tokens[1:]
    if prog in CONTAINER:
        return None
    if prog in SHELLS and "-c" in args[:-1]:
        return check(args[args.index("-c") + 1])
    if prog == "eval" and args:
        return check(" ".join(args))
    if prog in {"pip", "pip3"} and args[:1] in (["install"], ["download"]):
        return f"{prog} {args[0]}"
    if PYTHON.match(prog):
        if args[:3] in (["-m", "pip", "install"], ["-m", "pip", "download"]):
            return "python -m pip install"
        if args[:1] == ["setup.py"] and set(args[1:]) & {"install", "develop", "build_ext", "build"}:
            return "python setup.py build/install"
    if prog == "uv" and (args[:2] in (["pip", "install"], ["pip", "sync"]) or args[:1] in (["sync"], ["add"])):
        return "uv " + " ".join(args[:2])
    if prog in {"conda", "mamba", "micromamba"} and set(args[:2]) & {"install", "create", "update", "upgrade"}:
        return f"{prog} {' '.join(args[:2])}"
    if prog in {"apt", "apt-get", "aptitude"} and set(args) & {"install", "build-dep", "upgrade", "dist-upgrade"}:
        return f"{prog} install"
    if prog == "dpkg" and set(args) & {"-i", "--install"}:
        return "dpkg -i"
    if prog == "colcon" and args[:1] == ["build"]:
        return "colcon build"
    if prog in {"catkin_make", "catkin_make_isolated"} or (prog == "catkin" and args[:1] == ["build"]):
        return "catkin build"
    if prog == "rosdep" and args[:1] == ["install"]:
        return "rosdep install"
    if prog == "nvcc":
        return "nvcc"
    if prog == "make" and "install" in args:
        return "make install"
    if prog == "cmake" and set(args) & {"--build", "--install"}:
        return "cmake --build/--install"
    return None


def check(command: str) -> str | None:
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|")
        lexer.whitespace_split = True
        lexer.commenters = ""
        tokens = list(lexer)
    except ValueError:
        tokens = command.split()
    current: list[str] = []
    for token in tokens + [";"]:
        if token in OPERATORS or set(token) <= set(";&|"):
            if current and (hit := blocked(current)):
                return hit
            current = []
        else:
            current.append(token)
    return None


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return
    if event.get("tool_name") != "Bash":
        return
    command = (event.get("tool_input") or {}).get("command") or ""
    hit = None
    for line in command.splitlines() or [command]:
        hit = check(line)
        if hit:
            break
    if not hit:
        return
    reason = (
        f"Host 설치·빌드 차단({hit}): CLAUDE.md 실행 환경에 따라 실험·테스트·재현 코드와 그 의존성은 "
        "로컬 Docker 안에서 설치·빌드한다(docker run/exec/build). MCP 서버·skill 도구는 "
        "`uvx`, `uv tool run`, `uv tool install`, `npx`로 실행한다. 꼭 Host에서 실행해야 하면 "
        "사용자에게 이유를 말하고 사용자가 `!` 접두어로 직접 실행하게 한다."
    )
    json.dump({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
