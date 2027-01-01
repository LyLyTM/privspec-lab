"""In 8 bang census cho privspec-lab."""
from fractions import Fraction
import privspec_lab as p


def pct(fr, digits=2):
    return f"{float(fr) * 100:.{digits}f}%"


print("Bang 1: baseline suy ra neu hai 'up to' cung o")
print(f"  0.947 - 0.065 = {float(p.implied_baseline_if_same_cell()):.3f}"
      " (abstract khong xac nhan cung o)")

print("Bang 2: +6.5 diem dong bao nhieu khoang cach toi AUC 1.0")
for base in ["0.60", "0.70", "0.80", "0.882", "0.90"]:
    b = Fraction(base)
    print(f"  baseline {base} -> {float(b) + 0.065:.3f},"
          f" dong {pct(p.gap_closed(b), 1)} khoang cach")

print("Bang 3: 'up to' la max tren luoi k o -> mean co the thap toi")
for k in [2, 4, 6, 10, 20]:
    print(f"  k={k:2d} o: mean toi thieu khop headline"
          f" {float(p.up_to_mean_bound(k)):.2f} diem")

print("Bang 4: +12.8 diem localization theo baseline (trong)")
for base in [30, 50, 70, 80, 87]:
    print(f"  baseline {base}% -> {base + 12.8:.1f}%,"
          f" cat {pct(p.localization_error_cut(Fraction(base)), 1)} loi con lai")
print(f"  baseline toi da kha thi: {float(p.max_localization_baseline()):.1f}%")

print("Bang 5: tan cong 100% -> 35-55% tren compromised texts")
lo, hi = p.attack_reduction()
print(f"  giam {float(lo):.0f}-{float(hi):.0f} diem; con lai 35-55%"
      " van ro ri sau redaction lap")

print("Bang 6: mau so trong cua 100% (rule of three, chan tren 95% that bai)")
for n in [20, 50, 100, 500, 1000]:
    print(f"  n={n:5d}: ti le that bai that co the toi"
          f" {pct(p.rule_of_three_upper_zero_failures(n), 2)}")

print("Bang 7: triage precision 80-90% @ budget 10% -> recall theo prevalence")
for prev in ["0.05", "0.10", "0.20", "0.50"]:
    pr = Fraction(prev)
    r80 = p.triage_recall(Fraction(80), pr)
    r90 = p.triage_recall(Fraction(90), pr)
    note = "  <- bat kha thi (>100%)" if r80 > 1 else ""
    print(f"  prevalence {prev}: recall {pct(r80, 1)}-{pct(r90, 1)}{note}")
print(f"  prevalence toi thieu cho precision 80/90%:"
      f" {pct(p.min_prevalence_for_precision(Fraction(80)), 0)}/"
      f"{pct(p.min_prevalence_for_precision(Fraction(90)), 0)}")

print("Bang 8: SE minh hoa AUC 0.947 (Hanley-McNeil) theo n moi lop")
for n in [50, 100, 250, 1000]:
    se = p.auc_se_hanley_mcneil(0.947, n, n)
    print(f"  n_pos=n_neg={n:5d}: SE={se:.4f},"
          f" +6.5 diem = {0.065 / se:.1f} SE (khong ghep cap)")
