from pdb import Pdb
from typing import Any

class HttpPdb(Pdb):
    def __init__(self) -> None:
        super().__init__()

    def do_quit(self, arg: Any) -> Any:
        return super().do_quit(arg)

def set_trace() -> None:
    pdb = HttpPdb()
    pdb.set_trace()
