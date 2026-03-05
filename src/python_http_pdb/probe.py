from pdb import Pdb


class HttpPdb(Pdb):
    def __init__(self) -> None:
        super().__init__()

    def do_quit(self, arg: str) -> bool | None:
        return super().do_quit(arg)


def set_trace() -> None:
    pdb = HttpPdb()
    pdb.set_trace()
