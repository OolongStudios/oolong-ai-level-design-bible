"""Softlock Checker: proves a level with keys, locks and switches can't strand the player.

    python softlock_check.py map.json [--max-states N]

Prints SOLVABLE, SOFTLOCK (with the moves into a stuck state), UNSOLVABLE or TOO BIG.
Exit code 0 only for SOLVABLE. Map format: see "Softlock Checker" in the bible.
Plain Python 3.8+, standard library only, no engine.
"""
import json
import sys
from collections import deque


def need(text):
    """'hook' -> hook >= 1, 'boots:2' -> boots >= 2, '!crystal' -> crystal is off (0)."""
    if text.startswith("!"):
        return text[1:], 0, True
    name, _, level = text.partition(":")
    return name, int(level or 1), False


class Level:
    def __init__(self, path):
        with open(path, encoding="utf8") as f:
            m = json.load(f)
        self.rooms, self.start, self.goal, self.warp = m["rooms"], m["start"], m["goal"], m.get("warp_to")
        self.doors = []
        for d in m["doors"]:
            uses = d.get("uses", [])
            self.doors.append((d["from"], d["to"], [need(n) for n in d.get("needs", [])],
                               [uses] if isinstance(uses, str) else uses, d.get("one_way", False)))
        named = {self.start, self.goal, self.warp or self.start} | {r for d in self.doors for r in d[:2]}
        if named - set(self.rooms):
            print(f"ERROR: not listed in rooms: {', '.join(sorted(named - set(self.rooms)))}", file=sys.stderr)
            sys.exit(2)
        start_items = m.get("start_items", {})
        given = set(start_items)
        for r in self.rooms.values():
            given |= set(r.get("gives", []) + r.get("toggles", []))
        asked = {n for d in self.doors for n, _, _ in d[2]} | {k for d in self.doors for k in d[3]}
        for item in sorted(asked - given):
            print(f"note: nothing gives '{item}', so doors needing it never open")
        self.items = sorted(given | asked)
        self.idx = {item: i for i, item in enumerate(self.items)}
        inv = tuple(start_items.get(item, 0) for item in self.items)
        # A state is (room, item counts, doors already unlocked, rooms already looted).
        self.start_state = self.enter(self.start, inv, frozenset(), frozenset(), "start")[1]

    def enter(self, room, inv, opened, looted, label):
        gives = self.rooms[room].get("gives", [])
        if room in looted or not gives:
            return label, (room, inv, opened, looted)
        inv = list(inv)
        for item in gives:
            inv[self.idx[item]] += 1         # picking an item up twice = tier 2
        return f"{label} [got {', '.join(gives)}]", (room, tuple(inv), opened, looted | {room})

    def has(self, inv, name, level, off):
        return inv[self.idx[name]] == 0 if off else inv[self.idx[name]] >= level

    def moves(self, state):
        """Every move from a state, as (label, next state)."""
        room, inv, opened, looted = state
        for i, (a, b, needs, uses, one_way) in enumerate(self.doors):
            if room != a and (one_way or room != b):
                continue
            if not all(self.has(inv, *n) for n in needs):
                continue
            to = b if room == a else a
            label, new_inv, new_opened = f"{room} -> {to}", inv, opened
            if uses and i not in opened:     # keys are spent once, then the door stays open
                spent = list(inv)
                for key in uses:
                    spent[self.idx[key]] -= 1
                if min(spent) < 0:
                    continue
                new_inv, new_opened = tuple(spent), opened | {i}
                label += f" (used {', '.join(uses)})"
            yield self.enter(to, new_inv, new_opened, looted, label)
        for flag in self.rooms[room].get("toggles", []):  # on/off switch, hit as often as you like
            flipped = list(inv)
            flipped[self.idx[flag]] = 0 if inv[self.idx[flag]] else 1
            label = f"hit {flag} in {room} -> {'on' if flipped[self.idx[flag]] else 'off'}"
            yield label, (room, tuple(flipped), opened, looted)
        if self.warp and room != self.warp:
            yield self.enter(self.warp, inv, opened, looted, f"warp {room} -> {self.warp}")

    def describe(self, state):
        room, inv, _, _ = state
        held = [n if c == 1 else f"{n} x{c}" for n, c in zip(self.items, inv) if c]
        return f"in {room}, holding {', '.join(held) or 'nothing'}"


def check(path, max_states=500_000):
    """Returns (verdict, lines to print)."""
    lv = Level(path)
    parent = {lv.start_state: None}          # state -> (previous state, move label); dict keeps BFS order
    back = {}                                # state -> states that lead to it
    queue = deque([lv.start_state])
    while queue:
        state = queue.popleft()
        if state[0] == lv.goal:
            continue                         # reaching the goal ends the run
        for label, nxt in lv.moves(state):
            back.setdefault(nxt, []).append(state)
            if nxt not in parent:
                if len(parent) >= max_states:
                    return "TOO BIG", [f"TOO BIG: over {max_states} states. "
                                       "Split the level into parts or raise --max-states."]
                parent[nxt] = (state, label)
                queue.append(nxt)
    # Walk backwards from every goal state: anything not reached can never finish.
    good = {s for s in parent if s[0] == lv.goal}
    queue = deque(good)
    while queue:
        for prev in back.get(queue.popleft(), []):
            if prev not in good:
                good.add(prev)
                queue.append(prev)
    if lv.start_state not in good:
        return "UNSOLVABLE", [f"UNSOLVABLE: {lv.goal} can't be reached at all ({len(parent)} states)."]
    stuck = next((s for s in parent if s not in good), None)   # first in BFS order = shortest way to get stuck
    if stuck is None:
        return "SOLVABLE", [f"SOLVABLE: every one of {len(parent)} reachable states can still reach {lv.goal}."]
    path, s = [], stuck
    while parent[s]:
        s, label = parent[s]
        path.append(label)
    bad = sum(s not in good for s in parent)
    return "SOFTLOCK", [f"SOFTLOCK: {bad} of {len(parent)} reachable states can never reach {lv.goal}.",
                        f"Stuck {lv.describe(stuck)}, after:"] + [f"  {i}. {l}" for i, l in enumerate(reversed(path), 1)]


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        sys.exit(__doc__)
    cap = int(args[args.index("--max-states") + 1]) if "--max-states" in args else 500_000
    verdict, lines = check(args[0], cap)
    print("\n".join(lines))
    sys.exit(0 if verdict == "SOLVABLE" else 1 if verdict in ("SOFTLOCK", "UNSOLVABLE") else 2)
