"""Tiny s-expression structure checker for KiCad files (finds unclosed blocks)."""
import sys


def check(path):
    s = open(path, encoding="utf-8").read()
    i = 0
    stack = []
    line = 1
    while i < len(s):
        ch = s[i]
        if ch == "\n":
            line += 1
            i += 1
        elif ch.isspace():
            i += 1
        elif ch == "(":
            stack.append(line)
            i += 1
        elif ch == ")":
            if not stack:
                print(path, "extra ) at line", line)
            else:
                stack.pop()
            i += 1
        elif ch == '"':
            i += 1
            while i < len(s) and s[i] != '"':
                if s[i] == "\\":
                    i += 1
                elif s[i] == "\n":
                    line += 1
                i += 1
            i += 1
        else:
            while i < len(s) and not s[i].isspace() and s[i] not in '()"':
                i += 1
    print(path, "unclosed blocks opened at lines:", stack[:12])


for p in sys.argv[1:]:
    check(p)
