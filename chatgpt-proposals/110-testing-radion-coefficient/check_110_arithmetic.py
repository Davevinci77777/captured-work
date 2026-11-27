# Recompute capture 110 Ex.5 invariants and test whether parameter-free combos of {3,6,9} yield 1/12.
vals = (3, 6, 9)
print("sum      =", sum(vals), " (capture: 18)")
print("sum sq   =", sum(v*v for v in vals), " (capture: 126)")
print("sum cube =", sum(v**3 for v in vals), " (capture: 972)")
print("1/12 =", 1/12)
# normalized ratios among the invariants:
inv = [18, 126, 972]
for a in inv:
    for b in inv:
        if a != b:
            print(f"  {a}/{b} = {a/b:.6f}")
print("None equals 1/12 = 0.083333; 1/(3*4) requires an imported 4 — capture's FIRST TEST FAIL stands.")
