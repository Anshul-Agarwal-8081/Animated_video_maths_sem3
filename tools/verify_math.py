"""Independent verification of every mathematical claim made in the video.
Run:  python tools/verify_math.py   (prints a report; exits non-zero on any failure)"""
import itertools, sympy as sp, numpy as np
x, y = sp.symbols("x y", real=True)
fails = []
def check(name, cond):
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond: fails.append(name)

def classify(f, pts):
    fx, fy = sp.diff(f, x), sp.diff(f, y)
    fxx, fyy, fxy = sp.diff(f, x, 2), sp.diff(f, y, 2), sp.diff(f, x, y)
    out = {}
    for p in pts:
        s = {x: p[0], y: p[1]}
        D = (fxx*fyy - fxy**2).subs(s); a = fxx.subs(s)
        kind = ("local min" if a > 0 else "local max") if D > 0 else "saddle" if D < 0 else "inconclusive"
        out[p] = (kind, D, a, f.subs(s))
    return out

print("== Scene 3 examples ==")
for name, f, kind in [("x^2+y^2", x**2+y**2, "local min"), ("-x^2-y^2", -x**2-y**2, "local max"), ("x^2-y^2", x**2-y**2, "saddle")]:
    crit = sp.solve([sp.diff(f, x), sp.diff(f, y)], [x, y], dict=True)
    check(f"{name}: only critical point is origin", crit == [{x: 0, y: 0}])
    k, D, a, v = classify(f, [(0, 0)])[(0, 0)]
    check(f"{name}: origin is {kind} (D={D}, fxx={a}, f(0,0)={v})", k == kind and v == 0)

print("== Scene 5 polynomial ==")
f = x**4 - 2*x**2 + y**4 - 2*y**2
sol = sp.solve([sp.diff(f, x), sp.diff(f, y)], [x, y], dict=True)
pts = sorted((s[x], s[y]) for s in sol)
check("nine critical points {0,+-1}^2", len(pts) == 9 and set(pts) == set(itertools.product([-1, 0, 1], repeat=2)))
res = classify(f, pts)
for p in pts: print("   ", p, res[p])
check("(0,0) local max, f=0, D=16, fxx=-4", res[(0, 0)] == ("local max", 16, -4, 0))
for p in [(1,1),(1,-1),(-1,1),(-1,-1)]:
    check(f"{p} local min f=-2 D=64 fxx=8", res[p] == ("local min", 64, 8, -2))
for p in [(0,1),(0,-1),(1,0),(-1,0)]:
    check(f"{p} saddle f=-1 D=-32", res[p][0] == "saddle" and res[p][1] == -32 and res[p][3] == -1)

print("== Boundary analysis (edge x=2, others symmetric) ==")
t = sp.symbols("t", real=True)
g = sp.simplify(f.subs(x, 2).subs(y, t)); print("    f(2,t) =", sp.expand(g))
edge_crit = sp.solve(sp.diff(g, t), t)
vals = {c: g.subs(t, c) for c in edge_crit + [-2, 2]}
print("    edge candidates:", vals)
check("edge max is 16 at the corners t=+-2", max(vals.values()) == 16 and vals[2] == 16 and vals[-2] == 16)
check("edge min is 7", min(vals.values()) == 7)
corners = {(a, b): f.subs({x: a, y: b}) for a in (-2, 2) for b in (-2, 2)}
check("all four corners give 16", set(corners.values()) == {16})
grad_corner = [sp.diff(f, v).subs({x: 2, y: 2}) for v in (x, y)]
check(f"gradient at corner (2,2) is nonzero {grad_corner} (max is NOT a critical point)", grad_corner == [24, 24])

print("== Brute-force grid cross-check ==")
F = sp.lambdify((x, y), f, "numpy")
g1 = np.linspace(-2, 2, 4001); X, Y = np.meshgrid(g1, g1); Z = F(X, Y)
check(f"grid max = {Z.max():.6f} == 16", abs(Z.max() - 16) < 1e-9)
check(f"grid min = {Z.min():.6f} == -2", abs(Z.min() + 2) < 1e-9)
imax = np.argwhere(np.isclose(Z, 16)); imin = np.argwhere(np.isclose(Z, -2, atol=1e-9))
check("max attained only at the 4 corners", {(round(X[i, j]), round(Y[i, j])) for i, j in imax} == {(-2,-2),(-2,2),(2,-2),(2,2)})
check("min attained only at (+-1,+-1)", {(round(X[i, j]), round(Y[i, j])) for i, j in imin} == {(-1,-1),(-1,1),(1,-1),(1,1)})

print("== Scene 2: cone, derivative does not exist at tip ==")
h = sp.sqrt(x**2 + y**2)
check("cone f_x along x-axis from the right is +1 and from the left is -1 (no tangent plane at tip)",
      sp.limit(sp.Abs(x)/x, x, 0, "+") == 1 and sp.limit(sp.Abs(x)/x, x, 0, "-") == -1)

print("== Scene 6 recap example h = x^3+y^3-3xy (optional check) ==")
hh = x**3 + y**3 - 3*x*y
s2 = sp.solve([sp.diff(hh, x), sp.diff(hh, y)], [x, y], dict=True)
r = {(sp.re(s[x]), sp.re(s[y])): None for s in s2 if s[x].is_real and s[y].is_real}
print("    real critical points:", sorted(r))
c = classify(hh, sorted(r)); print("   ", c)

print("\nALL CHECKS PASSED" if not fails else f"\n{len(fails)} CHECK(S) FAILED: {fails}")
raise SystemExit(1 if fails else 0)
