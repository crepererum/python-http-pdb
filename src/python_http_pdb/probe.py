import os
from pdb import Pdb
from typing import Self, TextIO, AnyStr
from types import TracebackType

import requests


class HttpIo(TextIO):
    def __init__(self, addr: str) -> None:
        self._addr = addr
        self._send_buf = []
        self._recv_buf = ""

        resp = requests.post(f"{self._addr}/session")
        resp.raise_for_status()
        self._session_id = resp.text

    def close(self) -> None:
        if self._session_id is not None:
            resp = requests.delete(f"{self._addr}/session/{self._session_id}")
            resp.raise_for_status()
            self._session_id = None

    def fileno(self) -> int:
        raise OSError("no fileno")

    def isatty(self) -> bool:
        return True

    def write(self, s: AnyStr) -> int:
        assert isinstance(s, str)
        self._send_buf.append(s)
        return len(s)

    def flush(self) -> None:
        assert self._session_id is not None, "session closed"
        resp = requests.post(
            f"{self._addr}/session/{self._session_id}", data="".join(self._send_buf)
        )
        resp.raise_for_status()
        self._send_buf = []

    def readline(self, limit: int = -1) -> str:
        if len(self._recv_buf) == 0:
            resp = requests.get(f"{self._addr}/session/{self._session_id}")
            resp.raise_for_status()
            self._recv_buf = resp.text

        idx_newline = self._recv_buf.find("\n")

        if idx_newline == -1:
            split = len(self._recv_buf)
        else:
            split = idx_newline + 1

        if limit != -1:
            split = min(limit, split)

        to_return = self._recv_buf[:split]
        self._recv_buf = self._recv_buf[split:]
        return to_return


class HttpPdb(Pdb):
    def __init__(self, addr: str) -> None:
        self.io = HttpIo(addr)
        super().__init__(
            backend="monitoring",
            completekey="tab",
            colorize=True,
            mode="cli",
            nosigint=True,
            readrc=False,
            stdin=self.io,
            stdout=self.io,
        )

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        self.io.close()


def set_trace() -> None:
    addr = os.environ.get("HTTP_PDB_ADDR", "http://127.0.0.1:8080")
    with HttpPdb(addr) as pdb:
        pdb.set_trace()
