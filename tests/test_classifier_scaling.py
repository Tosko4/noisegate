from __future__ import annotations

import time

from noisegate.engine import classify_command

# A multi-line script is one shlex pipeline (shlex does not split on newlines), so every
# unquoted "|" in it counts toward the same classifier recursion.
_OUTPUT = "x\n" * 50


def _script(pipes: int) -> str:
    return "\n".join(f"cat /tmp/f{i}.log | grep -E 'err' " for i in range(pipes))


def test_classify_command_time_does_not_grow_exponentially_with_pipes() -> None:
    # Before the memo, 10 pipes took ~35 s and 37 pipes never finished.
    # The bound is deliberately loose (CI noise); the unfixed code misses it by orders of magnitude.
    # 40+ pipes are left out: the memoised path is still super-linear there (~4 s locally),
    # which would make a 5 s bound flaky on slower CI runners.
    for pipes in (10, 24):
        started = time.perf_counter()
        classify_command(_script(pipes), _OUTPUT)
        assert time.perf_counter() - started < 5.0, f"{pipes} pipes classified too slowly"


def test_classify_command_memo_keeps_results_stable_across_repeated_calls() -> None:
    commands = [
        "pytest -q tests/ | tail -n 20",
        "cat README.md | head -n 5",
        "git diff HEAD~1 | grep -n TODO",
        "docker logs web 2>&1 | grep -i error | sort | uniq -c",
        _script(6),
    ]
    first = [classify_command(command, _OUTPUT) for command in commands]
    second = [classify_command(command, _OUTPUT) for command in commands]
    assert first == second
