#!/usr/bin/env python3
"""Dead code elimination pass."""
import sys, re
def eliminate_dead_code(code):
    lines=code.strip().split('\n'); used=set(); changed=True
    # Find all used variables (RHS of assignments, conditions, prints)
    while changed:
        changed=False; new_used=set()
        for line in lines:
            line=line.strip()
            if '=' in line and not line.startswith('if') and not line.startswith('print'):
                lhs=line.split('=')[0].strip(); rhs=line.split('=',1)[1]
                if lhs in used:
                    new_used.update(re.findall(r'\b([a-zA-Z_]\w*)\b',rhs))
            elif line.startswith('print') or line.startswith('return') or line.startswith('if'):
                new_used.update(re.findall(r'\b([a-zA-Z_]\w*)\b',line))
        if new_used-used: used|=new_used; changed=True
    # Remove dead assignments
    live=[]
    for line in lines:
        line=line.strip()
        if '=' in line and not line.startswith('if') and not line.startswith('print'):
            lhs=line.split('=')[0].strip()
            if lhs not in used: print(f"  [DEAD] {line}"); continue
        live.append(line)
    return '\n'.join(live)
code="""a = 1
b = 2
c = a + b
d = 42
e = d * 2
f = 999
print(c)"""
print("Before:"); print(code); print("\nAfter DCE:")
print(eliminate_dead_code(code))
