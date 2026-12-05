import re
import sys
from pathlib import Path

for p in sys.argv[1:]:
    p = Path(p)
    s = p.read_text(encoding="utf-8")
    body = re.sub(r"(?<!\\)%.*", "", s)  # strip comments
    issues = []
    depth = 0
    for i, line in enumerate(body.split("\n"), 1):
        for m in re.finditer(r"(?<!\\)[{}]", line):
            depth += 1 if m.group() == "{" else -1
            if depth < 0:
                issues.append(f"line {i}: unmatched }}")
                depth = 0
    if depth:
        issues.append(f"{depth} unclosed {{")
    stack = []
    for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", body):
        if m.group(1) == "begin":
            stack.append(m.group(2))
        elif not stack or stack.pop() != m.group(2):
            issues.append(f"env mismatch at \\end{{{m.group(2)}}}")
    if stack:
        issues.append(f"unclosed envs {stack}")
    labels = set(re.findall(r"\\label\{([^}]+)\}", body))
    for r in re.findall(r"\\ref\{([^}]+)\}", body):
        if r not in labels:
            issues.append(f"undefined ref {r}")
    for g in re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", body):
        if not (p.parent / g).exists():
            issues.append(f"missing figure {g}")
    bib = (p.parent / "refs.bib").read_text(encoding="utf-8")
    keys = set(re.findall(r"@\w+\{([^,]+),", bib))
    for c in re.findall(r"\\cite[pt]?\{([^}]+)\}", body):
        for k in c.split(","):
            if k.strip() not in keys:
                issues.append(f"missing bib key {k.strip()}")
    for i, line in enumerate(body.split("\n"), 1):
        if "&" in line and line.rstrip().endswith("\\") and not line.rstrip().endswith("\\\\"):
            issues.append(f"line {i}: table row ends with single backslash")
    print(p, "OK" if not issues else issues)
