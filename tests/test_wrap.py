from __future__ import annotations

import os
import sys
from typing import NoReturn

import pytest

import noisegate.wrap as wrap_module
from noisegate.engine import NoisegateOptions
from noisegate.wrap import run_wrapped_command


def test_wrapped_command_fails_open_when_reducer_raises(monkeypatch) -> None:
    def boom(*_args: object, **_kwargs: object) -> NoReturn:
        raise RuntimeError("boom")

    monkeypatch.setattr(wrap_module, "reduce_text", boom)

    result = run_wrapped_command(
        [sys.executable, "-c", "print('raw output')"],
        options=NoisegateOptions(max_chars=1),
    )

    assert result.exit_code == 0
    assert result.text == f"raw output{os.linesep}"
    assert result.metadata["mode"] == "fail_open"


@pytest.mark.parametrize("raw", [False, True])
@pytest.mark.parametrize("character", ["é", "€", "🙂"])
def test_wrapped_command_preserves_utf8_across_pipe_reads(raw: bool, character: str) -> None:
    expected = "a" * 8191 + character + "z"
    result = run_wrapped_command(
        [sys.executable, "-c", f"import sys; sys.stdout.buffer.write({expected.encode()!r})"],
        command="cat",
        raw=raw,
    )

    assert result.exit_code == 0
    assert not result.capture_truncated
    assert result.text == expected
    assert result.stdout == expected
    assert result.stderr == ""


@pytest.mark.parametrize(
    ("payload", "cap"),
    [
        (b"A" * 8191 + b"\xe2\x82", 9000),
        (b"A" * 8191 + b"\xe2B", 9000),
        (("A" * 8191 + "€Z").encode(), 8192),
        (("A" * 8191 + "€Z").encode(), 8193),
        (("A" * 8191 + "€Z").encode(), 8195),
        (b"Z", 0),
    ],
    ids=["incomplete", "malformed", "cap-8192", "cap-8193", "exact-cap", "zero-cap"],
)
def test_wrapped_command_decodes_captured_prefix(payload: bytes, cap: int) -> None:
    result = run_wrapped_command(
        [sys.executable, "-c", f"import sys; sys.stdout.buffer.write({payload!r})"],
        raw=True,
        max_capture_bytes=cap,
    )
    expected = payload[:cap].decode("utf-8", errors="replace")
    if len(payload) > cap:
        expected += wrap_module.CAPTURE_TRUNCATED_SUFFIX

    assert result.exit_code == 0
    assert result.capture_truncated == (len(payload) > cap)
    assert result.text == result.stdout == expected
