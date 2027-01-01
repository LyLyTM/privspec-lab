"""Census dinh luong headline PrivSpec (arXiv:2612.48374) tu abstract.

Chi dung thu vien chuan, so hoc Fraction chinh xac o cho duoc.
Khong chay he goc; moi con so minh hoa ghi ro gia dinh.
"""
from fractions import Fraction
import math

# So lieu nguyen van abstract (nop 30/12/2026):
AUC_GAIN_PP = Fraction(65, 10)        # up to +6.5 diem % ROC-AUC vs dense probe
TRANSFER_AUC = Fraction(947, 1000)    # up to 0.947 ROC-AUC transfer
LOC_GAIN_PP = Fraction(128, 10)       # +12.8 diem % localization vs dense projection
ATTACK_BEFORE = Fraction(100)         # 100% tren compromised texts
ATTACK_AFTER = (Fraction(35), Fraction(55))  # 35%-55%
TRIAGE_PRECISION = (Fraction(80), Fraction(90))  # 80%-90%
REVIEW_BUDGET = Fraction(10, 100)     # 10% review budget
BACKBONES = 2                          # two independent auditing backbones


def implied_baseline_if_same_cell():
    """Neu +6.5 diem va 0.947 cung mot o luoi: baseline = 0.882.
    Abstract khong noi hai 'up to' co cung o hay khong."""
    return TRANSFER_AUC - AUC_GAIN_PP / 100


def gap_closed(baseline):
    """Ti le khoang cach baseline->1.0 ma +6.5 diem dong duoc."""
    return (AUC_GAIN_PP / 100) / (1 - baseline)


def up_to_mean_bound(k_cells, max_gain=AUC_GAIN_PP):
    """'Up to' la max tren luoi k o: mean co the thap toi max/k
    (mot o dat max, cac o con lai 0) ma van khop headline."""
    return max_gain / k_cells


def localization_error_cut(baseline_pct):
    """+12.8 diem: ti le loi con lai bi cat theo baseline (%)."""
    after = baseline_pct + LOC_GAIN_PP
    return (after - baseline_pct) / (100 - baseline_pct)


def max_localization_baseline():
    return 100 - LOC_GAIN_PP


def attack_reduction():
    lo, hi = ATTACK_AFTER
    return (ATTACK_BEFORE - hi, ATTACK_BEFORE - lo)  # 45..65 diem


def rule_of_three_upper_zero_failures(n):
    """100% thanh cong tren n mau: chan tren 95% ti le that bai ~3/n.
    Mau so cua 100% khong in trong abstract."""
    return Fraction(3, n)


def triage_recall(precision_pct, prevalence):
    """Recall = precision * review_budget / prevalence.
    Precision 80-90% o budget 10% keo theo prevalence >= 8-9%,
    vi precision toi da = prevalence / budget."""
    return (precision_pct / 100) * REVIEW_BUDGET / prevalence


def min_prevalence_for_precision(precision_pct):
    return (precision_pct / 100) * REVIEW_BUDGET


def auc_se_hanley_mcneil(auc, n_pos, n_neg):
    """SE minh hoa Hanley-McNeil cho mot AUC (khong phai SE cua
    chenh lech ghep cap; abstract khong in n nen chi minh hoa)."""
    q1 = auc / (2 - auc)
    q2 = 2 * auc * auc / (1 + auc)
    var = (auc * (1 - auc)
           + (n_pos - 1) * (q1 - auc * auc)
           + (n_neg - 1) * (q2 - auc * auc)) / (n_pos * n_neg)
    return math.sqrt(var)


def auc_granularity(n_pos, n_neg):
    """Buoc nhay nho nhat cua AUC thuc nghiem: 1/(n_pos*n_neg).
    0.947 ba chu so thap phan khong khoa duoc n."""
    return Fraction(1, n_pos * n_neg)
