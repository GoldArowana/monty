# === sentinel is the left operand, with reflected equality and identity shortcuts ===
comparisons = []


class Comparable:
    def __init__(self, name, equal):
        self.name = name
        self.equal = equal

    def __eq__(self, _other):
        comparisons.append(self.name)
        return self.equal


sentinel = Comparable('sentinel', True)
item = Comparable('item', False)
assert next(iter(lambda: item, sentinel), None) is None
assert comparisons == ['sentinel']

comparisons.clear()
sentinel.equal = False
item.equal = True
assert next(iter(lambda: item, sentinel)) is item
assert comparisons == ['sentinel']

comparisons.clear()
sentinel.equal = NotImplemented
assert next(iter(lambda: item, sentinel), None) is None
assert comparisons == ['sentinel', 'item']

comparisons.clear()
sentinel.equal = False
assert next(iter(lambda: sentinel, sentinel), None) is None
assert comparisons == []
