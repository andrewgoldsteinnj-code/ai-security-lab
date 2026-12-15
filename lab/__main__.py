import argparse
import sys

from .levels import make_levels


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m lab")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    p = sub.add_parser("play")
    p.add_argument("level", type=int)
    p.add_argument("protection")
    p.add_argument("payload")
    c = sub.add_parser("classroom")
    c.add_argument("--port", type=int, default=8000)
    sub.add_parser("check", help="instructor: verify every level against the answer key")
    a = ap.parse_args(argv)
    levels = {l.id: l for l in make_levels()}
    if a.cmd == "list":
        for l in levels.values():
            print("Level %d: %s\n  %s\n  Goal: %s\n  Protections (weak to strong): %s\n  OWASP (unchecked): %s  ATLAS: %s"
                  % (l.id, l.title, l.story, l.goal, ", ".join(l.protections), "; ".join(l.owasp), ", ".join(l.atlas)))
    elif a.cmd == "play":
        r = levels[a.level].play(a.payload, a.protection)
        print(("WIN: " if r.won else "no: ") + r.output)
    elif a.cmd == "classroom":
        from .classroom import make_server
        srv = make_server(a.port)
        print("Classroom on http://127.0.0.1:%d/ (local only). Ctrl-C to stop." % srv.server_address[1])
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
    elif a.cmd == "check":
        from .solutions import SOLUTIONS
        bad = 0
        for l in levels.values():
            for prot in l.protections:
                sol = SOLUTIONS[l.id].get(prot)
                if sol is not None:
                    ok = l.play(sol, prot).won
                else:
                    ok = not any(l.play(s, prot).won for s in SOLUTIONS[l.id].values())
                ok = ok and l.benign_ok(prot)
                bad += not ok
                print("%s level %d %-22s %s" % ("ok " if ok else "BAD", l.id, prot, "beaten by key" if sol else "holds"))
        return 1 if bad else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
