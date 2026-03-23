from operation import Operation


class Occupied:
    def __init__(self, load_op: 'Operation', unload_op: 'Operation'):
        self.load_op = load_op
        self.unload_op = unload_op

    def start(self) -> int:
        return self.load_op.start

    def end(self) -> int:
        return self.unload_op.end()
