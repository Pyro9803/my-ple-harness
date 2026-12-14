# Experiments

One row per task per dev round (`scripts/dev3.sh "<label>"`). Cost is estimated from token counts.

| Version | Task | Score | Cost | Time | Status |
|---|---|---|---|---|---|
| baseline plan-verify | wind-diaphragm-shear | 0.133 | $3.16 | 52 min | ok |
| v1 phased (stopped at ~90 min) | wind-diaphragm-shear | - | ~$3.7 | 91 min | evaluator: CancelledError |
| v1 phased (stopped at ~90 min) | lv-cable-sizing | - | ~$4.8 | 90 min | evaluator: CancelledError |
| v1 phased (stopped at ~90 min) | fire-solve-convergence | - | $0.00 | 0 min | not run |
| v1 phased (stopped at ~90 min) | **mean** | - | $8.54 | | pleh-20261205-193350 |
| v2 handover-fix | wind-diaphragm-shear | 0.154 | $13.29 | 309 min | ok (infeasible: max drift 0.594 in > 0.55; verifier passed it) |
| v2 handover-fix | lv-cable-sizing | - | $11.16 | 251 min | judge 429 quota; without judge all engineering families pass, register recall 0.63 |
| v2 handover-fix | fire-solve-convergence | - | $5.96 | 107 min | judge 429 quota (auto-retried attempt2 after its first trial was killed) |
| v2 handover-fix | **total** | - | $30.41 | | pleh-20261205-215958; costs at real Vertex prices (rows above corrected too) |
| local qwen3:4b plumbing | seismic-diaphragm-shear | 0.000 | $0.00 | 90 min | ok |
| local qwen3:4b plumbing | **mean** | **0.000** | $0.00 | | pleh-20261206-093513 |
| local granite4:micro x2 plumbing | seismic-diaphragm-shear | 0.000 | $0.00 | 48 min | ok |
| local granite4:micro x2 plumbing | data-hall-device-takeoff | 0.000 | $0.00 | 61 min | ok |
| local granite4:micro x2 plumbing | **mean** | **0.000** | $0.00 | | pleh-20261206-111707 |
| local qwen3:4b-instruct-np, HARD checks + bounded build | seismic-diaphragm-shear | 0.000 | $0.00 | 89 min | ok |
| local qwen3:4b-instruct-np, HARD checks + bounded build | **mean** | **0.000** | $0.00 | | pleh-20261206-145322 |
| local qwen3.5:4b-np thinking, doc extraction + symptoms | seismic-diaphragm-shear | 0.000 | $0.00 | 30 min | ok; bad_deliverables_list, no_notes, nothing_built, reply_cut |
| local qwen3.5:4b-np thinking, doc extraction + symptoms | **mean** | **0.000** | $0.00 | | pleh-20261206-165124 |
| local qwen3.5:4b-np thinking 48k, context-full fix | seismic-diaphragm-shear | 0.000 | $0.00 | 31 min | ok; bad_deliverables_list, context_full, no_notes, nothing_built, reply_cut |
| local qwen3.5:4b-np thinking 48k, context-full fix | **mean** | **0.000** | $0.00 | | pleh-20261206-172656 |
| deepseek-v4.1-flash baseline | seismic-diaphragm-shear | 0.000 | $0.00 | 0 min | evaluator: RuntimeError |
| deepseek-v4.1-flash baseline | data-hall-device-takeoff | 0.000 | $0.00 | 0 min | evaluator: RuntimeError |
| deepseek-v4.1-flash baseline | heat-rejection-life-cycle-cost | 0.000 | $0.00 | 0 min | evaluator: RuntimeError |
| deepseek-v4.1-flash baseline | **mean** | **0.000** | $0.00 | | pleh-20261212-011625 |

## deepseek-v4.1-flash baseline (pleh-20261212-011948) — chấm tay sau khi run bị ngắt ở ~4h55/6h
Run bị SIGINT (session teardown) lúc 06:21; trial CANCELLED nhưng cả 3 submission.zip còn trên đĩa; chấm bằng verifier image của từng task (script: /tmp/manual_grade.sh, log: /tmp/manual_grade.log).
| task | final score (0.4p+0.6[h=1]O') | grader combined | ghi chú |
|---|---|---|---|
| heat-rejection-life-cycle-cost | 0.364 | 0.250 | 2 plants: p 0.964/0.857, h 0.933/0.8 → HARD chưa đủ, mất trọn 0.6·O'; package_ok=False |
| seismic-diaphragm-shear | 0.294 | 0.216 | mean_p 0.735, h-rate 0.81, hard_feasible_all=False → O' bị khóa |
| data-hall-device-takeoff | 0.191 | 0.091 | p=11/23, h=5/14, O'=1 nhưng bị khóa vì h<1 |
Trung bình final ≈ 0.283. Chi phí ~$5.0 (cap $2/task KHÔNG hoạt động vòng này: Budget trong container chạy code trước bản vá has_listed_price). Log container (SYMPTOM/hard checks) mất theo container khi Harbor hủy; quan sát live: reply_cut 16k ≥1 lần (orient, heat-rejection), 1 handover (heat-rejection ~4h10). Khớp interrogate: cả 3 task đều rớt vì HARD không đạt đủ mà verifier trong run vẫn cho qua (F3/F5 — PASS giả) và sót requirement (data-hall p=11/23, D3).
| fixes-F1-F6 | heat-rejection-life-cycle-cost | 0.300 | $0.66 | 117 min | ok |
| fixes-F1-F6 | data-hall-device-takeoff | 0.191 | $0.67 | 111 min | ok |
| fixes-F1-F6 | **mean** | **0.246** | $1.34 | | pleh-20261212-074207 |

### Phân tích fixes-F1-F6 (pleh-20261212-074207, 2 task / $2 / 2h)
- Các fix chạy đúng ý: verifier trong run KHÔNG còn PASS giả — cả 4 lượt audit heat-rejection đều FAIL trung thực (13→9→7 broken, final 10), restore-best lấy đúng bản ít lỗi nhất (round 3); không crash, không mất snapshot; cap $2 hoạt động ($0.66+$0.67).
- Điểm chưa tăng vì nút thắt giờ là GIẢI cho hết HARD trong ngân sách: hard_pass_rate vẫn 0 ở cả 2 task. heat-rejection 0.300 < baseline 0.364 chủ yếu do 2h thay vì ~5h (phase shares co theo tổng thời gian).
- Bằng chứng chính (verifier cuối, heat-rejection): nhiều HARD chạy sát trần 0.95–0.99 utilization (R22 0.993, R23 0.979, R26 0.986, R27 0.998, R45 0.984) — re-analysis của grader lật được; register thiếu nửa sau của 2 requirement 2-tài-liệu (R26/R36) + id R22b trùng.
- data-hall: census thiết bị không xong trong 2h (round 1 chỉ 5/14 type mark; đến round 3 mới có census v2 bằng template-match); thiếu keyed-note devices và F5. p = 0.191 giữ nguyên baseline.
- Cả 2 task đều mất nguyên lượt fix vì gộp nhiều sửa rồi hết step budget giữa chừng, để lại build aborted ("candidate screening returned zero feasible designs", "ran out of step budget mid-fix") → đổi fix.md sang sửa-từng-issue-rồi-rebuild.
| fix-one-at-a-time | heat-rejection-life-cycle-cost | 0.000 | $0.65 | 132 min | evaluator: CancelledError |
| fix-one-at-a-time | data-hall-device-takeoff | 0.000 | $0.93 | 132 min | evaluator: CancelledError |
| fix-one-at-a-time | **mean** | **0.000** | $1.58 | | pleh-20261212-094719 |

### Đính chính + chấm tay fix-one-at-a-time (2026-12-14)
- Chấm tay 2 submission.zip cứu từ pleh-20261212-094719 (bị dừng ở ~2h15; chạy theo lịch 6h vì cap 2h không vào container, nên KHÔNG so sánh ngang với vòng 2h): heat-rejection **0.357**, data-hall **0.278** (p=16/23, 14/15 type mark đúng).
- SAI ở phân tích fixes-F1-F6: "HARD sát trần 0.95–0.99 bị grader lật". Chấm lại cho thấy grader cho qua mọi mục sát trần (0.962–1.00); cái rớt là lỗi cách tính (nước vượt 11%) và H14 (net savings phải ≥ 0.99 mức tốt nhất đã biết), tức là thiếu tối ưu.
- Luật "utilization > 0.95 = broken" tạo 16/16 lỗi giả ở audit 2 của heat-rejection (verifier nói PASS), nên vòng chạy chưa từng tới bước optimize. Đã đổi: ≤ 1 là đạt; > 0.95 thì verifier phải tính lại bằng đường thứ hai. Phát lại 10 audit cũ: lỗi thật vẫn bị bắt.
- Cap $2 / 2h giờ do dev3.sh ghi vào bản staged của submission.yaml (đã thấy trong env container của pleh-20261214-023434).
- pleh-20261214-023434 chạy heat-rejection + seismic: seismic là task sinh ra luật 0.95, nên là phép thử phản bác cho thay đổi này.

