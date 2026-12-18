"""Check the complete binary clause transition table and its two-input energy."""
import json
from itertools import product
from pathlib import Path

def verify(name):
    rule = json.loads(Path(__file__).with_name(name).read_text(encoding="utf-8"))
    step = rule["next"]
    if rule["initial"] != 0 or rule["energy"] != [0, 1]:
        raise ValueError("initial or final state")
    if len(step) != 2 or any(len(row) != 2 for row in step):
        raise ValueError("shape")
    for a, x in product(range(2), repeat=2):
        if step[a][x] != (a + x) % 2:
            raise ValueError("transition")
    for x, y in product(range(2), repeat=2):
        value = rule["energy"][step[step[rule["initial"]][x]][y]]
        if value != int(x != y):
            raise ValueError("equality")

if __name__ == "__main__":
    verify("parity.json")
    print("4 transitions and 4 equality cases passed")
    try:
        verify("altered.json")
    except ValueError as error:
        if str(error) != "transition":
            raise
        print("altered transition rejected")
    else:
        raise RuntimeError("negative control was accepted")
