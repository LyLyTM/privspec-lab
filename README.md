# privspec-lab

Kiểm chứng định lượng headline của paper *PrivSpec: Interpretable
Privacy Auditing of Text Obfuscation via Sparse Autoencoders*
(Zixuan Zhang, Jinxin Zuo, Jinxiang Pang, Yueming Lu, Fenghua Li,
arXiv:2612.48374, nộp 30/12/2026), chỉ từ abstract chính thức —
không chạy hệ gốc.

Abstract: PrivSpec dùng sparse autoencoder đóng băng, đối chứng
counterfactual căn định dạng + trọng số đặc thù riêng tư, một lượt
forward cho cả điểm rủi ro lẫn attribution mức token. Trên hai
backbone kiểm toán độc lập và các benchmark đa ngôn ngữ: xếp hạng
rủi ro open-vocabulary tốt hơn dense linear probe có điều chuẩn
**tối đa +6,5 điểm % ROC-AUC**, đạt **tối đa 0,947 ROC-AUC** khi
transfer không huấn luyện lại sang obfuscator chưa thấy; attribution
cải thiện định vị quasi-identifier ngầm **+12,8 điểm %** so với dense
projection; redaction lặp theo attribution giảm tỉ lệ tấn công thành
công trên văn bản đã bị xâm phạm từ **100% xuống 35–55%**; precision
triage rủi ro cao **80–90%** ở ngân sách rà soát **10%**. Abstract
không in n văn bản/bí mật, tên hai backbone, tên benchmark/số ngôn
ngữ, AUC tuyệt đối của baseline, mẫu số của 100%, số vòng redaction,
chi phí chất lượng văn bản sau redaction, hay CI.

## Phát hiện chính

- **Hai "up to" chưa chắc cùng một ô**: nếu +6,5 điểm và 0,947 cùng
  ô lưới, baseline suy ra là 0,882 và mức tăng đóng 55,1% khoảng
  cách tới AUC 1,0. Nếu baseline thật ở ô +6,5 điểm là 0,70 thì
  chỉ đóng 21,7% khoảng cách; ở 0,60 là 16,2%. Abstract không gán
  hai cực trị cho cùng backbone/benchmark.
- **"Up to" là max trên lưới chưa rõ kích thước**: hai backbone ×
  benchmark đa ngôn ngữ (số benchmark/ngôn ngữ không in). Max 6,5
  điểm tương thích mean chỉ 3,25 điểm nếu lưới 2 ô (một ô 6,5, một
  ô 0), 1,62 điểm ở 4 ô, 0,65 điểm ở 10 ô. Gain trung bình trống.
- **+12,8 điểm định vị thiếu baseline**: baseline 50% → 62,8% (cắt
  25,6% lỗi còn lại); 80% → 92,8% (cắt 64,0%); baseline tối đa khả
  thi 87,2%. Cùng headline, chất lượng tuyệt đối chênh nhau 30 điểm.
- **100% → 35–55% vừa mạnh vừa chưa đủ**: giảm 45–65 điểm, nhưng
  sau redaction lặp vẫn 35–55% văn bản đã bị xâm phạm bị tấn công
  thành công — hơn một phần ba. Mẫu số của 100% trống: 20/20 cho
  phép tỉ lệ thất bại thật tới ~15% (rule of three), 1.000/1.000
  chỉ ~0,3%. "Compromised texts" cũng là tập đã chọn vì tấn công
  được, nên 100% một phần là hệ quả cách chọn mẫu; số vòng
  redaction và mức hỏng chất lượng văn bản không in.
- **Precision triage khóa prevalence tối thiểu**: precision 80–90%
  ở ngân sách rà soát 10% chỉ khả thi khi tỉ lệ văn bản rủi ro cao
  ≥ 8–9% (precision tối đa = prevalence/budget). Recall suy ra phụ
  thuộc prevalence chưa in: prevalence 10% → recall 80–90%;
  20% → 40–45%; 50% → chỉ 16–18% văn bản rủi ro cao được rà soát.
- **Độ chắc thống kê trống theo n**: SE minh họa Hanley–McNeil của
  AUC 0,947 là 0,0234 ở n=50/lớp (+6,5 điểm ≈ 2,8 SE không ghép
  cặp) và 0,0052 ở n=1.000/lớp (≈12,5 SE). n thật, ghép cặp và CI
  không in nên không phân biệt được hai chế độ này.
- **"Score collapse" của supervised probe không có số**: vế so sánh
  transfer chỉ định tính, nên biên thắng so với probe giám sát
  trống; chi phí một lượt forward (kích thước SAE, số feature)
  cũng không in để so với dense probe.

## Chạy

```bash
python3 -m unittest -v   # 12 test
python3 benchmark.py     # 8 bảng census
```

Thư viện chuẩn thuần, số học `Fraction` chính xác ở chỗ được.

## English summary

Quantitative census of the PrivSpec abstract (arXiv:2612.48374):
the two "up to" figures (+6.5 pp ROC-AUC, 0.947 transfer AUC) need
not share a grid cell — if they do, the implied baseline is 0.882
and the gain closes 55.1% of the gap to 1.0, vs 21.7% at a 0.70
baseline; a max over an undisclosed grid is compatible with a mean
gain as low as 0.65 pp over 10 cells. The +12.8 pp localization
gain lacks its baseline (50%→62.8% cuts 25.6% of remaining error,
80%→92.8% cuts 64%). Attack success 100%→35–55% still leaves over
a third of compromised texts leaking, with the 100% denominator
undisclosed. Triage precision 80–90% at a 10% review budget forces
high-risk prevalence ≥8–9% and recall between 16% and 90%
depending on that undisclosed prevalence. 12 tests, 8 census
tables, standard library only.
