"""Render Tami's chosen seven from a pasted 'RAINBOW7 1=#.. 2=#.. ...' line. Reuses rainbow7.py's layout."""
import re, sys, importlib.util, os
txt = sys.argv[1]; out = sys.argv[2]
pairs = dict((int(n), h.upper()) for n, h in re.findall(r'([1-7])\s*=\s*(#[0-9A-Fa-f]{6})', txt))
if sorted(pairs) != list(range(1, 8)): sys.exit("need all 7: got %s" % sorted(pairs))
src = open(os.path.join(os.path.dirname(__file__), 'rainbow7.py')).read()
src = src.replace('img.save(sys.argv[1])', 'img.save(OUT)')
import builtins
g = {'__name__': 'r7', 'OUT': out}
# swap the hex column of C before drawing
src = src.replace('W,H,TOP =', 'C=[(n,PAIRS[n],nm,ch,sk,loc) for (n,hx,nm,ch,sk,loc) in C]\nW,H,TOP =', 1)
g['PAIRS'] = pairs
exec(compile(src, 'rainbow7.py', 'exec'), g)
