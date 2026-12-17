#!/usr/bin/env python3
"""Verify a Column-3 re-derivation script in an isolated subprocess + UBP AST lint.
Enforces UBP D7/D3 (no float literals, no float() casts, no float format specs,
no random/hashlib, no non-stdlib local imports that break isolated execution).
Usage: python3 verify_column3.py SCRIPT.py [--expect EXPECTED] [--timeout N] [--key K]
       python3 verify_column3.py --code "print(2+2)" [--expect 4]
Exit: 0=VERIFIED, 1=MISMATCH, 2=error/timeout/UBP_VIOLATION.
"""
import argparse, ast, subprocess, sys, tempfile, os, re


BANNED_MODULES = {"random", "hashlib", "numpy", "scipy", "mpmath"}
ALLOWED_STDLIB = {
    "__future__", "fractions", "math", "itertools", "functools",
    "operator", "dataclasses", "typing", "collections", "decimal"
}


def audit_ubp_ast(source: str) -> list[str]:
    violations = []
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        return [f"SyntaxError: {e}"]
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"Line {node.lineno}: UBP D7 violation — float literal {node.value!r}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "round"}:
                violations.append(f"Line {node.lineno}: UBP D7 violation — call to {node.func.id}()")
        if isinstance(node, ast.ClassDef):
            for base in node.bases:
                if isinstance(base, ast.Name) and base.id == "float":
                    violations.append(f"Line {node.lineno}: UBP D7 violation — class {node.name!r} subclasses float")
        if isinstance(node, ast.FormattedValue) and node.format_spec is not None:
            spec_str = ast.unparse(node.format_spec)
            if re.search(r"[fFeEgG]", spec_str):
                violations.append(f"Line {node.lineno}: UBP D7 violation — float format spec {spec_str!r}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BANNED_MODULES or root not in ALLOWED_STDLIB:
                    violations.append(f"Line {node.lineno}: Import {alias.name!r} violates UBP self-containment/stdlib rule")
        if isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if node.level > 0 or root in BANNED_MODULES or root not in ALLOWED_STDLIB:
                violations.append(f"Line {node.lineno}: From-import {node.module!r} violates UBP self-containment/stdlib rule")
    return violations


def last_meaningful_line(text):
    for line in reversed(text.splitlines()):
        s = line.strip()
        if s and not s.startswith("#"):
            return s
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script", nargs="?")
    ap.add_argument("--code")
    ap.add_argument("--expect")
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--key")
    args = ap.parse_args()
    if not args.script and not args.code:
        ap.error("provide a script path or --code")
    if args.code:
        src = args.code
        tmp = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False)
        tmp.write(src); tmp.close()
        path, cleanup = tmp.name, True
    else:
        path, cleanup = os.path.abspath(args.script), False
        with open(path, "r", encoding="utf-8") as f:
            src = f.read()


    ubp_errors = audit_ubp_ast(src)
    if ubp_errors:
        if cleanup:
            try: os.unlink(path)
            except OSError: pass
        print("UBP AUDIT FAILED:")
        for err in ubp_errors:
            print("  - " + err)
        return 2


    try:
        cwd = os.path.dirname(path) if not args.code else tempfile.gettempdir()
        proc = subprocess.run([sys.executable, path], capture_output=True,
                              text=True, timeout=args.timeout, cwd=cwd)
    except subprocess.TimeoutExpired:
        print(f"ERROR: timed out after {args.timeout}s"); return 2
    except OSError as e:
        print(f"ERROR: could not run: {e}"); return 2
    finally:
        if cleanup:
            try: os.unlink(path)
            except OSError: pass
    if proc.returncode != 0:
        print(f"ERROR: exit code {proc.returncode}")
        if proc.stderr: print(proc.stderr.strip())
        return 2
    out = proc.stdout.strip()
    if args.key:
        actual = None
        for line in out.splitlines():
            if "=" in line:
                k, _, v = line.partition("=")
                if k.strip() == args.key:
                    actual = v.strip(); break
        if actual is None:
            print(f"ERROR: no key '{args.key}'"); print(out); return 2
    else:
        actual = last_meaningful_line(out)
    if args.expect is None:
        print("OUTPUT:"); print(out); print(f"FINAL: {actual!r}"); return 0
    expected = args.expect.strip()
    if actual == expected:
        print(f"VERIFIED: {actual!r} == {expected!r}"); return 0
    print(f"MISMATCH: {actual!r} != {expected!r}"); print(out); return 1


if __name__ == "__main__":
    sys.exit(main())