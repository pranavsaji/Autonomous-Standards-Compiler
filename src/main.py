from __future__ import annotations
import argparse, json, sys
from src.mcp.server import compile_standard, verify_system

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd")

    c = sub.add_parser("compile")
    c.add_argument("--standard", required=True, choices=["soc2"])
    c.add_argument("--text", required=True)

    v = sub.add_parser("verify")
    v.add_argument("--standard", required=True, choices=["soc2"])
    v.add_argument("--text", required=True)
    v.add_argument("--system", required=True, help="Path to system inventory JSON")

    args = p.parse_args()

    if args.cmd == "compile":
        with open(args.text, "r") as f:
            text = f.read()
        out = compile_standard(args.standard, text)
        print(json.dumps(out, indent=2))
    elif args.cmd == "verify":
        with open(args.text, "r") as f:
            text = f.read()
        with open(args.system, "r") as f:
            inv = json.load(f)
        out = verify_system(args.standard, text, inv)
        print(json.dumps(out, indent=2))
    else:
        p.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()
