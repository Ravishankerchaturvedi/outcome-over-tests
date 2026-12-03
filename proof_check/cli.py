import argparse
import json
import sys

from . import core
from .snippet import SNIPPET


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="proof-check",
        description="Check a proof folder, or print the AGENTS.md / CLAUDE.md snippet.")
    parser.add_argument("proof_dir", nargs="?", default=None,
                        help="proof folder containing proof.md (and order.md)")
    parser.add_argument("--order", default=None)
    parser.add_argument("--json", action="store_true",
                        help="print one machine-readable JSON result")
    parser.add_argument("--snippet", action="store_true",
                        help="print the paste-ready AGENTS.md / CLAUDE.md snippet and exit")
    args = parser.parse_args(argv)

    if args.snippet:
        if args.json:
            print(json.dumps({"ok": True, "result": {"status": "PASS", "snippet": SNIPPET}}))
        else:
            sys.stdout.write(SNIPPET)
        sys.exit(0)

    if not args.proof_dir:
        parser.error("proof_dir is required unless --snippet is given")

    reasons, rc = core.check_proof(args.proof_dir, args.order)
    if args.json:
        if reasons:
            print(json.dumps({
                "ok": False,
                "error": {
                    "code": "PROOF_CHECK_FAILED",
                    "message": "proof check failed",
                    "reasons": reasons,
                },
            }))
        else:
            print(json.dumps({
                "ok": True,
                "result": {"status": "PASS", "proof_dir": args.proof_dir},
            }))
        sys.exit(rc)
    if reasons:
        for r in reasons:
            print(r, file=sys.stderr)
    else:
        print("PASS")
    sys.exit(rc)


if __name__ == "__main__":
    main()
