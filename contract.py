# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *
import json


def pack(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


from itertools import product


def check(d):
    require(type(d) is list and len(d) == 2, "axes")
    for axis in d:
        require(type(axis) is list and len(axis) == 5, "five lines")
        for clue in axis:
            require(type(clue) is list and all(type(k) is int and k > 0 for k in clue) and sum(clue)+len(clue)<=6, "clue")


def runs(line):
    return [len(s) for s in line.split("0") if s]


def search(d, transpose):
    first, second = d[::-1] if transpose else d
    lines = [format(i, "05b") for i in range(32)]
    options = [[s for s in lines if runs(s) == clue] for clue in first]
    solutions = []
    for grid in product(*options):
        other = ["".join(col) for col in zip(*grid)]
        if [runs(s) for s in other] == second:
            solutions.append("/".join(other if transpose else grid))
    return dict(count=len(solutions), witnesses=sorted(solutions)[:2],
                status=("VOID" if not solutions else "UNIQUE" if len(solutions)==1 else "AMBIGUOUS"))


def solve(d):
    return search(d, False)


def audit(d):
    return search(d, True)


class RunPlate(gl.Contract):
    records: TreeMap[str, str]

    def __init__(self):
        pass

    @gl.public.write
    def submit(self, label: str, payload: str) -> None:
        require(label.isascii() and label.isalnum() and len(label) <= 32, "label")
        require(len(payload) <= 2048, "size")
        owner = str(gl.message.sender_address).lower()
        key = owner + ":" + label
        require(not self.records.get(key, ""), "used label")
        data = json.loads(payload)
        check(data)

        def leader():
            return pack(solve(data))

        def validator(result):
            if not isinstance(result, gl.vm.Return):
                return False
            return result.calldata == pack(audit(data))

        proof = gl.vm.run_nondet_unsafe(leader, validator)
        require(proof == pack(solve(data)), "invalid proof")
        self.records[key] = pack(dict(owner=owner, label=label, input=data, proof=json.loads(proof)))

    @gl.public.view
    def lookup(self, owner: str, label: str) -> str:
        return self.records.get(owner.lower() + ":" + label, "")
