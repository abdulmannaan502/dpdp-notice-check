import argparse, json, sys
from .checker import analyze, to_markdown

def main(argv=None):
    p = argparse.ArgumentParser(prog="dpdp-check", description="Screen a privacy policy against DPDP Rule 3 themes.")
    p.add_argument("file", help="text file with the privacy policy ('-' for stdin)")
    p.add_argument("--json", action="store_true", help="JSON output")
    a = p.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    r = analyze(text)
    print(json.dumps(r, indent=2) if a.json else to_markdown(r))
    return 0 if r["score"] >= 50 else 1

if __name__ == "__main__":
    raise SystemExit(main())
