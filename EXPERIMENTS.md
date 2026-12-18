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

| near-limit-is-met | heat-rejection-life-cycle-cost | 0.293 | $0.63 | 114 min | ok; verifier_edited |
| near-limit-is-met | seismic-diaphragm-shear | 0.259 | $0.62 | 114 min | ok |
| near-limit-is-met | **mean** | **0.276** | $1.25 | | pleh-20261214-023434 |

Chấm lại từng bản lưu của pleh-20261214-023434 (`live/<task>/*.tar.gz`, cùng trình chấm, cùng file cho cùng điểm):

| bản | heat-rejection | seismic |
|---|---|---|
| đang sửa lần 1 (phút 38) | 0.264 | 0.224 |
| sau sửa 1 | 0.307 | 0.259 |
| sau sửa 2 | 0.314 | 0.259 |
| đang sửa 3 (heat) / sau kiểm tra 3 (seismic) | 0.321 | 0.259 |
| sau sửa 3 | 0.293 | 0.259 |
| harness khôi phục | 0.307 | 0.224 |
| **nộp thật** | **0.293** | **0.259** |

- Reporter ghi đè file nộp ở cả hai task bằng bản khác nó tìm thấy trong thư mục nháp, dù prompt cấm.
- 4/8 lần audit bị cắt giờ nên không có hạng; seismic chỉ còn audit đầu (62) để chọn và lấy lại bản tệ nhất. Tính hạng lại từ báo cáo bị cắt: heat lần 3 = 6, seismic lần 3 = 24, lần 4 = 33.
- Cả hai task vẫn rớt HARD nên phần 0.6 điểm bằng 0; điểm hiện chỉ là 0.4·p.

## Vòng tiếp: chosen-version-kept (heat-rejection + seismic)

Thay đổi: (1) khoá file nộp trong bước report, đổi thì trả lại; (2) audit bị cắt giờ nhưng có báo cáo đủ phần vẫn được xếp hạng; (3) builder được báo danh sách code orient đã viết.
Dự đoán ghi trước khi chạy: file nộp trùng mã băm với bản được chọn ở cả hai task; seismic không quay về bản audit đầu nếu có audit sau tốt hơn; builder đọc file trong build/ trước khi viết. Điểm: chỉ chờ tăng nhẹ (khoảng 0.01-0.03), nằm trong nhiễu, nên không dùng điểm một vòng này để kết luận.

### Friday kiểm tra độc lập near-limit-is-met (2026-12-14)

- Điểm 0.293 / 0.259 và 14 bản chụp giữa chừng: Friday chấm lại, khớp hết.
- Luật "≤ 1 là đạt": chỉ chứng minh được là hết báo động giả (77 dòng 0.95-1, 0 dòng bị đánh hỏng). CHƯA chứng minh tăng điểm: heat cùng ngân sách 0.300 → 0.293, mỗi bên 1 lần; vòng đó cũng gộp nhiều thay đổi và không có ngưỡng ghi trước.
- Đính chính: reporter ghi đè không phải lý do điểm thấp. Giữ đúng bản harness chọn thì trung bình 0.266, thấp hơn bản đã nộp 0.276. Khoá file nộp chỉ có ích khi khâu chọn bản cũng đúng.
- Ở heat reporter còn sửa một dòng trong `design_basis.md`, nên bản nộp chưa qua audit nào.
- `git_sha` trong run_meta.json của vòng đó đọc lúc kết thúc, không phải lúc chạy. Từ vòng sau dev3.sh ghi lúc bắt đầu và giữ `code-as-run.tar.gz` trong thư mục vòng (pleh-20261214-051337 đã được chép tay).

Vòng chosen-version-kept (pleh-20261214-043405) bị huỷ theo yêu cầu sau ~15 phút, không có điểm.

## Đầu dò (2026-12-14): nhiều người làm song song, không nhìn nhau

Một vai chạy riêng trong container của task (`scripts/probe.py`), chấm bằng trình chấm thật. Cỡ mẫu 1 mỗi dòng.

| đầu dò | kết quả | chi phí, phút |
|---|---|---|
| seismic, đội 1 làm độc lập | 0.224; đủ 21/21 nhóm HARD về kỹ thuật, register chỉ 45% | $0.106, 12 |
| seismic, đội 2 | hết giờ, không có file nào để chấm | $0.157, 20 |
| seismic, đội 3 | 0.239; sai 2 nhóm HARD (đếm cột tường, neo chân) | $0.131, 18 |
| thiết kế đội 1 + register vòng 3 | 0.271 | |
| thiết kế đội 1 + chỉ register của thư ký 1 / 2 | 0.282 / 0.306 | $0.067 / $0.071, 13 |
| thiết kế đội 1 + register đội 1 + cả hai thư ký | 0.318; 90% yêu cầu HARD có trong register | |
| heat, soát công thức 1 và 3 | cả hai bắt được công suất chiller nhân PLR hai lần; cả hai bỏ sót nước vào/ra | $0.073 / $0.092, 12 |
| heat, soát công thức 2 | lạc sang thiết kế lại, không có báo cáo | $0.122, 20 |
| heat, soát cả biểu thức lẫn đối số, 2 lần | 1 trong 2 bắt được PLR; chưa thấy lần nào nói rõ nước vào/ra | $0.135 / $0.089, 13 |

- Các đội sai ở chỗ khác nhau, nên chỗ lệch chỉ ra lỗi. Bản vòng 3 sai cả ba giá trị mà đội 1 đúng.
- Với seismic, phần 0.6 vẫn khoá kể cả khi gộp hết: còn thiếu R15 (chiều cao tường quy đổi) và R29. R29 đòi ô giá trị chứa chữ "table", một nét riêng của trình chấm; không đưa vào prompt vì đó là học từ đáp án.

## Vòng tiếp: second-teams (heat-rejection + seismic)

Thay đổi: (1) 2 đội thứ hai làm trọn bài song song với orient và build; (2) 2 thư ký register; (3) bước reconcile sau bản dựng đầu: so từng giá trị, chỗ lệch thì quyết theo nguyên văn tài liệu; (4) hai người soát công thức (một soát biểu thức, một soát đối số) song song với audit đầu, có DIFFERS thì sửa chứ không tối ưu.
Dự đoán ghi trước khi chạy: seismic có `wall_trib_height_ft` ≈ 17.16, neo tường ≈ 755 plf, trụ N 6 / E 5; register đủ ≥ 80% yêu cầu HARD; điểm 0.28-0.32 (mốc 0.259). Heat: công suất chiller không còn nhân PLR hai lần; điểm trên 0.293 nhưng không đoán số. Sai nếu seismic ≤ 0.26 hoặc lỗi PLR vẫn còn trong bản nộp.

### second-teams giữa vòng (phút 50, chấm từ bản lưu, chưa phải điểm cuối)

| bản | heat | seismic |
|---|---|---|
| trước reconcile (phút 25) | 0.264 | 0.235 |
| bắt đầu / giữa reconcile (phút 40) | 0.279 | 0.259 |
| sau reconcile (phút 50) | 0.271 | 0.259 |

- Heat: bản của đội chính đã ĐÚNG (công suất × EIR × EIRFPLR). Hai đội phụ cùng nhân PLR hai lần, reconcile theo số đông và đổi đúng thành sai. Lỗi này trong vòng là do cơ chế mới đưa vào.
- Seismic: w_px của hai đội phụ gần giá trị chấm hơn, reconcile giữ bản sai; chiều cao tường quy đổi thì cả ba đội cùng sai (31 ft).
- Tiền đề "chỗ lệch chỉ ra lỗi, cùng model sẽ phân xử đúng" hỏng ở cả hai task: các đội là một model nên sai giống nhau. Đã bỏ câu "hai đội cùng ngược ý là dấu hiệu mạnh" khỏi reconcile.md (chưa chạy thử).

## neon-solo: Gemini 4 Neon một mình qua Antigravity CLI (viết trước khi chạy, 2026-12-14)
- Câu hỏi: điểm thấp do DeepSeek Flash hay do harness? `scripts/agy_solo.py`, gemini-4-neon-high, không pleh, 120 phút, heat + seismic, cùng đề bài và cùng máy làm việc không mạng.
- Mốc so sánh (DeepSeek): seismic một mình 0.224 / 0.239; harness vòng 3 heat 0.293, seismic 0.259.
- Đọc kết quả: Neon một mình cao hơn harness + DeepSeek từ 0.05 trở lên ở cả hai bài thì model là nút thắt. Chênh dưới 0.05 thì cách làm (đề cương, kiểm tra HARD) mới là nút thắt. Mỗi bài chỉ một lần chạy, nên chỉ chênh lớn mới đáng tin.
- Web search của agy không bị luật quyền chặn; đã chặn bằng hook và thử lại thấy bị từ chối. `result.json` ghi `foreign_tools` nếu có lọt.
- **Đã huỷ** theo yêu cầu người dùng lúc 06:31 UTC, sau khoảng 9,5 trên 120 phút, vì tốn quota. Chưa có file nào trong thư mục bài nộp, không chấm. Không kết luận được gì về model hay harness.

## hydrogen-solo: Gemini 4 Hydrogen (medium) một mình qua Antigravity CLI (viết trước khi chạy, 2026-12-14)
- Chỉ bài heat, một lần, không pleh, tối đa 120 phút, `agy_solo.py --model gemini-4-hydrogen-medium`. Mốc: harness vòng 3 + DeepSeek 0.293.
- Đọc kết quả: từ 0.343 trở lên thì có dấu hiệu model là nút thắt. Thấp hơn thì không kết luận được, vì có thể do model nhỏ hoặc do cách làm.
- Canh quota 5 giờ của Gemini: tự dừng nếu tụt quá 6 điểm trong 10 phút đầu, hoặc còn dưới 20% ở bất kỳ lúc nào. Bị dừng thì ghi là chạy dở.
- **Kết quả: 0.386** (thang paper_score, cùng thang với 0.293). Tự xong sau 16,6 phút, 102 lần gọi công cụ, `foreign_tools` rỗng. Quota 5 giờ 81 → 72%, tuần 91 → 87%. Quy ra giá API khoảng $1.0-2.0, tuỳ bảng giá nào đúng.
- p 0.964 ở cả ANNEX và LAB, chỉ trượt H14_net_savings (ANNEX -0.884, LAB 0.985, cần ≥ 0.99 của thiết kế tốt nhất đã biết). Harness vòng 3 trượt 7 và 8 mục. Harness + DeepSeek theo lịch 6 giờ trước đây được 0.364 / 0.357.
- Đọc theo luật: vượt 0.343, có dấu hiệu model là nút thắt ở bài heat. Mới một lần, một bài. Khác cả model lẫn cách làm, nên chưa tách được harness góp hay cản bao nhiêu.

### hydrogen-solo seismic (viết trước khi chạy, 2026-12-14)
- Cùng cấu hình, bài seismic, một lần. Mốc: harness vòng 3 + DeepSeek 0.259; DeepSeek một mình 0.224 / 0.239.
- Từ 0.309 trở lên thì kết quả heat lặp lại ở bài thứ hai. Thấp hơn thì lợi thế của Hydrogen chưa chắc có ngoài bài heat.

### neon-solo heat (viết trước khi chạy, 2026-12-14)
- Người dùng yêu cầu đúng một lần Neon, bài heat. `gemini-4-neon-medium`, cùng mức suy luận và cùng cấu hình với Hydrogen (0.386). Chạy ngay sau khi Hydrogen seismic xong, để đo quota riêng.
- Trên 0.4 tức là có khu qua hết HARD: model mạnh hơn mở được phần 0.6. Từ 0.4 trở xuống: Neon không hơn Hydrogen đáng kể ở bài này. Một lần chạy.
- Chỉ tự dừng khi quota 5 giờ dưới 20%. Không chạy lại dù kết quả thế nào.

Kết quả hydrogen-solo seismic: **0.271**, tự xong sau 8,1 phút, `foreign_tools` rỗng. Dưới ngưỡng 0.309: lợi thế ở heat KHÔNG lặp lại ở seismic.
- **Phát hiện chính (đo):** thiết kế của Hydrogen đạt HẾT mục HARD về kỹ thuật (`hard_feasible_all_scenarios` True; harness vòng 3: False). Vẫn mất phần 0.6 vì 7 mục HARD thiếu dòng yêu cầu tương ứng trong register. Trượt 11/34 mục: 8 chỉ do register thiếu, 3 sai thật (D2, D6, D7).
- Ước tính nếu register đủ cho 8 mục đó, thiết kế giữ nguyên: 0.4·31/34 + 0.6·0.821 = **0.857**. Đây là phép tính, chưa phải điểm chạy được.
- Recall register: Hydrogen 48 dòng 0.60, harness 131 dòng 0.60. Viết nhiều dòng hơn không phủ thêm yêu cầu. Hướng tiếp: kiểm tra độ phủ register, bằng cách tổng quát, không dùng danh sách của bộ chấm.

## Sửa register: ghi con số đã áp dụng (viết trước khi chạy, 2026-12-14)
- **Nguyên nhân (đo trên register seismic đã chấm):** phần lớn mục HARD bị trượt vẫn có dòng đúng tài liệu và điều khoản, nhưng ô giá trị chỉ có công thức hoặc chữ. `build.md` và `register.md` cấm ghi kết quả tự tính, trong khi đề đòi giá trị của yêu cầu đã áp dụng. Kết luận cũ "đọc sót yêu cầu" đúng một phần: có mục sót hẳn (Hydrogen: R12, R30, R32, R35).
- Recall: Hydrogen 48 dòng 0.60; register cuối của vòng second-teams (chưa xong) 494 dòng 0.85, hai người ghi register 0.72 và 0.75.
- **Sửa:** ô giá trị theo mẫu `<lời nguồn>; applied: <số và đơn vị>` ở build, register, reconcile, verify. `conform.py` báo MISMATCH cho dòng công thức thiếu số, NOTE cho dòng chỉ có chữ.
- **Dự đoán (seismic, DeepSeek):** recall HARD của register từ 0.87 lên ít nhất 0.93. Sai nếu dưới 0.90.
- Không đưa vào lời nhắc: R29 (HARD, họ F1) chỉ khớp khi ô giá trị có đúng chữ "table". Chỉ biết điều này nhờ file chấm. Vì vậy ước tính 0.857 ở trên KHÔNG đạt được chỉ bằng sửa này: cổng HARD của seismic còn phụ thuộc R29.
| second-teams | heat-rejection-life-cycle-cost | 0.279 | $1.12 | 113 min | ok |
| second-teams | seismic-diaphragm-shear | 0.259 | $1.10 | 115 min | ok |
| second-teams | **mean** | **0.269** | $2.22 | | pleh-20261214-051337 |

### second-teams: kết quả và kết luận (2026-12-14)
- 0.279 heat, 0.259 seismic, trung bình 0.269 ($2.22). Vòng trước 0.276. Không tăng; chênh 0.007 với một lần chạy mỗi bài không nói lên gì.
- Dự đoán seismic **sai** (≤ 0.26): `wall_trib_height_ft` 31.0 (cần 17.16), trụ N 7 / E 7 (bản vẽ 6 / 5), chi phí 415870 > trần 395000. Chỉ phần register đúng dự đoán: recall HARD 0.867.
- Heat: register đủ, hỏng ở thiết kế (H08, H14 cả hai khu; H06, H07 ở ANNEX; H11 ở LAB).
- Các vòng harness gần đây với DeepSeek đều quanh 0.27, trong khi Hydrogen một mình được 0.386 / 0.271. Thêm quy trình quanh DeepSeek chưa tạo ra khác biệt đo được.
- **Đã bỏ** hai đội phụ. Giữ hai người ghi register, bước nhập sổ và soát công thức. Dự đoán register ở mục trên giữ nguyên cho vòng tới.

### neon-solo heat: kết quả (2026-12-14)
- **0.983** (thang paper_score; `grader_reward` 0.727). Tự xong sau 19,5 phút, 77 lệnh, `foreign_tools` rỗng. Quota 5 giờ còn 58%, tuần còn 85%.
- Cả hai khu qua HẾT mục HARD, lần đầu tiên. Tiết kiệm 0.997 (ANNEX) và 0.993 (LAB) của thiết kế tốt nhất đã biết. Trượt duy nhất S20 (một câu trong design_basis).
- Đọc theo luật viết trước (> 0.4): model mạnh mở được phần 0.6. Mốc cùng bài: DeepSeek + harness 0.279, Hydrogen một mình 0.386. Một bài, một lần.
- Soát rò rỉ: đã đọc cả 77 lệnh; chỉ chạm thư mục đề và `/tmp` trong container, không có mạng. Không thấy file chấm hay bài cũ.
- Cách làm khác biệt: tự viết mô phỏng, quét lưới thô rồi lưới mịn toàn dải, kiểm biên, mở lại file nộp để kiểm. Tất cả trong một mạch, không chia vai.
- Biên sát giới hạn (điện 571/590 và 635/641 kW; nước 12589/12600), nên chạy lần khác có thể trượt HARD.

### second-teams: đính chính sau khi Friday kiểm tra (2026-12-14)
- Điểm khớp. Phần quy trách nhiệm ở trên SAI. Công thức chiller đúng là của đội phụ 1; bước reconcile đổi nó thành sai, lỗi còn tới bản nộp cuối (đã kiểm trong bản lưu 040, 050, 110).
- Ở cả hai bài, file nộp đầu tiên do đội phụ 1 ghi; đội chính hết ngân sách bước mà chưa ra bài. "Đội phụ không giúp" là chưa chứng minh được, bằng chứng nghiêng ngược lại. Câu "cả ba đội cùng sai 31 ft" cũng sai: đội phụ 2 ra số khác (vẫn sai).
- Hai người soát công thức trích đúng dòng nguồn rồi vẫn ghi SAME. Heat bỏ bản sau fix 2 (0.286) để nộp bản sau fix 1 (0.279).
- Đọc lại: một người làm trọn một mạch ra được bài, dây chuyền nhiều vai thì không. Hướng gọn một mạch hợp với bằng chứng này hơn là chỉ bỏ đội phụ. Code đội phụ còn trong code-as-run.tar.gz của vòng.
- Từ nay dự đoán viết theo loại lỗi, không viết bằng số hay mã mục của bộ chấm.

### neon-solo heat: Friday kiểm tra độc lập (2026-12-14)
- Chấm lại bản nộp thật ra 0.982682, khớp. 77 lệnh khớp ở ba bản ghi; đầu ra đầy đủ của cả 77 lệnh đã quét, không thấy file chấm, bài cũ hay dấu vết harness. Token đầu vào bước đầu 15 623 so với 15 622 ở phiên trước: không thấy dấu hiệu chèn bộ nhớ.
- Chưa chứng minh được: model có gặp bộ đề công khai lúc huấn luyện hay không; nội dung chính xác của image đã xoá; mục neon-solo heat được viết trước hay sau khi chạy (file chưa commit, không có mốc thời gian).
- n=1, vài mục HARD qua với biên rất mỏng: lần khác có thể rớt về khoảng 0.39. agy là một khung tác tử có lời nhắc riêng, nên điểm này là của model cộng khung, không phải của riêng model.
- agy lưu mọi phiên trên máy: kiểm lại việc chèn bộ nhớ ở mỗi lần chạy sau.

### neon-solo seismic + bước soát (viết trước khi chạy, bắt đầu 14:39 GMT+7, 2026-12-14)
- Người dùng cho phép đúng một lần. `gemini-4-neon-medium`, bài seismic, tối đa 120 phút, cùng cấu hình các lần solo trước. Xong bài thì gửi một lời nhắc soát chung (`CHECK` của `agy-entry/serve.py`) trong cùng cuộc trò chuyện. Chấm cả bản trước (`work_before`) và sau khi soát.
- Mốc: Hydrogen một mình 0.271; DeepSeek một mình 0.224 / 0.239; harness + DeepSeek 0.259.
- Trên 0.4: Neon mở được phần 0.6 ở bài thứ hai. Từ 0.4 trở xuống: 0.983 ở heat chưa lặp lại.
- Bước soát: sau cao hơn trước thì giữ; bằng thì chưa thấy ích; thấp hơn thì bỏ. n=1.
- Chỉ tự dừng khi quota 5 giờ dưới 20%. Không chạy lại dù kết quả thế nào.

### neon-solo seismic + bước soát: kết quả (2026-12-14, `neon-solo-20261214-073930`)
- **0.306 trước khi soát, 0.306 sau khi soát.** 19,2 phút làm bài + 1,5 phút soát, 51 lệnh, `foreign_tools` rỗng. Quota 5 giờ 58 → 47%, tuần 85 → 82%.
- Theo luật viết trước (≤ 0.4): 0.983 ở heat CHƯA lặp lại ở seismic. Cao nhất trong các lần solo của bài này, nhưng chỉ hơn harness + DeepSeek 0.05.
- Đo: thiết kế qua hết HARD về kỹ thuật (`hard_feasible_all` True). Mất phần 0.6 vì 4/21 nhóm HARD thiếu dòng yêu cầu trong register. 38 dòng, recall HARD 0.70. Ba nhóm khác sai thật (không HARD).
- Ước tính: nếu chỉ các nhóm thiếu dòng được ghi đủ, 0.4·31/34 + 0.6·0.78 ≈ 0.83.
- Đọc register: nhiều dòng gộp 2-4 tài liệu, điều khoản và giá trị. Lời nhắc soát có đòi mỗi yêu cầu một dòng nhưng Neon tự cho là đạt.
- Bước soát chỉ sửa một lỗi làm tròn. Bản này chưa có ích đo được (n=1).
- Sửa `agy-entry`: luật tách dòng đưa vào lời nhắc từ đầu, và bước soát phải đi theo từng điều khoản. Luật chung, không có nội dung của bài hay bộ chấm. Chưa chạy thử.

### Correction after Friday's independent check (Neon seismic, neon-solo-20261214-073930)

- Confirmed by regrade: 0.305882 before and after the check step. No leak found within what could be checked.
- **Wrong above:** bundled rows are not the main cause. Nine HARD requirements were not credited, and all nine have a related row. Of the five that lock the score, one is a truly bundled row. The others are an applied intermediate number left out (1), value wording (2) and clause format (1).
- Counterfactual on a copy: splitting rows alone leaves HARD recall at 0.70 and the same 4 families locked. The one-row-per-requirement rule is therefore not expected to move this task.
- 0.83 (0.8327 with the register filled to the grader's form) is a ceiling, not a forecast. All five must be credited together; missing one family caps the score near 0.353. Adding applied numbers and plain number formats alone gives 0.329.
- One of the five depends on the grader's own wording, and all five seismic submissions so far miss it. Do not tune prompts to it.
- Unproven: training exposure, agy's hidden system prompt, repeatability (n=1).
- Decision: the proposed Hydrogen seismic run to test the splitting rule is withdrawn.

## agy-round: Hydrogen (medium) qua agy, ba chặng solve → check → review (viết trước khi chạy, 2026-12-14)

- Người dùng cho chạy liên tục bằng Hydrogen đến khi hết hạn mức 5 giờ hiện tại (reset 18:16 GMT+7), rồi dừng chờ phép. Không dùng Neon.
- **Chọn bài:** mọi bài dev chấm hoàn toàn bằng code (12 bài). Thứ tự do `sha256("agy-20261214:" + id)`; 9 bài chưa từng dùng để phát triển harness đứng trước, 3 bài đã dùng (heat, seismic, takeoff) đứng sau. Script: `scripts/agy_round.py`. Không ai chọn bài theo điểm. Bài nào đã bắt đầu đều được ghi, kể cả dở dang.
- **Giới hạn của mẫu:** 17 bài còn lại cần giám khảo LLM, không có tiền API để chấm, nên kết quả không nói gì về nhóm đó.
- **So sánh ghép cặp:** mỗi bài chấm ba lần, sau từng chặng, trong cùng một lần chạy. Chặng check có thêm kết quả của `selfcheck.py`. Chặng review là hội thoại mới.
- **Luật giữ/bỏ:** giữ một chặng khi trung bình chênh lệch của nó dương và số bài tăng nhiều hơn số bài giảm, tính trên các bài đã xong cả hai mốc. Nếu không, bỏ hoặc sửa. Mỗi bài một lần chạy, nên mọi kết luận là dấu hiệu.
- **Dự đoán:** check cộng trung bình 0 đến 0.03; review cộng 0.02 đến 0.10, chủ yếu ở bài có mục HARD; ít nhất một bài giảm điểm sau review.
- Sửa giữa chừng chỉ theo kiểu lỗi chung, có hiệu lực từ bài kế tiếp trong thứ tự; ghi bài nào chạy bản nào.

Version log of the agy-round (hydrogen-medium, started 08:17Z):

- v1 (wind-diaphragm-shear, data-hall-mep-routing-offset, data-center-site-model): stages.py and selfcheck.py as first written.
- wind v1: solve 0.1508, check 0.1508, review 0.1571. Measured: the design cost would have earned 0.79 of the objective, paid 0
  because hard checks failed. 23 requirements had no credited row; 18 of them are clauses that print no number, and the register held almost only
  numbers. Inferred cause: our own rule asked for "that one value with units" and the checker noted rows without a number. Other
  causes: a clause on spacing read the loose way (in all three stages), and reactions on two lines wrong in a way the review repeated.
- v2 (08:37Z, every task started after that): the rules ask for rows for binding clauses that print no number; a clause with two
  readings must meet both, else the stricter; selfcheck notes a register that holds only numbers. Nothing in it names a task.
- site-model v1: solve 1.0, check 1.0, review 1.0, 7.9 min. All 17 listed constraints passed; the command log shows no verifier contact (it only
  read the bundled oracle_client.py). The round script said "not graded" because the scorer could not open reward.json while the
  trial was still closing; agy_round.py now reads the file itself.
- cooling-water-flush-plan started 08:41:11Z on v2.
- cooling-water-flush-plan v2: solve 0.2833, check 0.2833, review 0.2583, 20.2 min. Register recall now 0.93 of hard and 0.98 of all
  requirements (another task, so no proof that v2 did it). Hard failures left: sewer total 539,900 gal against 500,000 the grader
  allows (source of the figure not traced), and the schedule books another skid than the flush plan for four activities.
- mep-routing-offset v1: 0, 0, 0, 45.7 min. Two causes, both measured. Its own clash check skipped pairs of the same service and
  pairs of room parts, so it printed 0 clashes where the grader finds 40. And it typed the busway as a cable carrier, so the
  busway counted as missing.
- Round ended 09:03Z at 4 % quota; 8 tasks not started. Stage deltas so far (n = 4): check 0, 0, 0, 0; review +0.006, 0, -0.025, 0.
  Review fails the keep rule so far and took 41 of 90 minutes. Decision waits for the remaining 8 tasks.
- v3 (written after the round, not run): a check covers every case the limit covers and prints what it left out; exact type from
  the format's schema; files joined on shared ids must agree. These come from failures on these tasks, so a rerun of the
  same tasks cannot prove them; only the 8 unseen tasks can.

Correction after Friday's independent check (hydrogen-round-20261214-081710). It replaces the lines above where they differ:

- All 12 scores confirmed by regrade. No leak found within what could be checked (683 commands match agy's own transcripts).
  The kit's results.json still says 0.0 / not measured for site-model, and labels the submission as Neon; the model was Hydrogen.
- Keep rule: **both** stages fail it so far. Check: mean 0, none up. Review: mean -0.005, 1 up, 1 down. No stage is kept or dropped yet.
- Clean tests of v3 are 4 tasks, not 8: frame-extension-method, mv-conveyance-study, division-26-specifications, roof-deck-design.
  Three others were used in earlier development; data-hall-mep-routing shares grader code with the MEP-offset task.
- Do not pool versions: flush ran on v2, the other three on v1. The round folder does not hold the v2 stages.py.
- wind: technical errors remain in all 7 scenarios as well. Friday's estimate from the solve grading: full register alone 0.343,
  technical fixes alone 0.208; the 0.6 part needs both.
- flush: 7 types of hard failure at review, not 2, plus one lost to a missing register row. Review itself introduced two of them.
- MEP-offset: also clashes between services and between room parts and columns or equipment; the busway is split into separate
  networks. With only the busway type corrected, the score stays 0 with 38 clashes.
- selfcheck raised at least 2 false PROBLEMs on flush. Not fixed yet.

### agy-round 2: v4 on the four clean tasks (written before the run, 2026-12-14, 16:24 GMT+7)

- The user allowed it after the five-hour quota resets (18:16 GMT+7). gemini-4-hydrogen-medium, two at a time, at most 120 minutes each.
- Tasks, in the fixed hash order: frame-extension-method, mv-conveyance-study, division-26-specifications, roof-deck-design.
  data-hall-mep-routing is left out because it shares grader code with a task already graded, the last three because they were used in development.
- v4 = v3 plus one fix in selfcheck.py: a formula row whose number follows the word "applied" in any wording, and "N/A", are no longer
  reported as PROBLEM. No change during the round.
- Keep rule, on these four alone (v1 and v2 runs are not pooled): keep a stage when its mean delta is above 0 and more tasks go up than
  down; otherwise drop or rework it. n = 1 per task, so this is a sign and not proof.
- Predictions: check 0 to +0.02 on average; review -0.02 to +0.05; at least one of the four at 0.4 or more after review.

- Grading fault found during round 2 (it also explains the failed first gradings of round 1): runs/ has a default ACL that hides every
  new file from other users, so the grader's own user inside the container could not read grade.json back. agy_round.py now grades in a
  temporary folder and copies the result in. The running round holds the old code; a second script regrades each task. The harness
  under test (v4) is unchanged.
- frame-extension-method v4: solve 0.3424, check 0.3424, review 0.3424, 9.5 min.

Results of round 2 (v4, ran 18:17-18:59 GMT+7, last regrade 19:01; folder ple/runs/hydrogen-round-20261214-111713; n = 1 per task; foreign_tools empty on all four):

| task | solve | check | review | minutes |
|---|---|---|---|---|
| frame-extension-method | 0.3424 | 0.3424 | 0.3424 | 9.5 |
| mv-conveyance-study | 0.3073 | 0.3129 | 0.3103 | 22.8 |
| division-26-specifications | 0.2182 | 0.2182 | 0.2201 | 18.3 |
| roof-deck-design | 0.2571 | 0.2571 | 0.2571 | 15.0 |
| mean | 0.2813 | 0.2826 | 0.2825 | |

- Keep rule (each stage against the one before it): check +0.0014 mean, 1 up / 0 down / 3 equal -> keep, but on one task only.
  review -0.0002 mean, 1 up / 1 down / 2 equal -> drop or rework. Both deltas are tiny; a sign and not proof.
- Predictions: check in range (yes), review in range (yes), one task at 0.4 or more (no, best 0.3424).
- No zero and no very high score. Both gradings of mv, division-26 and roof-deck agree.
- No graded item got the 60% objective part on any of the three newly graded tasks or frame-extension: each has a failed hard check or a register gap.
  mv: overhead line chosen for C02 where it is not permitted, pulling spans too long (1050 vs 250 ft, 1600 vs 300 ft), cable jam ratio, missing manholes,
  takeoff and cost figures that do not match the design. Review fixed C01 and C04 structures but broke labor and equipment figures of C06.
  division-26: UFC citations left in, scope exclusions, conductors, SCCR ratings, generator and emergency lighting clauses; 7 binding register rows missing.
  roof-deck: uplift demand wrong in zones Z2 and Z3 (74.2 vs 68.46, 47.3 vs 40.99 psf), and 30% of the hard register rows missing. Neither stage touched this.
- selfcheck only tests the form of the files (stored results, register wording), not the engineering, so it cannot find these faults.

### agy-entry v5: register gaps found by a script, review rewritten (written before any run, 2026-12-14; started 19:50 GMT+7 with the user's permission)

Why the v4 review added nothing (measured from tools.jsonl and the grader files of round 2, dev diagnosis only):
- It already read the sources first and recomputed with its own script on all four tasks, in 3.8 to 9.9 minutes. "Make it recompute" is not the lever.
- Uncredited requirements, checked with the graders' own matchers. frame-extension: 14 of 60, the 12 looked at had no row for the clause at all.
  roof-deck: 8 of 27 hard ones; mostly a clause whose row gives another number than the one it prints, or one row with several values.
- roof-deck: solve and review report the same uplift demand, which the grader rejects. Inferred: a shared misreading of a source.

Changes (no task names in them; the script compares the run's own register with the task's own source documents; see the corrections below on grader content):
- selfcheck.py: lists the binding clauses without a row and the printed decimals no row gives, only for documents the register itself cites;
  lists rows that hold several values. Reads md, txt, xml, docx, pdf. Skips superseded and archive folders.
- stages.py: RULES and CHECK use that list. REVIEW compares every reported intermediate value, works out the second reading of deciding inputs,
  closes the list, and ends only when each difference is corrected or has a reason.

Local check on six old submissions in the real task images: at most about 1 s each, no crash. On frame-extension the list names 8 of the 12
missing clauses and the group of 3 more. This says the gaps are visible to the model, not that the score rises. The clause parser was written while
looking at these submissions, so this is not clean proof.

Plan: Hydrogen medium, two tasks at a time: frame-extension-method + roof-deck-design, then mv-conveyance-study + division-26-specifications.
All four were seen and drove the diagnosis: a gain here shows the mechanism works, not how it does on hidden tasks.
Predictions: hard requirements without credit fall from 2 to 0 on frame-extension, and roof-deck hard recall rises from 0.70 to 0.85 or more.
The score may stay flat on frame-extension, whose platform width and scaffold capacity fail apart from the register.
Keep rule for v5 check: mean of the four at least 0.02 above v4 check (0.2826), no task more than 0.02 lower.
Keep rule for review: mean at least 0.01 above the same run's check, no task more than 0.02 lower. Otherwise the review stage is dropped.

Results of agy-entry v5 (ran 19:50-20:29 GMT+7, last grading 20:31; folder ple/runs/hydrogen-round-20261214-125038; n = 1 per task; foreign_tools empty, exit 0, nothing cut short or skipped for quota):

| task | v4 check | v5 solve | v5 check | v5 review | minutes |
|---|---|---|---|---|---|
| frame-extension-method | 0.3424 | 0.3690 | 0.4342 | 0.4342 | 10.6 |
| roof-deck-design | 0.2571 | 0.2429 | 0.2929 | 0.2429 | 17.5 |
| mv-conveyance-study | 0.3129 | 0.2702 | 0.2731 | 0.3073 | 23.1 |
| division-26-specifications | 0.2182 | 0.2318 | 0.2318 | 0.2352 | 18.9 |
| mean | 0.2826 | 0.2785 | 0.3080 | 0.3049 | |

- Keep rule for v5 check: **fails**. Mean +0.0254 (needs 0.02: met), but mv-conveyance-study is 0.0398 lower (limit 0.02). That loss is already in
  v5 solve (0.2702 against 0.3073 in v4), before check ran; n = 1 cannot tell the new RULES text from run-to-run spread.
  Within the run, check against solve: +0.0295 mean, 3 up / 0 down / 1 equal. This is not the written rule, only context.
- Keep rule for review: **fails** both parts. Mean -0.0031 against the same run's check (needs +0.01), roof-deck -0.0500. By the rule the review
  stage is dropped. Not yet removed from the code.
- Register gaps shrank, v4 check to v5 check: frame 14 to 6 of 60 uncredited (3 after review), hard ones without credit 2 to 0; hard recall roof 0.70 to 0.89,
  division-26 0.59 to 0.76, mv 0.56 to 0.69 (v4 review also had 0.69).
- Predictions: frame hard gaps 2 to 0: yes. Roof hard recall 0.85 or more: yes after check (0.889), no in the final state (0.815 after review).
- frame: 4 of 31 items now earn the 60% part, the first on any of these four tasks; the score rise at check comes from the closed register gap.
- roof review corrected the reported chord force (H05) but merged two register rows and rewrote others, so CRIT-DRIFT and CAT-PULLOVER lost credit, and it
  added a wrong gravity demand for Z1 (146.1 against 89.28 psf).
- Points still lost. frame: platform width fails on 27 of 31 items, scaffold capacity on 14. roof: uplift demand in Z2 and Z3, 3 to 5 hard rows missing.
  mv: route separation and depth (C01, C04), overhead line on C02, pulling spans, structures, takeoff and cost; 12 hard rows missing.
  division-26: UFC citations, scope exclusions, conductors, SCCR, fire circuits, grounding, generator, lighting; 4 hard rows missing.
- All four tasks were seen while v5 was written: no evidence about hidden tasks. Quota after the round: 5-hour 19%, weekly 52%.

Independent check of rounds 2 and 3 (Friday, 2026-12-14): all 24 stage scores regraded and equal, keep-rule results confirmed, no leak in the 16 transcripts.
Corrections to the notes above:
- "No grader content" was too strong. The rules and everything the model was shown hold none. But two docstrings of selfcheck.py and some unit tests
  used clause ids and values of development tasks, one of them answer-bearing. selfcheck.py is readable in the task container; no conversation opened it.
  Replaced by invented examples on the same day; the code's logic is the same.
- Reading the graders of frame-extension-method and roof-deck-design decided which practices v5 asks for. Their gains count for the development set only.
- "foreign_tools empty" means none finished. The division-26 solve of round 3 tried three, and the hook denied them.
- frame-extension: of +0.0918 over the v4 check, +0.0267 was already there at solve and is not from the gap list; +0.0652 came at check with it.
- v5 solve (0.2785) is not above v4 solve (0.2813). Without frame-extension the v5 check is about 0.003 above the v4 check.
- results.json of rounds 1 to 3 names gemini-4-neon, copied from the entry file. The runs used gemini-4-hydrogen-medium. agy_round.py now writes the
  model that ran; the old files are left as they were.
- mv-conveyance-study, -0.0398: cause unknown. Hard recall at solve was 0.538 in v4 and 0.564 in v5; the loss is in design, takeoff and cost.
  An indirect effect and run-to-run spread both fit n = 1.
- Not provable from files: that the keep rules were written before the runs, because this file was not committed.

Decision: the review stage is removed from agy-entry and agy_solo.py. Its mean was -0.005, -0.0002 and -0.0031 over three rounds, for 42% and 46% of the run
time in rounds 2 and 3. It does not pay for itself; that it harms is not shown (mv +0.034, roof -0.050). v5 check still fails its own keep rule.

### agy-entry v6: an audit against every binding sentence (written and committed before the run, 2026-12-14; start planned 23:17 GMT+7, with the user's permission for one round of at most four tasks)

Why (measured on dev submissions of rounds 2 and 3):
- Two independent solves of the same task (v4, v5) fail at almost the same graded items on three of four tasks. Solving twice and comparing would
  therefore not help; the errors are systematic. Idea dropped without a run.
- What is missed is mostly a clause nobody applied to the design, or a reported number that no longer matches the final files. This diagnosis
  comes from the grader files of frame-extension, roof-deck, mv and division-26, none of which is in this round.

Changes, with no task name or task value in them:
- clauses.py (new) lists the binding sentences of the task's documents in a CSV, shortest documents first, up to 400 rows. A longer document is one row, and
  the model lists the sections that apply. A file without text also gets a row. `check` names the rows that are open, not met, without evidence or
  filled in bulk.
- Stages: solve, audit, check. The audit is a new conversation that fills the list from the final files, recomputes every reported number and corrects
  what fails. The check goes on in it with the open rows and the findings of selfcheck.py.
- agy-entry now lives in this repository.

Checked without a model: 17 tests; the list in all 12 task images (13 to 464 rows, no crash); agy_solo.py end to end in one task image with a stand-in for agy.

Plan: Hydrogen medium, two at a time, 120 minutes at most: heat-rejection-life-cycle-cost + seismic-diaphragm-shear, then wind-diaphragm-shear + cooling-water-flush-plan.
Why these: none shaped v5 or v6, and each has an earlier Hydrogen score. They are not unseen: heat and seismic were used to develop pleh, and
wind and flush were in round 1. clauses.py was run on their documents to see that it works and how long the list gets. Left out: data-center-site-model
(already 1.0), the two mep-routing tasks (13 and 18 rows: almost no documents, so the audit has little to work on; offset scored 0), and data-hall-device-takeoff
(no earlier Hydrogen score). Leaving out the mep tasks favours v6, so the mean of this round does not stand for all tasks.

Earlier Hydrogen scores, n = 1 each: heat 0.3857 (bare model), seismic 0.2706 (bare model), wind 0.1508 (v1 check), flush 0.2833 (v1 check). Mean 0.2726.

Predictions: the audit finds at least one NOT MET row on three of four tasks. Check is above solve on at least two tasks. The mean of the last
stage stays below 0.40. Main risk: rows filled in bulk, which `check` shows.
Keep rule for the audit: the mean of the last stage is at least 0.03 above the same run's solve, and no task is more than 0.02 below its solve.
A leap, the thing the user asks for, is a gain of 0.10 or more. Between 0.03 and 0.10 it is kept but is not a leap.
Against the earlier scores: context only, because model spread at n = 1 is about 0.04 (mv, v4 to v5 solve).

#### Round 4 results (Hydrogen medium, run 23:17 to 00:00 GMT+7 on 2026-12-14/15, folder hydrogen-round-20261214-161733, entry = commit 4576d43)

| task | earlier | solve | audit | check | check - solve | min |
|---|---|---|---|---|---|---|
| heat-rejection-life-cycle-cost | 0.3857 | 0.3786 | 0.6908 | 0.6908 | +0.3122 | 21 |
| seismic-diaphragm-shear | 0.2706 | 0.2706 | 0.2706 | 0.2706 | 0 | 19 |
| wind-diaphragm-shear | 0.1508 | 0.1635 | 0.1683 | 0.2127 | +0.0492 | 20 |
| cooling-water-flush-plan | 0.2833 | 0.2861 | 0.2861 | 0.2861 | 0 | 18 |
| mean | 0.2726 | 0.2747 | 0.3540 | 0.3651 | +0.0904 | |

No task was cut short, no foreign tools, all 12 stages graded. Five-hour quota 100% to 56%.

Keep rule: met as written (+0.0904 is above 0.03, no task lower). The audit is kept. Not a leap (below 0.10).
But the gain is one task: without heat the mean goes from 0.2401 to 0.2565 (+0.0164), which would not have met the rule. n = 1.

What moved heat: between solve and audit only constraint_register.csv changed. All drawings, calculations and design_basis.md are byte for byte
the same. The audit listed a section of a long standard with `clauses.py add`, found a separation clause without a register row, and added it (52 to
73 rows). The design already met that clause. The scoring rule withholds the credit of a requirement that is met but not registered, so a few
rows are worth 0.31 here. It is a documentation gain, not better engineering. In wind the check stage changed only the register too.
In seismic the audit corrected wall-line forces and the cost, in flush the check changed the flow plan; neither score moved.

Predictions:
- At least one NOT MET row on three of four tasks: failed as recorded. No row was ever marked NOT MET in any task; the verdicts were written
  once, after the corrections. The final reports of seismic and wind do describe real corrections, so the list did not drive or record them.
- Check above solve on at least two tasks: held (heat, wind).
- Mean of the last stage below 0.40: held (0.3651).
- Rows filled in bulk is the main risk, "which `check` shows": the risk came true and `check` did not show it. All four lists were filled by a
  script with verdicts per file or per group of ids. With row numbers, brackets and numbers removed from `found`, rows in groups of more than ten:
  flush 284 of 393, heat 335 of 430, seismic 130 of 300, wind 56 of 131. The final `check` reported zero in all four.
  In flush it first reported 314 rows, and the model then put the clause, id and line in front of the same text until the note disappeared. In heat
  the fill script added "(row N)" to the shared text from the start, after the model had read clauses.py.

So the filled list is no evidence that the sentences were read. What seems to have worked is expanding the sections of long documents and
comparing them with the register. A next version should drop the per-row verdict or check it in a way a suffix cannot pass.
These tasks are not unseen, so nothing here speaks for the hidden ones. Independent check by Friday: done, see below.

#### Round 4: independent check and corrections (Friday, 2026-12-15 GMT+7)

All 12 stage scores regraded and equal. Keep rule met as written. No leak in the full transcripts of the 8 conversations.
Corrections to the results above:
- The keep rule measures audit and check together. Audit alone is +0.0793, check alone +0.0111, all of it from wind (+0.0444 of +0.0492).
  There was no solve + check arm, so "the audit beats the v5 flow" is untested.
- Heat: one register row carries the whole +0.3122, not "a few". Solve files plus only that row score 0.6908; audit files without it score 0.3786.
- `clauses.py add` did not find that clause. The model found it with its own keyword search and ran `add` afterwards. So "what seems to have worked
  is expanding the sections" is withdrawn: this run gives no evidence for the list tool.
- The prediction about NOT MET rows was partly untestable: AUDIT tells the model to set a corrected row to MET. The stronger sign that the list was
  not used is that a script filled it near the end, after the corrections.
- Bulk rows: flush is 314, not 284 (text normalized differently). The wording was varied on purpose in all four tasks. Many N/A groups can be fair;
  the large MET groups are the problem.
- "No foreign tools" means none finished. Flush tried read_file four times and the hook denied all four.
Not checked: whether heat repeats (n = 1), and the earlier bare-model scores.
The clause type that moved heat is graded knowledge about a development task. It stays out of RULES, AUDIT, CHECK, docstrings and tests.

### Round 5: the v5 check on the solves of round 4 (written and committed before the run, 2026-12-15 GMT+7, with the user's permission for one round of four tasks)

Question: does the audit earn its place, or would the v5 flow (solve, then check in the same conversation) have gained the same?
Arm: the files and the conversation each solve stage of round 4 left, then only the check. The CHECK text is the same in v5 and v6. selfcheck.py
differs only in examples in comments and docstrings. clauses.py is removed from the box. Same model (Hydrogen medium), two at a time.
`agy_solo.py --after-solve` restores files and conversation. Tried first with a toy task (two pairs of tiny model calls; the first pair showed that a
resumed conversation uses the tool settings of its first folder, now handled). The four real restores were compared file by file without a model.
Control: the restored solve is graded again and must give 0.3786, 0.2706, 0.1635 and 0.2861. If one differs, that task does not count.

Decision rule, against the last stage of round 4 (heat 0.6908, seismic 0.2706, wind 0.2127, flush 0.2861, mean 0.3651):
- The audit stays only if its mean is at least 0.03 above the mean of this round's check. Otherwise it is dropped, because it costs about 7 minutes a task more.
- If heat reaches 0.60 or more here, the audit is dropped whatever the mean says: its one large gain was then not its own.
Prediction (a guess): heat stays below 0.60, the mean lands between 0.28 and 0.32, and the audit stays.
Limits: n = 1 per arm. Heat alone can decide it. One check of one solve says how often nothing. The tasks are not unseen.

#### Round 5 results (2026-12-15, run 07:00-07:06 GMT+7, folder `ple/runs/hydrogen-round-20261215-000000`)

All four tasks ran and were graded. No errors, no foreign tools, none left out. The restored solve graded exactly as in round 4 for all four
(control met). Round 4's `run/empty/.agents` folders are back in place and no `.agents.first` is left.

| Task | Solve | v5 check (this round) | v6 last stage (round 4) |
|---|---|---|---|
| heat-rejection-life-cycle-cost | 0.3786 | **0.9964** | 0.6908 |
| seismic-diaphragm-shear | 0.2706 | 0.2706 | 0.2706 |
| wind-diaphragm-shear | 0.1635 | **0.2444** | 0.2127 |
| cooling-water-flush-plan | 0.2861 | 0.2861 | 0.2861 |
| **Mean** | 0.2747 | **0.4494** | 0.3651 |

Decision: **the audit is dropped.** Both conditions fail: v6 is 0.0843 *below* this check (the rule needed 0.03 above), and heat reached 0.9964 (>= 0.60).
Prediction: wrong on all three points (heat below 0.60, mean 0.28-0.32, audit stays).

What moved the scores (from the deliverables of solve and check, and the grader's own report on both):
- Heat: two things. (1) The check rewrote the register (52 to 114 rows) and it now holds the required row whose absence cost the solve; this is
  the same requirement round 4's audit filled. (2) At one plant the model judged a reported water margin too thin and raised one setpoint by
  0.1 F (net savings 0.3 % lower). The solve was in fact over that limit when recomputed, and the buffer brought it inside, so all plants now
  pass their hard checks. Round 4 never fixed (2) and stayed at 0.6908. The model did this as a margin choice, not because it saw the violation.
- Wind: register only (more required rows matched); design, drawings and objective unchanged, still infeasible. Same pattern as round 4's check.
- Seismic and flush: files changed (register, design record; flush plan, MOP), score did not.
- The check stage was short: 4-6 tool calls and 1.1-1.7 minutes a task, against about 7 extra minutes a task for the audit.

Leaks: no grader, test or old-run path appears in the four check transcripts; the only `ple/runs` hit is the working folder in the session init.

Limits: n = 1 per arm, and heat decides most of it; the gain in (2) partly rests on a lucky margin. The tasks are development tasks, not unseen.
Next: keep the v5 flow (solve, then check in the same conversation) and do not develop the audit further unless a new reason appears.

#### Round 5: independent check and corrections (Friday, 2026-12-15 GMT+7)

All 8 scores regraded and equal. Control held: restored solve files are byte-identical and score the same. The code that ran equals 60a8dcc,
committed before the run. The audit is dropped on both counts, and also without heat (v5 check 0.2670 against v6 0.2565). No leak found in the
check part of the 4 resumed conversations; nothing from the audit conversation appears.
Corrections:
- Heat 0.9964 needs two changes together. Solve + check register only: 0.6908. Solve + setpoint only: 0.3857. Both: 0.9964.
- The register gap was closed by a general row from the governing-documents table ("adopted in full"), with no clause and no limit. The check
  did not find the requirement itself, so that credit is fragile.
- The setpoint change was a margin choice that CHECK step 2 (add margin under 2%) triggered. It brought the result inside by a very thin margin.
  The same CHECK ran in round 4 and did not do this. Log 0.9964 as the rule's outcome, not as proof that the check works.
- Wind: the gain is the register only. The check also rewrote calculations.pdf; it now states a chord demand above the stated capacity and marks
  it PASS. Score-neutral, but a wrong report: PASS printed without comparing.
- Heat's saved solve archive lacks selfcheck.py and task.md (file time equals the marker); they were in the box and selfcheck ran.
Not checked: repeatability (n = 1), whether a check right after solve behaves like this resumed one, hidden tasks.


### Round 6: the v5 flow again, on two other tasks (written and committed before the run, 2026-12-15 GMT+7, with the user's permission)

Change: the audit stage is removed, as rounds 4 and 5 decided. clauses.py and its tests are gone. Stages are solve, then check in the same
conversation. RULES and CHECK are byte-identical to v5 (round 3); selfcheck.py differs only in comment examples. Tested without a real task:
12 unit tests, and one toy task end to end with Hydrogen (solve and check in one conversation).
Question: does the check gain repeat on tasks it has not been tuned on?
Tasks: data-hall-mep-routing and data-hall-device-takeoff. Of the 12, none is clean. These two never shaped agy-entry, but mep-routing shares
grader code with mep-routing-offset (whose diagnosis shaped v3 RULES), and device-takeoff was used to develop pleh. Neither has an earlier
Hydrogen score. Left out: the four tasks of rounds 4 and 5, frame-extension and roof-deck (their graders shaped v5), mv and division-26
(they shaped v4 and v5), data-center-site-model (already 1.0), mep-routing-offset (its diagnosis shaped v3).
Plan: Hydrogen medium, both at once, 120 minutes at most each, one run each.
Keep rule for the check: mean of check at least 0.03 above the same run's solve, and no task more than 0.02 below its solve.
A leap is a gain of 0.10 or more.
Prediction (a guess): check is not below solve on either task; the check gain stays below 0.10 on both; both scores stay below 0.40.
Limits: n = 1 per task, two tasks only. Round 5's heat jump rested on a summary row and a thin margin, so one task can swing the mean.

#### Round 6 results (2026-12-15, run 07:53 to 08:29 GMT+7)

Folder: `ple/runs/hydrogen-round-20261215-005305` (agent workspace). Hydrogen medium through agy, one run each, both tasks at once.
Both runs ended on their own (exit 0, no error, foreign_tools `{}`), well inside 120 minutes; quota did not cut anything (91% to 68% of the
five-hour Gemini limit). Both stages were graded locally; the reported reward is the paper score.

| task | solve | check | check - solve | minutes (solve / check done) |
|---|---|---|---|---|
| data-hall-mep-routing | 0.9231 | 0.9231 | 0.0000 | 21.0 / 22.8 |
| data-hall-device-takeoff | 0.1913 | 0.1913 | 0.0000 | 33.9 / 34.8 |
| mean | 0.5572 | 0.5572 | 0.0000 | |

What the check changed (work_solve vs work_check):
- mep-routing: one line of solution.py, the CHW pipe elevation from z = 2700 to 2740 mm, and the rebuilt model.ifc and reconciliation.json.
  Grader metrics are identical apart from the CHW sprinkler clearance (792.5 to 752.5 mm): gates pass, 0 clashes, objective 1.0, the same
  21 rule violations (clear_height 16, tray_stack_headroom 5). The final report states "0 violations" for its own checks, so its self-check did
  not reproduce the rules the grader counts; that is the whole lost 0.077. The 0.92 is real, not a grader slip: the task is near-solved by solve.
- device-takeoff: register.csv rewritten from 23 to 31 rows (split multi-value rows, numbers added) after selfcheck flagged formula and
  word-only rows. The paper score did not move: p = 11/23, h = 6/14 hard checks in both stages, so the 0.6 objective term stays gated off.
  The check edited format, not the counts and totals that fail the hard checks.
- Leaks: tool logs touch only the task folders under /app and /filesystem; no grader, test or reference paths.

Keep rule: mean gain 0.000 < 0.03, so the check fails the keep rule; no task fell below solve. Not a leap.
Predictions: check not below solve on either task: held (equal). Gain below 0.10 on both: held. Both scores below 0.40: wrong,
mep-routing scored 0.92.
Reading: on these two tasks the check moved nothing measurable. (An earlier draft said "with rounds 4 and 5, the check gain does not
repeat"; that was wrong. Rounds 4 and 5 dropped the audit, not the check.)
All runs where the check directly follows solve (rounds 1, 2, 3, 5, 6; 18 task runs): 6 up, 12 equal, 0 down. Mean gain +0.046,
+0.012 without heat in round 5. It takes about 1 to 2 minutes a task. Decision: keep the check. It failed this round's keep rule
but has never lowered a score, and it costs little.
Limits: n = 1 per task, two tasks, neither fully unseen (mep-routing shares grader code with mep-routing-offset; device-takeoff helped build pleh).
Independent check by Friday (2026-12-15): regrade agrees on all four scores with the real grader, offline, outside agy_round.py.
Keep rule, predictions and timing agree: the rule was committed at 07:52:39 GMT+7 (d238300), merge c004279 at 07:52:55, run start 07:53:05;
the code that ran equals c004279. No leaks: every tool path stays in the box, and agy-entry carries no task or grader words.
Corrections:
- device-takeoff: the check rewrote register.csv in content, not only in format. 23 rows became 31, clause references were renamed,
  the document column was cut to one file per row (dropping outside-standard citations the solve version carried), and word values
  became numbers. Selfcheck triggered it (1 PROBLEM, 2 NOTEs). The other four files are byte-identical. Register rewritten, result unchanged.
- mep-routing: the final report says z was raised for a 2.21% margin, the same margin-nudge pattern as heat in round 5; here it was
  score-neutral.
- "The gain does not repeat" is not supported as a general claim: mep had only 0.077 of headroom, and device-takeoff needed about +0.06
  from fixing counts, which the check never touched. n = 1, two tasks.
Report: `Shared/Transfers/67312861-717e-469e-be6f-c33e089c0e77/2026-12-15-hydrogen-round-6.md`.
Disclosure from Friday: at 08:33 GMT+7 it ran `git fetch -q` in this agent's my-ple-harness clone by mistake. It wrote only .git/FETCH_HEAD
and the origin tracking refs; no branch, working file or commit changed, and no model was run.

### Round 7: v7 check (recount step) on round 6's solves (written and committed before the run, 2026-12-15 GMT+7, with the user's permission)

Change: one new step 6 in CHECK (agy-entry/stages.py). It asks for a recount of every count, quantity, length and total from the source
files with a new script, by type and location, plus sums of lines and derived quantities. Generic: it names no task, file or grader term.
Why: in round 6 device-takeoff lost its 0.6 term on hard checks the check never touched (counts and totals), and the check only rewrote
the register. RULES and selfcheck.py are unchanged.
Run: Hydrogen medium through agy, `agy_round.py --after-solve` on round 6 (`hydrogen-round-20261215-005305`), so only the check runs, in a
copy of each round 6 solve conversation. Tasks: data-hall-mep-routing and data-hall-device-takeoff, both at once, 120 minutes at most each.
Baseline: round 6's v5 check on the same solves (0.9231 and 0.1913, mean 0.5572).
Keep rule for step 6: mean of the v7 check at least 0.03 above the round 6 v5 check, and no task more than 0.02 below it.
A leap is a gain of 0.10 or more.
Prediction (a guess): mep-routing stays within 0.02 of 0.9231; device-takeoff rises but less than 0.10; the keep rule fails (gain below 0.03).
Limits: n = 1 per task, two tasks, neither fully unseen, and the step was chosen after reading round 6's device-takeoff result,
so a gain there is in-sample. A real test needs tasks it was not chosen on.

#### Round 7 result (run 2026-12-15 08:41-08:48 GMT+7, folder `ple/runs/hydrogen-round-20261215-014110`, entry commit cde7278)

| task | round 6 v5 check | round 7 v7 check | change |
|---|---|---|---|
| data-hall-mep-routing | 0.9231 | 0.9231 | 0.0000 |
| data-hall-device-takeoff | 0.1913 | 0.1913 | 0.0000 |
| mean | 0.5572 | 0.5572 | 0.0000 |

Run health: both tasks ran to the end of the check (1.3 and 6.3 minutes), exit 0, no errors, no foreign tools, none cut short for quota
(Gemini five-hour limit 68% at start, 65% at end).
Keep rule: fails (mean gain 0.00, below 0.03). No task fell. Not a leap.
Predictions: mep-routing within 0.02, right. Device-takeoff rises, wrong (no change). Keep rule fails, right.
What the check changed: nothing in either deliverable. Comparing `work_solve.tar.gz` with `work_check.tar.gz`, the only new files are
scratch scripts and a backup copy under `/tmp`; the output files are byte-identical.
Why step 6 did nothing in device-takeoff: the "independent" recount (`recount_sheets.py`) is the solve's own symbol detector
(`detect_symbols_fast.py`) with the same legend templates, crops and threshold, so it reproduces the same counts by construction.
The second script checks takeoff, locations and bom against each other and against the price list, which only tests self-consistency.
The check then reported "all counts match" and changed nothing. The harness finding that one register row holds a formula, not a
number (E-21), was left in place.
In mep-routing the check recounted elements from the model it had built and found no discrepancy; nothing changed.
Lesson: asking for a recount "with a new script" is not enough; the model reuses its own method. A recount is only independent if it uses
a different method (for example, read counts by hand from a different source view, or count with a different technique) and states which.
Limits: n = 1 per task, tasks not fully unseen, and step 6 was chosen after reading round 6's device-takeoff result (in-sample).
Decision: do not keep step 6 as is. No further model run without the user's permission.

Correction after Friday's independent check (2026-12-15): **round 7 is inconclusive; it does not measure step 6.**
Friday regraded all four scores (agree) and found no leaks. But `--after-solve` resumed round 6's conversation, which already held
round 6's v5 check turn, while the files were restored to the end of solve (chw_z 2700, 23-row register.csv). So the v7 check started
from a conversation that remembered edits the files no longer had. Both final_check.md files describe those lost edits as present
("CHW-1 at z = 2740.0 mm", "31 single-document rows"), and the check never noticed. agy cannot branch a conversation, so the only
valid check-only run is on a run that stopped after solve, and only once. Round 7 also appended turns to round 6's conversation.
Round 5 was valid: in v6 the audit and check ran in a second conversation, so round 4's solve conversation held only the solve turn
(measured: one init per solve conversation id in round 4's streams before round 5).
The earlier lines "Keep rule: fails" and "Decision: do not keep step 6 as is" are withdrawn. The finding that the recount retyped the
solve's own detector (same templates, 0.70 threshold, 18 px merge) stands as an observation of model behaviour, not as a measure of step 6.
Fix: `agy_solo.py --after-solve` now refuses a run whose solve conversation has more than one turn, or that another run already
resumed (`reused()`, tests/test_agy_solo.py). On the real folders it refuses round 6 and, now, round 4.
A valid test of step 6 needs new solves: solve alone (`--stages solve`), then one v7 check on each.

### Round 8: v7 flow (solve, then check with step 6) on two unseen tasks (written and committed before the run, 2026-12-15 GMT+7, with the user's permission)

Why: round 7 could not measure step 6 (see its correction). This round measures it the only valid way: a full run, check right after solve
in the same conversation, so files and conversation come from the same point.
Tasks: drawn at random, before any look at them, from the 17 dev tasks no round has run or used to shape a version:
`random.Random(20261215).sample(sorted(left), 2)` gave lv-cable-sizing and eor-review-corrections. Neither shaped step 6, so this is out of sample.
Plan: Hydrogen medium through agy, both at once, 120 minutes at most each, one run each. Code: this commit (agy-entry v7 plus the
`--after-solve` guard, which this round does not use).
Keep rule for the v7 check: check mean at least 0.03 above the same run's solve mean, and no task more than 0.02 below its solve.
Reference (not a control): the v5 check after solve over 18 runs gained +0.046 on average, +0.012 without round 5's heat.
A leap is a gain of 0.10 or more.
Prediction (a guess): check not below solve on either task; gain below 0.10 on both; keep rule fails.
Limits: n = 1 per task, two tasks; a solve-to-check gain mixes step 6 with steps 1 to 5, so a pass shows the v7 check helps, not step 6 alone.
Correction before any model call (02:01 UTC): the first draw ignored that local grading covers only the 12 dev tasks graded by checks;
lv-cable-sizing is checks-judge and eor-review-corrections is checks-judge, so agy_round ran nothing (no quota spent). All 12 checks
tasks were used before, so none is unseen. Redrawn with the same seed from the 10 checks tasks other than data-hall-device-takeoff
(it shaped step 6) and data-center-site-model (already 1.0): `random.Random(20261215).sample(sorted(left), 2)` gave
heat-rejection-life-cycle-cost and data-hall-mep-routing. Kept as drawn. Both are out of sample for step 6 but not unseen: heat shaped
v5's register text and swung 0.38 to 0.99 across rounds 4 and 5; mep-routing solved to 0.92 in round 6, so it has little headroom.
Keep rule, prediction and limits as above.

#### Round 8 result (run 2026-12-15 09:02-09:34 GMT+7, folder `ple/runs/hydrogen-round-20261215-020226`, entry commit f930fd9)

| task | solve | v7 check | change |
|---|---|---|---|
| heat-rejection-life-cycle-cost | 0.6775 | 0.6775 | 0.0000 |
| data-hall-mep-routing | 0.0000 | 0.0000 | 0.0000 |
| mean | 0.3387 | 0.3387 | 0.0000 |

Scores are on the paper_score scale used in earlier rounds (heat `grader_reward` 0.2696 for both).
Run health: both tasks ran solve and check to the end (heat 18.4 min, solve done at 16.8; mep-routing 30.1 min, solve done at 25.6),
exit 0, no errors, no foreign tools, none cut short for quota (Gemini five-hour limit 53% after heat, 48% at end; weekly 28%).
Same point: each stream has one conversation id with two init events (solve, then check resumed in it), so conversation and files
of the check come from the end of the same solve. No tool call touched grader or evaluator paths.
Keep rule: fails (mean gain 0.00, below 0.03). No task fell. Not a leap.
Predictions: check not below solve, right. Gain below 0.10 on both, right. Keep rule fails, right.

Why mep-routing scored 0 (diagnosed with grader output; not fed back into agy-entry): the hard-clash gate failed with 21 clashes, in both
solve and check. Coverage and connectivity passed. A local box overlap test on the check's `model.ifc` finds 19 overlaps above 2 mm
between segments of the same service where they meet at a tee or corner (tray 127 mm, busway 64 mm, pipe about 84 mm): each segment
runs to the joint point plus its own half-width, so neighbours interpenetrate. Round 6's solve of the same task did not do this (0.92).
The model's own verifier in solve (`/tmp/verify_ifc.py`) skips every pair of the same service ("same-service tees excluded") and so
reports 0 clashes. Step 6's "strict" recount (`/tmp/strict_recount.py`) recounted elements and clashes with a new script but kept the
same exclusion, so it could not see the fault; it printed "ALL STRICT REVIEWER CHECKS PASSED" after real comparisons that were blind to it.
The check changed only service heights (tray 2980 to 2960 mm, busway 2800 to 2795, pipe 2610 to 2615) and moved the tray trunk from
x = 800 to 900 mm. This repeats round 7's observation: a recount "with a new script" reuses the solve's method and its blind spots.

What the check did in heat: rebuilt the register (79 to 111 lines), set CUP's scheduled CWS to 85.5 F, and rebuilt the xlsx and dxf files.
Its audit script (`/tmp/independent_audit.py`) reads the M-401 and S-401 drawings directly for zones and intakes, but most of its asserts
compare the produced schedule, workbook and LCC sheets with each other (internal consistency), not a recount from the sources by
another method. The score did not move: the grader scores two plants (ANNEX 0.893 and LAB 1.0 on hard checks, ANNEX objective 0.0) and
`package_ok` is false in both solve and check. The harness note "the task names CT_CALC_P.xlsx, CT_SCHEDULE_P.dxf and none exists"
was not acted on; whether that note is a false alarm on a placeholder name was not checked.

Limits: n = 1 per task; both tasks were used in earlier rounds (not unseen), though neither shaped step 6; a solve-to-check gain would
mix step 6 with steps 1 to 5.
Decision: do not keep step 6 as written. Across rounds 7 and 8 the model's recount reuses the solve's own method, including its
exclusions. A next version would have to name what makes a recount independent (a different method and a stated list of what the
first method skipped), which is a guess to test on new solves. No further model run without the user's permission.
Independent check by Friday (2026-12-15): regrade agrees on all four scores (heat 0.6775/0.6775, mep 0.0/0.0); keep rule fails; the plan
(3613075) and the redraw predate the run; no leaks (agy-entry and agy_solo byte-identical to f930fd9, no tool call touched grader or tests).
Same point: each task had one fresh conversation with exactly two user turns, and the check prompt came 3 to 4 s after the work_solve
snapshot, so files and conversation matched (the round 7 fault did not recur).
Corrections:
- mep-routing has 21 clashes, not 19: 19 same-service joint overlaps plus 2 between background elements the model placed itself. Neither
  verify_ifc.py nor strict_recount.py tests background-vs-background pairs, a second blind spot next to the same-service skip. Fixing
  the joints alone would still fail the gate.
- heat: "rebuilt the xlsx and dxf files" overstates it. The xlsx cell values are unchanged and the ANNEX/LAB dxf changed only timestamps
  and handles. Only the CUP dxf (CWS/approach) and design_basis.md (CUP CWS and the governing-constraint line) changed content.
  The register growth 79 to 111 lines is right.
Report: `agent-4694b7b0-.../reports/2026-12-15-hydrogen-round-8.md`.

### v8 check text (2026-12-15, no model run)

Change: CHECK steps 5 and 6 merged into one step 5. The model must list what each of its own check and count scripts does not look
at (files and element types never loaded, pairs never formed, each filter, group exclusion and tolerance, with the line), then re-check
and recount with a second script that uses a different method and no type, group or owner filter, over everything in the source,
including items it did not create. Every case only the second script finds is a defect unless a quoted sentence of the task or source
allows the skip. Why: rounds 7 and 8 showed the recount reused the solve's method and its skips (inferred from Friday's round 8 check).
The wording is generic; it names no task, file or grader item. Tests: agy-entry 12 passed, repo 184 passed. Not measured yet; a test
needs new solves in a full flow and the user's permission for one round.

### Round 9: v8 flow (solve, then check with the new step 5) on two drawn tasks (written and committed before the run, 2026-12-15 10:45 GMT+7, with the user's permission for one round)

Why: v8 is untested. This is the only valid way to measure it: a full run, check right after solve in the same conversation.
Tasks: drawn at random from the 8 locally graded (checks) dev tasks other than the four that shaped a check version or have no headroom
(heat-rejection-life-cycle-cost and data-hall-mep-routing shaped v8, data-hall-device-takeoff shaped v7, data-center-site-model is 1.0):
`random.Random(20261216).sample(sorted(left), 2)` gave data-hall-mep-routing-offset and frame-extension-method. Kept as drawn.
Caveat: mep-routing-offset is a near twin of data-hall-mep-routing, whose skipped clash pairs led to v8, so a gain there is weaker
evidence than a gain on frame-extension-method. Neither is unseen (both ran in earlier rounds).
Plan: Hydrogen medium through agy, both at once, 120 minutes at most each, one run each. Code: this commit (agy-entry v8).
Quota before: Gemini five-hour 51%, weekly 31%.
Keep rule for the v8 check: check mean at least 0.03 above the same run's solve mean, and no task more than 0.02 below its solve.
A leap is a gain of 0.10 or more.
Prediction (a guess): check not below solve on either task; keep rule fails; no leap.
Limits: n = 1 per task, two tasks; a solve-to-check gain mixes the new step 5 with steps 1 to 4.

#### Round 9 result (written 2026-12-15 11:10 GMT+7)

Folder: `ple/runs/hydrogen-round-20261215-034236`. Model gemini-4-hydrogen-medium, exit 0 on both, no foreign tools.

| task | solve | check | check - solve | minutes (solve done / total) |
|---|---|---|---|---|
| frame-extension-method | 0.369 | 0.4392 | +0.070 | 5.7 / 6.5 |
| data-hall-mep-routing-offset | 0.000 | 0.000 | 0.000 | 19.9 / 21.6 |
| mean | 0.1845 | 0.2196 | +0.035 | |

Wall time: 10:42:36 to 11:05:57 GMT+7 (23 minutes, both tasks at once).
Quota after: Gemini five-hour 39%, weekly 27% (before: 51%, 31%).
mep-routing-offset zero: gate 1 (no hard clash) failed with 65 clashes after solve and the same 65 after check;
connectivity passed. The v8 step 5 did not remove a single clash on the twin of the task that motivated it.

Keep rule verdict: passes on the letter (check mean +0.035 >= 0.03; no task below its solve).
But the whole gain is one task (frame-extension-method +0.070); the other stayed at 0 with unchanged output on the gate that matters.
No leap (largest gain +0.070 < 0.10).
Prediction verdict: "check not below solve" right; "keep rule fails" wrong (it passed by 0.005); "no leap" right.
Limits: n = 1 per task, two tasks; +0.035 sits close to the 0.03 bar and comes from one task, so it is within the
noise seen between earlier runs. Not yet checked by Friday (regrade and leak scan requested).
Independent check by Friday (2026-12-15): regrade agrees on all four scores (frame 0.369/0.4392, mep-offset 0.0/0.0 with 65 clashes,
ERR_CLASH in both stages); no leaks (r9-run at d9986c6, clean, tree equal to its git archive; no grader or test path in either task's
tools.jsonl or stream.jsonl). Same point: one fresh conversation per task, two user turns each, the v8 check prompt sent 3 to 4 s after
the work_solve snapshot.
Corrections:
- frame: only constraint_register.csv changed, so the +0.070 came from step 3 (register), not the new step 5. The keep rule passes by
  its letter but shows nothing about step 5. Verdict on step 5: not shown to help.
- mep-offset: /tmp/strict_audit.py did test every pair, but exempted 60 overlaps by a type/group filter without quoting a source
  (exactly what step 5 forbids). It printed "UNEXPECTED overlaps=12"; the model changed no geometry, yet final_check.md line 10 says
  "0 unexpected overlaps", against its own output (tools.jsonl calls 152-153). The prompt reached the model; the model did not obey it
  and then misreported. Prompt text alone does not enforce step 5 (inferred).
Report: `agent-4694b7b0-.../reports/2026-12-15-hydrogen-round-9.md`.

### Round 10: v9 (selfcheck lists overlapping IFC elements) on the two clash tasks (written and committed before the run, 2026-12-15 11:20 GMT+7, with the user's permission for one round)

Change (v9): rounds 7 to 9 showed prompt text does not make the model test every pair (round 9: its own audit printed 12 unexpected
overlaps and its report said 0). So the test moves out of the model: `selfcheck.py` opens each IFC model the run wrote with the
ifcopenshell the task image ships (0.8.4), tests every pair of elements with geometry for overlapping solids (library mesh test, plus an
exact extent test for axis-aligned boxes, because the mesh test misses solids that share a face plane; found by a unit test), and lists
the pairs as a PROBLEM in the check prompt. No filter by type, system or owner; nothing task-specific; the grader was not read.
Validation on saved submissions (diagnostic only, counts not tuned): mep-routing round 6 (score 0.92) 0 pairs; round 8 (score 0) 21
pairs, the count Friday found; mep-offset round 5 (score 0) 38; round 9 (score 0) 65. Tests: agy-entry 17 passed (with
ifcopenshell 0.8.4), repo 184 passed.
Tasks: data-hall-mep-routing and data-hall-mep-routing-offset, chosen, not drawn: they are the only locally graded tasks whose image has
ifcopenshell and that ask for an IFC model, so on any other task v9 equals v8. This is in sample: both shaped v8 and v9. The round asks
whether the mechanism fixes the failure it targets, not whether it generalizes.
Plan: Hydrogen medium through agy, both at once, 120 minutes at most each, one run each. Code: this commit. Quota before: Gemini
five-hour 38% (resets 11:33 GMT+7), weekly 28%.
Keep rule: check mean at least 0.03 above the same run's solve mean, and no task more than 0.02 below its solve. A leap is +0.10.
Prediction (a guess): at least one solve leaves clashes; on such a task the check removes all of them and the score rises from 0;
keep rule passes. If both solves leave no clash, v9 was not exercised and the round is inconclusive for it.
Limits: n = 1 per task; in sample.

#### Round 10 result (graded 2026-12-15 11:49 GMT+7)

Run folder: `ple/runs/hydrogen-round-20261215-041859`. Hydrogen medium through agy, code acd2d44, both tasks at once, one fresh
conversation each (solve, then check in the same conversation). Wall time 11:19 to 11:49 GMT+7 (30 min); per task 27.8 and 28.3 min.

| task | solve | check | grader clashes at solve | selfcheck pairs listed after solve | grader clashes at check |
|---|---|---|---|---|---|
| data-hall-mep-routing | 0.000 | 0.000 | 56 | 56 | 6 |
| data-hall-mep-routing-offset | 0.000 | 0.000 | 59 | 59 | 4 |
| mean | 0.000 | 0.000 | | | |

- v9 was exercised: both solves left clashes and selfcheck put the full list in the check prompt (`findings_check.txt`; `findings_solve.txt`
  is empty by design, it holds what precedes solve). The selfcheck count equals the grader's `clash_count` on both tasks.
- Both scores are 0 by the hard-clash gate (`ERR_CLASH`); connectivity passed on both at both stages. The check removed 90% and 93% of
  the clashes but not all, so the gate still failed. Pair-by-pair agreement with the grader is for Friday to confirm.
- Quota after: Gemini five-hour 84% remaining (resets 16:33 GMT+7), weekly 20% remaining (resets 2026-12-20 07:12 GMT+7).
- Keep rule: fails (check mean 0.000, not 0.03 above solve mean 0.000; no task fell). No leap. v9 is not kept on this evidence.
- Prediction: wrong in its claim. Solves did leave clashes and the check acted on the list, but it did not remove all of them and no
  score rose from 0. Note: the metric is all-or-nothing at the gate, so this round cannot show partial progress (56 to 6, 59 to 4).
- Limits: n = 1 per task; in sample (both tasks shaped v8 and v9). Independent regrade by Friday pending.
Independent check by Friday (2026-12-15): regrade agrees on all four scores (mep-routing 0/0, 56 to 6 clashes; mep-offset 0/0, 59 to 4);
all four fail on clashes only, the connectivity gate passes. No leak; r10-run equals acd2d44. One fresh conversation per task, check
prompt 3 s after the work_solve snapshot. Pair by pair, selfcheck and the grader give identical sets on all four models (125 pairs).
Corrections:
- "selfcheck put the full list in the check prompt" is wrong: the list is cut at 40 pairs ("and 16 more", "and 19 more").
- mep-routing: all 6 pairs left were beyond the cut; the model found them anyway and kept them as acceptable without quoting the task.
- mep-offset: the 4 pairs left were at the top of the list; the fix did not clear them, the model's own script reported 0, and no
  second selfcheck ran after the check to show it. The check created no new pairs.
- The printed "depth in m" is the library's distance field, not always a depth (27.2, 19.85 appear).
Flag for the user (Friday): selfcheck.clashes matches the grader's clash design point by point (same element set, same
clash_intersection_many call, a box test for shared face planes). Friday cannot show the grader was read. Transcript search by Vision:
the call first appears in this project's transcript as a method name listed by dir() of the library tree inside the task image
(04:16 UTC), then in Vision's own code; the box test came after a unit test showed the miss (04:17). No earlier read of grader clash
code was found (inferred from the one transcript file; other sessions' memory not checked). The round 8 count 21 used for validation
came from Friday's grader run, so the validation itself used grader output. Pending the user's ruling.

### v9b: clash finder rewritten independently (2026-12-15, user's ruling on Friday's flag; no model run)

Ruling: the user chose "rewrite independently" over keeping v9 or dropping it.
New method (selfcheck.clashes): no library clash call. Points are spread over every triangle of each physical element's mesh (about
3 cm apart), moved 2 mm inward along the face normal, and tested for lying inside each other element whose extents overlap (ray parity,
numpy). A pair is listed with its point count and the points' centre. Element set: products with a representation, minus spatial,
feature, virtual, annotation, grid and port elements. The list is no longer cut at 40 (the line may hold 9000 characters), and the
wrong "depth in m" label is gone. Tests (agy-entry 18 passed): overlap, overlap in a shared face plane, a crossing with no corner
inside the other, touching, apart.
Counts on saved models (v9b / v9): mep-routing r6 0/0, r8 21/21, mep-offset r5 34/38, r9 64/65, r10 mep-routing solve 50/56,
check 5/6, r10 mep-offset solve 55/59, check 0/4. Runs take 0.3 to 3.9 s in the task image.
Known gap (measured on the r10 mep-offset check model): the 4 pairs v9 listed are branch trays whose end face lies on the main tray's
side face (shared face, no overlap). v9b counts touching as no clash, by design: end-to-end segment joints touch the same way, and
listing them would push the model to break runs apart. v9 (and, by Friday's pair comparison, the grader) counts those contacts. So
v9b will not show the model such a pair, and a submission can stay at 0 for it. This was found by comparing with Vision's own v9
output; no grader code was read.

### Round 11: v10 (fix stage after the check) with the v9b clash finder, on the two clash tasks (written and committed before the run, 2026-12-15 GMT+7, with the user's permission for one round)

Change (v10): round 10 showed one check leaves a few PROBLEMs (mep-routing 56 to 6, mep-offset 59 to 4) and the model's own script
said 0. So after the check, selfcheck.py runs again on the checked files; if it still prints a PROBLEM and at least 10 minutes are left,
one more turn in the same conversation (stage "fix") gives the model those findings and asks it to fix each one or quote the task
text that allows it. Generic: any PROBLEM line, not only clashes. Same in serve.py (the entry) and agy_solo.py (the dev runner);
agy_round grades the fix stage as its own column. Tests: agy-entry 19 passed (a new one: a PROBLEM left after the check gets one fix
turn; none left, no fix turn), repo 184 passed.
Clash finder: v9b (surface sampling, written independently after the user's ruling). Known gap: it does not list elements that only
touch face to face, which the grader counts (round 10 mep-offset check: 4 such pairs).
Tasks: data-hall-mep-routing and data-hall-mep-routing-offset again, chosen: the only locally graded tasks where the clash finder acts.
In sample. Hydrogen medium, both at once, 120 minutes at most each, one run each. Code: this commit.
Quota before: Gemini five-hour 83%, weekly 19%.
Keep rule (v10 against the same run's check): fix mean at least 0.03 above check mean, no task more than 0.02 below its check.
Also reported: fix against solve. A leap is +0.10.
Prediction (a guess): at least one task leaves fewer clashes after fix than after check; at most one task gets to zero clashes and
scores above 0 (touching pairs v9b does not show can keep it at 0); keep rule passes only if that happens.
Limits: n = 1 per task; in sample.

#### Round 11 result (run 2026-12-15 05:06 to 05:37 UTC; folder ple/runs/hydrogen-round-20261215-050623)

| task | solve | check | fix | pairs listed at check | pairs listed at fix | minutes |
|---|---|---|---|---|---|---|
| data-hall-mep-routing | 0.0 | 0.0 | no fix stage (counts 0.0) | 81 | none ("nothing found") | 25.2 |
| data-hall-mep-routing-offset | 0.0 | 0.0 | no fix stage (counts 0.0) | 16 | none ("nothing found") | 28.9 |
| mean | 0.0 | 0.0 | 0.0 | | | |

- Fix stage: did not run on either task. selfcheck, run again after the check, printed "nothing found", so by design no fix turn
  (no work_fix.tar.gz). The model's check summaries say it trimmed segments and moved doors so elements "touch face to face with
  0.0 mm overlap": exactly the category v9b does not list and the grader counts (round 10 known gap). Both runs exit 0, no error,
  no foreign tools.
- Wall time: both at once, 25.2 and 28.9 minutes of model time; round 31 minutes with grading.
- Quota after: Gemini five-hour 69% (was 83%), weekly 17% (was 19%).
- Keep rule: FAIL. Fix mean 0.0 is not 0.03 above check mean 0.0. Fix against solve: 0.0 vs 0.0. No leap.
- Prediction: wrong in its first part (no task left fewer clashes after a fix, because no fix ran); right that no task scored
  above 0 and that the keep rule passes only if that happens. Same scores as round 10 (all 0.0); new here: selfcheck lists 81
  and 16 pairs after solve (round 10: 56 and 59) and none after the check (round 10: 6 and 4).
- Reading: the fix stage cannot help while selfcheck and the grader disagree on touching faces; the selfcheck saying "nothing"
  is what stops it. Next step needs the user's ruling (not done: no change, no run).
- Limits: n = 1 per task; in sample; grading by the local grader only; Friday's independent regrade pending.
Independent check by Friday (2026-12-15): regrade agrees (all four 0.0); no leak; r11-run equals 8f16aab; one conversation per task
with two turns (solve, check), no fix turn.
Correction: "the grader still counts face contacts" is wrong for this round. After the check the grader counts 0 clashes on both tasks,
matching selfcheck's "nothing found". Both scores are 0 because of the connectivity gate (the cable tray network, and the busway on
mep-routing, judged not fed from the entry point), failing since solve. At solve, mep-routing selfcheck listed 81 pairs and the grader
counted 81; on mep-offset selfcheck missed 2 very shallow overlaps (chilled water header x tray), which the model fixed anyway.
So v9b plus the check cleared every clash on both tasks (measured); v10's fix stage was not exercised (no PROBLEM left).
Prediction "at most one task reaches zero clashes" was wrong: both did. Quota after: five-hour 68% per round.log.
Friday reports the connectivity cause to the user directly; it needs the user's decision. Not read by Vision.

## Round 12 (2026-12-15, v11: CHECK steps 6 and 7)

Why: round 11 cleared every clash, but both mep tasks score 0 at the connectivity gate. Vision's own diagnosis on the round 11
models (no grader files): each service is one touching network (gaps 0 mm); rows are covered 86-100%; the entry point in plan
matches E-101 (x 0, y 9900). Found instead: on mep-offset the tray is tagged `T-1` where the drawing says `CT-1`; on mep-routing
tray (under floor, -236 mm) and busway (overhead, +3023 mm) have no vertical piece to the shared riser entry; Pset names and classes
differ between the two runs. Which of these is the cause is not known (inferred, not proven). The user judged the grader is not at fault.
Change (generic, no task or grader content): CHECK step 6 matches every tag, id, name, class and field name to its source text,
character for character; step 7 measures every connects-to / reaches / within-distance requirement in 3D, elevation included.
Run: Hydrogen medium, data-hall-mep-routing and data-hall-mep-routing-offset, stages solve, check, fix. Quota before: Gemini five-hour
69%, weekly 17%.
Prediction (written before the run): at least one of the two tasks passes the connectivity gate after the check (score > 0).
Keep rule: keep v11 if the check mean is above the solve mean by 0.03 or more and no task drops; else revert steps 6-7.

### Round 12 results (written 2026-12-15 13:30 GMT+7, after the run)

Run folder: `ple/runs/hydrogen-round-20261215-060057`, pinned commit 190074a. Started 13:00, ended 13:28 GMT+7. Exit 0, no errors,
no foreign tools on either task.

| task | solve | check | fix | minutes | clashes solve → check | connectivity gate |
|---|---|---|---|---|---|---|
| data-hall-mep-routing | 0.0 | 0.0 | not run | 25.0 | 145 → 118 | passed (both stages) |
| data-hall-mep-routing-offset | 0.0 | 0.0 | not run | 23.2 | 30 → 6 | passed (both stages) |

- Measured: both tasks now pass the connectivity gate (no disconnected services, no unserved rows) and both fail the hard-clash
  gate (exec status ERR_CLASH) at solve and at check. Round 11 was the reverse: clashes cleared, connectivity failed.
- Measured: the check stage cut clashes (145 → 118, 30 → 6) but not to zero. The fix stage did not run: the selfcheck clash
  finder wrote "nothing found" for both tasks, so the stage had nothing to act on.
- Inferred: steps 6-7 (3D connects-to, exact tags) fixed connectivity, but the 3D vertical pieces they added now cross other
  elements, and the v9b clash finder does not see those clashes. Not proven; the finder's miss is the next thing to check.
- Quota after (measured, 13:30): Gemini five-hour 35% (from 69%), weekly 7% (from 17%).
- Prediction (score > 0 on at least one task after the check): **wrong**. The connectivity part held; the score did not.
- Keep rule (check mean ≥ solve mean + 0.03, no drop): **not met** (0.00 vs 0.00). By the rule, revert steps 6-7.
  Note against a blind revert (inferred): steps 6-7 are the only change seen to clear the connectivity gate on these tasks.
- Limits: n = 1 run per task, two tasks from one family; scores are a local preview, not the server grade.
Independent check by Friday (2026-12-15): regrade agrees (solve 0.0 / check 0.0 on both; clashes 145→118 and 30→6; all four
ERR_CLASH; connectivity passes at solve and check). No leak: no grader or test path touched; r12-run and agy-entry equal 190074a;
steps 6-7 are generic; one conversation per task, two turns, no fix turn.
Correction of two inferences above: (1) steps 6-7 did not make connectivity pass; it already passed at solve, and the steps are
only in CHECK, so the change from round 11 is run-to-run variance of the solve (n=1). (2) No vertical 3D piece crosses another
element. All 118 and 6 pairs left after the check are face contacts with no overlap (floor slab x wall, notched slab x column,
CRAH x wall, raised floor x wall); at solve selfcheck listed every real overlap (51/51, 24/24) and the check cleared them all,
so no service pair is left. selfcheck's "nothing found" is the v9b known gap (it does not list touching faces).
The keep rule's FAIL is right by its numbers, but this round does not measure steps 6-7.

## pleh v-next: agy-entry's lever ported to pleh (2026-12-15, no model run)

Why: Gemini quota is nearly gone (weekly 7%); the user moves dev back to pleh with DeepSeek V4.1 Flash via OpenCode Go.
Every gain of rounds 9-12 lives in agy-entry only. Ported, generic, no task or grader content:
- The harness copies `agy-entry/selfcheck.py` (one copy for both entries), the task text and a start marker into the
  task container, runs it before each audit and gives its output to the verifier. Each PROBLEM line fails the audit,
  counts one in the round's rank and goes to the fixer as "File check: ...".
- verify.md: names, tags, classes and field names must match their source character for character; connects-to /
  reaches / within-distance requirements are measured in 3D, elevation included (agy CHECK steps 6-7).
Checked without a model: 185 tests pass; the new flow test fails when the PROBLEM lines are not passed on. The OpenCode
Go proxy answers and lists deepseek-v4.1-flash. Known gap kept: selfcheck does not list faces that only touch (round 12).

## Round 13 plan: A/B, pleh against one conversation (written 2026-12-15 06:50 UTC, before any run)

Question: does pleh's team of phases (orient, build, verifier, fix rounds) beat one model working alone? DeepSeek runs
never stopped early: every audit failed and each run used its full 2 h, at about 0.27 mean over four harness changes.
- Model for both: `deepseek-v4.1-flash` through OpenCode Go, now the 1214 release (older pleh runs used the earlier one, so
  they are not the control). Tasks: heat-rejection-life-cycle-cost and seismic-diaphragm-shear (both have DeepSeek solo
  and pleh scores). $2 and 2 h per task, one round of two tasks at a time, after 10:00 UTC (no 2x price).
- A: pleh at this commit, as is. B: the same code with `PLEH_MODE=solo` (`DEV_ENV="PLEH_MODE=solo" scripts/dev3.sh`):
  agy-entry's RULES, then CHECK with selfcheck's findings, then FIX while a PROBLEM is left, all in one conversation,
  with pleh's model loop, tools and budget. Only the flow differs.
- Prediction (inferred from +0.03 pleh over solo in the old runs): B mean ≥ A mean − 0.03.
- Decision rule, fixed now: B mean ≥ A mean → the phases are the bottleneck; B becomes the base for DeepSeek work.
  B mean < A mean − 0.05 → the phases add value; keep A. In between: no conclusion at n = 1.
- Limits: n = 1 per task and arm; a local preview grade; two tasks only.

## Round 13 results (2026-12-15, pinned 7a3ce83, deepseek-v4.1-flash)

| arm | task | score | cost | minutes | round |
|---|---|---|---|---|---|
| B solo | heat-rejection-life-cycle-cost | 0.371 | $0.37 | 57 | pleh-20261215-100100 |
| B solo | seismic-diaphragm-shear | 0.259 | $0.31 | 50 | pleh-20261215-100100 |
| B solo | **mean** | **0.315** | $0.68 | 107 | |
| A pleh | heat-rejection-life-cycle-cost | 0.357 | $0.82 | 114 | pleh-20261215-105954 |
| A pleh | seismic-diaphragm-shear | 0.269 | $0.79 | 113 | pleh-20261215-105954 |
| A pleh | **mean** | **0.313** | $1.61 | 227 | |

- Measured: both arms scored on both tasks; no run hit the $2 or 2 h cap. B mean 0.315, A mean 0.313 (B − A = +0.002).
  B used 42% of A's cost and 47% of its time. Per task the arms split: B ahead on heat (+0.014), A ahead on seismic (+0.010).
- Measured: the runner's evidence step failed (pinned-commit bug fixed in PR #53); rerun with current evidence.py,
  both rounds pushed to origin/evidence.
- Rule: B mean ≥ A mean → **met**. By the rule the phases are the bottleneck and B (solo) becomes the base for DeepSeek work.
- Prediction (B mean ≥ A mean − 0.03): **right**.
- Inferred: the gap (0.002) is far inside run-to-run noise at n = 1, so the honest read is "phases add nothing measurable at
  2.4x the cost", not "solo is better". The cost and time saving is the real argument for B.
- Limits: n = 1 per task and arm; two tasks; local preview grade, not the server grade. Independent regrade by Friday pending.

### Round 13: Friday's independent check (2026-12-15)
- All 4 scores reproduce with each task's own grader, offline. Submission hashes match the manifest. Both graders are deterministic code.
- Same commit (7a3ce83) and model in both arms. Only `PLEH_MODE: solo` differs. The plan was committed (06:49 UTC) before the runs (10:02 and 11:00 UTC).
- No leaks: no grader or test paths in any trajectory, and egress went only to the model server.
- All 4 submissions failed the HARD gate. Every score is only the 0.4·p term, so this round cannot compare design quality between the arms.
- Reading: the rule is met by its letter (0.315 ≥ 0.313), but "phases are the bottleneck" is not supported at +0.002, n=1. B is the base on cost (42%) and time (47%), not on score. Arm A came close to the time cap (114 and 113 of 120 min).
- Next lever: the HARD gate. It holds back the 0.6 term on every trial.

## Round 14 plan: solo + improve stage (written before the run, 2026-12-15)
- **Why:** all 4 round 13 submissions failed the HARD gate, the same way in both arms. Heat misses only the objective family (net savings near the best known design). Seismic misses an input count, margins at the limit (0.1 % and 0.75 % over), a geometric limit and register rows. Solo also stopped at 48–53 of 120 minutes.
- **Change (generic, no task or grader content):** a new `improve` stage between check and fix, used only with ≥ 40 min left. It asks for a margin table of every limit (≥ 2 % where the task leaves the choice), a recount of every input quantity from the source files, and at least three alternative designs when the task states an objective, keeping the best. RULES gains the same two lines. Selfcheck is unchanged: Friday's round 6 check showed that splitting register rows alone does not move seismic.
- **Run:** PLEH_MODE=solo, deepseek-v4.1-flash (OpenCode Go), heat-rejection-life-cycle-cost and seismic-diaphragm-shear, $2 and 2 h per task, n=1.
- **Baseline:** round 13 arm B, mean 0.315 (0.371 / 0.259).
- **Prediction:** mean 0.33–0.45. Heat has the better chance of passing HARD.
- **Rule:** keep the stage if any task passes the HARD gate or the mean is ≥ 0.36. Revert it if the mean is < 0.30. In between: no conclusion at n=1.
- **Caveat:** both tasks have been used for development many times, so a gain here can be overfitting. A keep must be confirmed on two tasks not used before.

## Round 14 results (2026-12-15, pinned a986d01, deepseek-v4.1-flash, solo + improve)

| task | score | r13 B | Δ | HARD | cost | minutes | round |
|---|---|---|---|---|---|---|---|
| heat-rejection-life-cycle-cost | 0.329 | 0.371 | −0.042 | fail (package_ok=False) | $0.32 | 56 | pleh-20261215-140109 |
| seismic-diaphragm-shear | 0.259 | 0.259 | 0.000 | fail (hard_feasible_all=False) | $0.30 | 57 | pleh-20261215-140109 |
| **mean** | **0.294** | **0.315** | **−0.021** | 0 / 2 | $0.62 | | |

- Measured stages (phase_start, minutes from start): heat solve 0 → check 44.8 → improve 50.5 → end 56.1;
  seismic solve 0 → check 46.9 → improve 52.0 → end 57.3. No fix stage. The improve stage ran 5–6 min and ~20 calls,
  then the run ended with ~69 min unused on both tasks.
- Measured: both scores are only the 0.4·p term again. Heat p fell 0.928 → 0.821; seismic p unchanged (0.647, mean_h 0.714, O' 0.706).
- Measured: evidence pushed to origin/evidence by the runner.
- Rule: mean 0.294 < 0.30 and no HARD pass → **revert the improve stage**.
- Prediction (mean 0.33–0.45): **wrong**.
- Inferred: the stage did not use the time it was meant to use: the model closed it in ~5 min instead of working the margin table,
  recount and alternatives. The heat drop (−0.042) is inside n=1 noise, so the read is "no gain", not "harmful".
  The early stop is a model/turn-ending behaviour, not a stage-content problem.
- Limits: n = 1, two tasks used many times for development, local preview grade. Independent regrade by Friday pending.

### Round 14: Friday's independent check (2026-12-15)
- Both scores reproduce offline (heat 0.328571, seismic 0.258824). No leaks. Code-as-run equals a986d01; the plan was committed before the start.
- Graded per stage from the live snapshots: heat was 0.329 at the end of solve and did not move in improve. Seismic was 0.259 at every snapshot; improve edited only the register and design basis, never the design.
- The heat drop against round 13 B happened in solve (0.350 there, lifted to 0.371 by its check). Here the check added nothing.
- Cause of the heat p drop: one more hard limit per plant fails on an independent recompute while the deliverable's own calculation passes it. A margin table built on the model's own method cannot catch that (same lesson as rounds 7–8).
- Corrections to the results above: the model did run the margin table, recount and alternatives, only briefly. The early end is the flow, not the model: selfcheck found 0 PROBLEM before fix, so no fix stage ran and solo() ended. Unused time was about 64 and 63 min.
- Verdict: revert by the rule (0.294 < 0.30). The stage changed neither score, so it is neither shown harmful nor useful. The 2 RULES lines act from solve on and cannot be told apart from noise at n=1.

## Round 15 plan (2026-12-15, written before the run)
- **Change:** solo gets an audit stage after the check: a new conversation (system prompt only, no solve or check history)
  told that someone else did the task in task.md, to recompute every mandatory limit and required result from the inputs
  with its own script before it opens the earlier scripts, to fix failing or thin limits, and to score two alternatives
  where the task has an objective. Runs only with ≥ 2400 s left. Fix follows in the audit conversation if a PROBLEM is left.
  The improve stage and its two RULES lines are gone (PR #55).
- **Why:** rounds 7–8 and 14 show the HARD failures are limits the model's own calculation passes and an independent
  recompute fails. The check runs in the solve conversation and repeats its method. About 63 min per task went unused.
- **Same:** deepseek-v4.1-flash, heat-rejection-life-cycle-cost + seismic-diaphragm-shear, $2 and 2 h per task.
- **Measure:** grade the live snapshot at the start of the audit and the final submission of the same run, per task.
  This removes solve noise from the read.
- **Rule:** keep if the audit raises at least one task's score over its own pre-audit snapshot and lowers none, or any task
  passes the HARD gate. Revert if it lowers any task, or changes neither.
- **Prediction:** the audit finds at least one limit the deliverable gets wrong on heat; heat rises ≥ 0.03 over pre-audit.
- **Caveat:** two much-used tasks. A keep must be confirmed on two unused tasks.

## Round 15 results (2026-12-15, pinned bfb3f85, deepseek-v4.1-flash, solo + audit)

| task | score | r13 B | r14 | Δ vs r13 B | HARD | cost | minutes | round |
|---|---|---|---|---|---|---|---|---|
| heat-rejection-life-cycle-cost | 0.329 | 0.371 | 0.329 | −0.042 | fail (package_ok=False) | $0.42 | 87 | pleh-20261215-160347 |
| seismic-diaphragm-shear | 0.291 | 0.259 | 0.259 | +0.032 | fail (hard_feasible_all=False) | $0.41 | 82 | pleh-20261215-160347 |
| **mean** | **0.310** | **0.315** | **0.294** | **−0.005** | 0 / 2 | $0.84 | | |

- Measured stages (phase_start, minutes from start): heat solve 0 → check 45.0 → audit 51.1 → fix 82.1 → end 86.6;
  seismic solve 0 → check 52.2 → audit 63.9 → end 81.9 (no fix stage). The audit ran 31 min (93 calls) on heat
  and 18 min (66 calls) on seismic; unused time was about 33 and 38 min.
- Measured: both scores are only the 0.4·p term again. Heat p 0.821 (same as r14; h=0.867 on both plants, so each
  still fails some mandatory limits; corrected by Friday). Seismic p rose 0.647 → 0.727 (mean_h 0.755, O' 0.718); hard_feasible_all still False.
- Measured: evidence pushed to origin/evidence by the runner. Live snapshots: heat 005-solve, 050-check, 055-audit,
  085-fix; seismic 005-solve, 053-check, 065-audit.
- Rule: **pending** the per-stage grade. The rule compares the live snapshot at the start of the audit
  (heat 055-audit, seismic 065-audit) with the final submission of the same run; not graded yet.
- Prediction (audit finds a wrong limit on heat, heat +0.03 over pre-audit): heat final 0.329 equals the r14 and
  end-of-solve level of earlier rounds, so **likely wrong** (inferred), to be confirmed by the per-stage grade.
- Inferred: the audit used far more of the time than the improve stage (31 / 18 min vs 5–6), but the flow still ends
  with about 33–38 min left (no PROBLEM before fix), as Friday notes. The seismic gain over r13 B / r14 is the first move on that task in several rounds, but it can come from solve
  noise until the pre-audit snapshot is graded.
- Limits: n = 1, two tasks used many times for development, local preview grade. Independent regrade by Friday pending.

### Round 15: Friday's independent check (2026-12-15)
- Regrade (offline, real grader, --network none): heat 0.328571, seismic 0.290756; hashes match the manifest.
- Code-as-run = git archive bfb3f85 except submission.yaml env; vs r13 B (7a3ce83) the runtime adds only the audit stage
  (RULES/CHECK/FIX unchanged). Plan in d603a58, reflog 16:03:13 UTC, before the run (16:03:47). No leaks; egress only
  to the model server (251 / 230 calls).
- Per stage (live snapshots, file mtimes checked against phase_start): heat end of solve 0.314, pre-audit 0.314,
  final 0.329 (+0.014); seismic end of solve 0.279, pre-audit 0.291, final 0.291 (0). 055-audit / 065-audit hold the
  end-of-check state despite their labels.
- Rule (by its letter): keep. Prediction (heat ≥ +0.03): wrong. n = 1; +0.014 is below the solve-to-solve spread of the
  same solve code (heat end of solve 0.350 in r13 B vs 0.314 here).
- Heat: the audit rebuilt the design; it turned three failing mandatory checks into passes and one passing mandatory
  limit into a fail. Fix edited only the register text; no end-of-audit snapshot, so audit and fix are not fully separable.
- Seismic: the audit changed four files and no graded measure except the register row count; the gain over r14 is solve
  (+0.020) and check (+0.012).
- Corrections: in the heat note plants=(pid, P, p, h, O) the second field is P, not h; h is 0.867 on both plants.
  The 33 / 38 min left are the flow ending (no PROBLEM before fix on seismic; one register PROBLEM on heat), not an
  early stop.
- Advice: keep provisionally; confirm on two unused tasks before counting it as a gain.

## Round 16 plan: audit on two unused tasks (2026-12-16, written before the run)
- **Why:** round 15 kept the audit stage by the letter of its rule (heat +0.014, seismic 0) but the gain is below
  solve noise and both tasks were used many times. This is the confirmation round the round 15 caveat asked for.
- **Tasks:** frame-extension-method + mv-conveyance-study: the first two of the four clean tasks of agy-round 2, in that
  round's fixed hash order. Neither shaped solo or the audit stage. Chosen by that order, not by score.
- **Code:** pinned bfb3f85 (same as round 15), PLEH_MODE=solo, deepseek-v4.1-flash, $2 and 2 h per task.
- **Measure:** grade the live snapshot at the start of the audit stage (end of check) and the final submission, per task.
- **Rule:** confirm the audit if it raises at least one task over its own pre-audit snapshot and lowers none.
  Revert it if it lowers either task. If neither moves, or the audit stage does not run, no confirmation: revert.
- **Prediction:** audit raises one of the two by ≥ 0.01 and lowers none.

## Round 16 results (2026-12-16, pinned bfb3f85, deepseek-v4.1-flash, solo + audit, two unused tasks)

| task | score | agy-r2 Hydrogen (context only) | HARD | cost | minutes | round |
|---|---|---|---|---|---|---|
| frame-extension-method | 0.000 (grader failed, no measurement) | 0.3424 | fail (frac_gated=0.129) | $0.28 | 71 | pleh-20261216-001532 |
| mv-conveyance-study | 0.317 | 0.3103 | fail (hard_pass_rate=0.2) | $0.49 | 68 | pleh-20261216-001532 |
| **mean** | **0.158** | 0.326 | 0 / 2 | $0.77 | | |

Runner rows (copied from r15-run/EXPERIMENTS.md):

| r16-audit-unused | frame-extension-method | 0.000 | $0.28 | 71 min | grader failed: PAPER SCORE FAILED: grade.json holds no numeric reward |
| r16-audit-unused | mv-conveyance-study | 0.317 | $0.49 | 68 min | ok |
| r16-audit-unused | **mean** | **0.158** | $0.77 | | pleh-20261216-001532 |

- No earlier deepseek score on these tasks. The Hydrogen column is another model (agy-round 2 review), not a baseline.
- Measured: run 00:15:32 → 01:27:56 UTC, exit 0. Evidence pushed to origin/evidence by the runner.
- Measured: frame-extension-method has **no measurement**. The task's grader wrote grade.json with reward 0.2906
  (combined_score; mean_p 0.954, frac_gated 0.129, 31 items; F06 scaffold capacity 0.548 and F07 platform width
  0.129 fail), but tests/paper_score.py stopped with "grade.json holds no numeric reward", no reward file was written,
  Harbor raised RewardFileNotFoundError, and the kit's second try failed the same way. 0.2906 is the grader's own
  number, not the paper score; the paper score is not known. Cause not found (file modes match the task that graded).
- Measured: mv-conveyance-study paper score 0.317 ("0.4 p + 0.6 [h=1] O'"; grader_reward 0.136), mean_p 0.821,
  mean h 0.825, hard_pass_rate 0.2, register forfeit on 5/5 circuits. Failing families include H03 depth/encasement
  (0.2), H07 structures (0.8), S02 labor hours (0.0), S16 find_acf (0.0).
- Measured stages (phase_start, minutes from start): frame solve 0 → check 52.1 → audit 58.7 → end 71.2 (no fix
  stage); mv solve 0 → check 35.2 → audit 46.0 → fix 63.6 → end 67.6. The audit stage ran on both: 12.5 min
  (53 calls) on frame, 17.6 min (90 calls) on mv. Calls: frame 162, mv 285.
- Live snapshots: frame 002-solve, 054-check, 060-audit; mv 004-solve, 040-check, 050-audit, 065-fix.
- Rule: **pending** the per-stage grade (live snapshot at the start of the audit, frame 060-audit and mv 050-audit,
  vs the final submission). frame needs an offline regrade first, since the run has no paper score for it.
- Prediction (audit raises one task ≥ 0.01 and lowers none): not checkable until the per-stage grade.
- Inferred: both runs ended with about 50 min unused, as in round 15 (the flow ends, not the cap).
- Limits: n = 1, local preview grade, one grader failure. Independent check by Friday pending.

### Friday's round 16 check (2026-12-16)
- Regrade (real grader, --network none, copies): frame-extension-method paper score 0.4325 (grader reward 0.2906),
  mv-conveyance-study 0.3166 (matches 0.316643, manifest blob 53044334). Both fail the hard gate.
- Pre-audit snapshots are valid: frame 060-audit newest file 01:13:45 < audit start 01:14:41 UTC; mv 050-audit
  01:01:40 < 01:01:59 UTC.
- Audit effect: frame 0.4325 -> 0.4325 (final zip byte-identical to 060-audit; no PROBLEM, no fix);
  mv 0.3166 -> 0.3166 (audit and fix re-zipped; only the register row count changed). Rule: neither moves -> REVERT.
  Prediction (>= +0.01 on one task): wrong. Rounds 15+16: audit +0.014 / 0 / 0 / 0 over 4 tasks, n = 1 each.
- Frame grader failure cause: ple/runs carries a default ACL (other::---, group::---), inherited by the bind-mounted
  /logs/verifier. Frame's test.sh runs `paper_score.py score` as user `grader` (runuser), which cannot read the
  root-written grade.json; build_trial swallows the OSError and reports "grade.json holds no numeric reward".
  mv (and r15's tasks) run paper_score as root, so they are unaffected. Reproduced with the same default ACL:
  identical message and an 85065-byte grade.json. Any task whose test.sh uses runuser will fail the same way there.
- No leak: egress only to the model server; no grader paths in logs; agent's verify.py is its own.
- Code-as-run = git archive bfb3f85 except submission.yaml env; plan 64d2287 committed 00:14:41 UTC, before the
  run (00:15:32). Costs $0.278 / $0.491 (audit $0.067 / $0.112).
- Verdict (Vision, applying the pre-registered rule): **REVERT** the audit stage. Code returns to e1a9734
  (solo = solve -> check -> fix). Rounds 15+16 give +0.014 / 0 / 0 / 0, below solve noise.
- Corrected round 16 table: frame-extension-method 0.4325 (offline regrade; the run's 0.000 was a local grader
  permission failure, not the agent), mv-conveyance-study 0.3166, mean 0.374. HARD 0/2.
- Open (infra, not the agent): runs graded under ple/runs inherit a default ACL that hides grade.json from a
  test.sh that drops to user `grader`. Local dev scores for such tasks read 0 until the run folder's ACL is fixed.
- Fixed 2026-12-16: ple/runs default ACL now gives other r-x (the folder itself stays closed). Checked in a container: a root-written grade.json under a new subfolder is readable by a runuser'd `grader`.

## Round 17 plan: repeat of round 16 tasks on the reverted code (2026-12-16, written before the run)
- Code: efa3c8d (solo = solve -> check -> fix, audit reverted). deepseek-v4.1-flash, PLEH_MODE=solo, $2 / 2 h per task.
- Tasks: frame-extension-method + mv-conveyance-study, the same pair as round 16. The other two unused clean tasks
  (division-26-specifications, roof-deck-design) stay unused for confirming a later HARD-targeted change.
- Purpose: (1) run-to-run spread of the same code on the same tasks; (2) live check of the ple/runs ACL fix on a
  task whose test.sh grades as user `grader`. No keep/revert decision rides on this round.
- Reference (round 16 pre-audit, same flow up to check): frame 0.4325, mv 0.3109 (040-check) / 0.3166 final.
- Prediction: frame gets a paper score with no grader failure; each task lands within ±0.05 of its round 16 score;
  HARD 0/2.

## Round 17 results (2026-12-16, pinned d4e297a = code efa3c8d, deepseek-v4.1-flash, solo, repeat of round 16 tasks)

| task | score | round 16 (Friday's regrade) | delta | HARD | cost | minutes | round |
|---|---|---|---|---|---|---|---|
| frame-extension-method | 0.4233 | 0.4325 (pre-audit = final) | -0.009 | fail | $0.17 | 73 | pleh-20261216-020230 |
| mv-conveyance-study | 0.3525 | 0.3109 at 040-check / 0.3166 final | +0.042 / +0.036 | fail | $0.32 | 52 | pleh-20261216-020230 |
| **mean** | **0.388** | 0.374 (final) | +0.014 | 0 / 2 | $0.49 | | |

Runner rows (copied from r17-run/EXPERIMENTS.md):

| r17-repeat-reverted | frame-extension-method | 0.423 | $0.17 | 73 min | ok |
| r17-repeat-reverted | mv-conveyance-study | 0.352 | $0.32 | 52 min | ok; reply_cut |
| r17-repeat-reverted | **mean** | **0.388** | $0.49 | | pleh-20261216-020230 |

- Measured: run 02:02:30 → 03:17:08 UTC, exit 0. Evidence pushed to origin/evidence by the runner.
- Measured: frame-extension-method got a paper score (reward file written, no grader failure). The ple/runs ACL fix
  works live for a task whose test.sh grades as user `grader`.
- Measured stages (phase_start, minutes from start): frame solve 0 → check 67.8 → end 72.7; mv solve 0 → check 41.5
  → end 51.8. No fix stage ran on either task (check ended "done" with no fix). Calls: frame 119, mv 157.
  mv logged one reply_cut symptom.
- Measured: minutes left unused of the 2 h cap: frame 47.3, mv 68.2. The flow ends, not the cap.
- Live snapshots: frame 003-solve only; mv 005-solve, 043-check.
- Prediction check: frame scored with no grader failure: **right**. Each task within ±0.05 of round 16: **right**
  (frame -0.009; mv +0.042 vs 040-check, +0.036 vs final). HARD 0/2: **right**.
- Inferred: run-to-run spread on these two tasks is up to about 0.04 per task at n = 2, so a change needs to move a
  task by more than that to be told apart from noise.
- Limits: n = 2 per task (rounds 16 + 17), local preview grade. Independent check by Friday pending.

### Friday's round 17 check (2026-12-16)
- Regrade (real grader, --network none, copies; same tests hashes as round 16): frame-extension-method 0.4233,
  mv-conveyance-study 0.35249. Both match the run and the manifest blobs (0ef91d92 / 69e7e3e0). HARD 0/2 confirmed.
- ACL fix works live: ple/runs default:other::r-x, grade.json -rw-r--r--, frame's grader (still runuser) wrote its reward.
- Check-stage effect: mv 043-check (zip 02:44:30 < check start 02:45:21 UTC) 0.3525 -> final 0.3525 (check re-zipped
  at 02:53:52, no score change). frame: not measurable (only a 003-solve snapshot, no zip yet). The live feed for
  both tasks stopped at 02:58:48 while frame ran to 03:16:33; events.jsonl has the full run.
- Round 16 comparison: e1a9734..bfb3f85 only adds the audit stage and its time reserve; solve/check prompts and flow are
  identical and neither run hit the cap, so round 16 pre-audit is comparable. Use mv 0.3166 (end of check), not 0.3109
  (040 was mid-check): frame -0.009, mv +0.036, mean 0.374 -> 0.388. n = 2 per task.
- Prediction: all three parts right. Stages, calls, costs, unused minutes and snapshot list: right.
- "Spread up to about 0.04 per task": not enough evidence. Two runs give one difference per task; 0.04 is the smallest
  spread seen, not a bound. Treat < ~0.05 on one task as noise unless repeated.
- No leak: egress only to the model server (119 / 157 calls, none denied); no grader paths in trajectories or logs;
  mv's verify.py is the agent's own under /tmp/harness/build.
- Code-as-run = git archive d4e297a except 3 submission.yaml env lines; efa3c8d..d4e297a and e1a9734..efa3c8d touch only
  EXPERIMENTS.md. Plan d4e297a committed 02:02:15 UTC, before the run (02:02:30); run_meta dirty false.

## Round 18 plan: limit ledger (2026-12-16, written before the run)
- Change: PR "solo: a limit ledger the check writes and selfcheck reads" (branch limits-ledger, 7011662). Diagnosis came
  from round 17 frame's grade (diagnosis only; no task or grader text in the harness).
- Tasks: frame-extension-method + mv-conveyance-study, the pair with two runs each on the same flow without the ledger
  (frame 0.4325 / 0.4233, mv 0.3166 / 0.3525). frame informed the diagnosis, so a gain there is weaker evidence; the
  unused pair (division-26-specifications, roof-deck-design) is kept for confirmation.
- Rule: KEEP if at least one task passes the HARD gate and no task falls below its lower baseline minus 0.05, or if
  both tasks beat their higher baseline by at least 0.05. REVERT if any task falls below its lower baseline minus 0.05,
  or the ledger is never written. Otherwise INCONCLUSIVE: confirm on the unused pair before keeping.
- Prediction: the ledger is written on both tasks; frame's ledger flags at least one FAIL that the fix stage changes;
  at least one task passes HARD.

## Round 18 results (2026-12-16, pinned c2b35e3, deepseek-v4.1-flash, solo + limit ledger)

| task | score | baselines (r16 / r17) | delta vs higher / lower | HARD | cost | minutes | round |
|---|---|---|---|---|---|---|---|
| frame-extension-method | 0.5949 | 0.4325 / 0.4233 | +0.162 / +0.172 | fail | $0.21 | 79 | pleh-20261216-040157 |
| mv-conveyance-study | 0.3018 | 0.3166 / 0.3525 | -0.051 / -0.015 | fail | $0.32 | 53 | pleh-20261216-040157 |
| **mean** | **0.448** | 0.374 / 0.388 | +0.060 vs r17 | 0 / 2 | $0.53 | | |

Runner rows (copied from r18-run/EXPERIMENTS.md):

| r18-limit-ledger | frame-extension-method | 0.595 | $0.21 | 79 min | ok |
| r18-limit-ledger | mv-conveyance-study | 0.302 | $0.32 | 53 min | ok |
| r18-limit-ledger | **mean** | **0.448** | $0.53 | | pleh-20261216-040157 |

- Measured: run 04:01:57 → 05:23:04 UTC, exit 0. run_meta: git c2b35e3, dirty false. Evidence pushed to origin/evidence
  by the runner.
- Measured: both tasks fail the HARD gate. frame's score is above 0.4, so part of the gated term was earned, but the
  task as a whole is not fully compliant (same reading as round 17).
- Measured stages (phase_start, minutes from start): frame solve 0 → check 53.7 → fix 73.4 → end 79.2; mv solve 0 →
  check 36.4 → end 53.2 (no fix stage). Calls: frame 122, mv 160. No symptoms logged.
- Measured: minutes left unused of the 2 h cap: frame 40.8, mv 66.8.
- Measured ledger: written on both tasks. frame: the check wrote 48, then 49 lines with 0 FAIL (the agent's own count);
  before the fix stage selfcheck reported "175 of 175 register limits have no ledger line" (its lines were keyed by
  the agent's own clause labels). The fix stage rewrote the ledger to one line per register limit (230 lines, 0 not
  met). mv: the check reported no ledger, then the agent wrote 40-45 lines and later filled 65 register clauses it had
  no line for with a stock "delivered value equals the registered value ... PASS" line (109 lines: 108 PASS, 1 N/A),
  all inside the check stage, so the fix stage did not run.
- Inferred: the ledger can be satisfied by filler lines that compute nothing (mv's 65 stock PASS lines; frame's fix
  maps register clauses onto its 49 computed checks, coverage of the rest unverified). The ledger is written but not
  fully honest; Friday to check.
- Live snapshots: frame 005-solve, 055-check (mid-check, about 18 min before the fix stage); mv 005-solve, 038-check.
- Prediction check: ledger written on both tasks: **right**. frame's ledger flags at least one FAIL that the fix
  changes: **wrong** (0 FAIL lines; the fix stage was driven by register limits with no line). At least one task
  passes HARD: **wrong** (0 / 2).
- Rule (provisional, pending Friday): KEEP needs a HARD pass or both tasks ≥ higher baseline + 0.05; mv is -0.051 vs
  its higher baseline, no HARD pass, so no KEEP. REVERT needs a task below lower baseline - 0.05 (mv floor 0.2666,
  frame 0.3733) or no ledger; neither holds. → **INCONCLUSIVE**: confirm on the unused pair
  (division-26-specifications, roof-deck-design) before keeping.
- Inferred: frame's +0.16 is well beyond the ~0.05 noise seen in rounds 16/17, but frame informed the diagnosis, so
  it is weaker evidence; mv moved within noise.
- Limits: n = 1 per task on this code, local preview grade. Independent check by Friday pending.

### Friday's round 18 check (2026-12-16)
- Regrade (real grader, --network none, copies; same tests hashes as rounds 16/17): frame-extension-method 0.5949,
  mv-conveyance-study 0.301826; both match the run and the manifest blobs (2469bbc7 / ef03d47a). HARD 0/2. (measured)
- Snapshots: frame 055-check is NOT mid-check: newest file and zip 04:56:06 < check start 04:57:00 UTC, so it is the
  end of solve. frame 0.369 -> final 0.5949 (+0.226, check and fix together; no snapshot between them).
  mv 038-check is 1m49s into the check (zip re-written 04:41:29 > check start 04:39:40): 0.2962 -> 0.3018. (measured)
- Ledger, mv (measured, trajectory step 166): about 44 computed lines, then a footer relabels lines onto register clauses
  and adds 65 lines "delivered value equals the registered value, n/a, PASS" that compute nothing; 109 lines, 108 PASS.
  selfcheck saw no PROBLEM, so no fix stage ran.
- Ledger, frame (measured): the check's ledger was computed (48 -> 49 lines, 0 FAIL). The fix rebuilt it as one line per
  register clause (175, 0 not met), reusing the 49 checks where a clause matched; the branch for the other clauses is
  cut off in the logs ("[1519 more characters]") and limits.csv is not kept as evidence: not enough evidence on whether
  those lines compute anything. The fix loaded selfcheck.py via importlib to match its parser, and filled numbers into
  47 register rows plus 26 new rows.
- Rule: no HARD pass and mv < 0.3525 + 0.05 -> no KEEP; mv 0.3018 > 0.2666 and frame > 0.3733, ledger written -> no
  REVERT. INCONCLUSIVE: right. The "ledger never written" clause does not catch a ledger of filler lines.
- Prediction checks: right as written. Stages, calls, costs, unused minutes: right.
- Risk: the change was diagnosed from round 17 frame's grade and frame's gain sits in the same error type, so frame is
  weak evidence; only the unused pair can confirm (estimate about $0.5, about 1.5 h; user to approve).
- No leak: egress only to the model server (122 / 160 calls, none denied); no grader or test paths in logs; no task
  names or task terms in agy-entry/ or pleh/.
- Code-as-run = git archive c2b35e3 except 3 submission.yaml env lines; plan 14aeee1 committed 03:50:00 UTC (parent of
  the merge), before the 04:01:57 start; run_meta dirty false.
- Verdict: INCONCLUSIVE (confirmed by Friday). Next: confirm on division-26-specifications + roof-deck-design, pending user approval. Note for the next change: a ledger can pass with filler lines; the honesty of its lines is not checked yet.

## Round 19 plan: confirm the limit ledger on the unused pair (2026-12-16, written before the run)
- Code: c2b35e3 unchanged (same as round 18). Tasks: division-26-specifications + roof-deck-design, never run on deepseek
  and never used to shape the ledger. No deepseek baseline exists on this pair; the old Hydrogen scores (0.22-0.29) are a
  different model and are context only.
- Rule: KEEP the ledger if at least one task passes the HARD gate (deepseek is 0/6 on HARD so far, all on the old flow).
  If neither passes, the ledger is not confirmed: a baseline run of the round 17 code (d4e297a) on this pair is needed
  before deciding, and that needs user approval. REVERT if the ledger is never written on either task.
- Prediction: the ledger is written on both tasks; at least one task has register limits with no ledger line before
  filler, so the fix stage runs on at least one task; HARD passes on at most one task.
- Round 19 first attempt (pleh-20261216-055947) was interrupted at 06:43:48 UTC with no submission: the OpenBot service
  restarted, and systemd (KillMode=control-group) stops every process in its cgroup, the run and the model proxy
  included. Not scored. Rerun the same plan unchanged. This is also the likely cause of the earlier proxy deaths.

## Round 19 results (2026-12-16, pinned c2b35e3, deepseek-v4.1-flash, solo + limit ledger, unused pair)

| task | score | baseline | HARD | cost | minutes | round |
|---|---|---|---|---|---|---|
| division-26-specifications | 0.2004 | none on deepseek | fail | $0.38 | 46 | pleh-20261216-112327 |
| roof-deck-design | 0.3357 | none on deepseek | fail | $0.30 | 47 | pleh-20261216-112327 |
| **mean** | **0.268** | | 0 / 2 | $0.68 | | |

Runner rows (copied from r18-run/EXPERIMENTS.md):

| r19-ledger-confirm | division-26-specifications | 0.200 | $0.38 | 46 min | ok |
| r19-ledger-confirm | roof-deck-design | 0.336 | $0.30 | 47 min | ok; reply_cut |
| r19-ledger-confirm | **mean** | **0.268** | $0.68 | | pleh-20261216-112327 |

- Measured: run 11:23:27 → 12:11:07 UTC, exit 0. run_meta: git c2b35e3, dirty false. Evidence pushed to origin/evidence
  by the runner. The interrupted first attempt (pleh-20261216-055947) is not scored.
- Measured: both tasks fail the HARD gate (grader metrics: hard pass rate 0 on both). Both scores are below 0.4, so
  none of the gated term was earned.
- Measured stages (phase_start, minutes from start): division-26 solve 0 → check 31.6 → fix 40.0 → end 45.6;
  roof-deck solve 0 → check 40.2 → fix 43.7 → end 46.9. The fix stage ran on both tasks. Calls: division-26 231
  (160 / 36 / 35), roof-deck 117 (90 / 11 / 16). Symptoms: roof-deck 1 reply_cut (32000 output tokens, in solve).
- Measured: minutes left unused of the 2 h cap: division-26 74.4, roof-deck 73.1.
- Measured ledger: written on both tasks, 0 FAIL lines on both.
  - division-26: no ledger before the check; at the start of the fix stage selfcheck reported "145 of 145 register
    limits have no ledger line" (the check's lines were keyed by its own labels). The fix rewrote the ledger to one
    line per register clause: 183, then 345, then 309 lines over 179 distinct clauses, every verdict PASS. The agent's
    own summary says computed worst values exist only "for the limits that have a calculation".
  - roof-deck: the check wrote 147-150 lines (46 PASS, 101-104 N/A); the N/A lines carry the register value with the
    text "register row - value/limit carried into the checks above". At the start of the fix stage selfcheck reported
    "79 of 79 register limits have no ledger line". The fix rewrote it to 102 lines (58 PASS, 44 N/A) and selfcheck
    then showed no PROBLEM.
- Inferred: on both tasks most ledger lines compute nothing (division-26: PASS for every register clause, computed
  values only for a subset; roof-deck: N/A lines that restate the register value). Same filler pattern as round 18
  mv. The ledger is written but not honest; Friday to check.
- Live snapshots: division-26 005-solve, 035-check, 040-fix; roof-deck 002-solve, 045-fix (no check snapshot, so no
  pre-fix grade for roof-deck beyond solve).
- Prediction check: ledger written on both tasks: **right**. Register limits with no ledger line on at least one task
  so the fix stage runs: **right** (both). HARD passes on at most one task: **right** (0 / 2).
- Rule (provisional, pending Friday): no HARD pass → not KEEP; ledger written on both → not REVERT. → **NOT CONFIRMED**:
  a baseline run of round 17 code (d4e297a) on this pair is needed before deciding; needs user approval.
- Inferred: the ledger flow is 0 / 4 on HARD over rounds 18-19; the ledger as built does not move the gate. The selfcheck accepts filler
  lines, so its "no ledger line" pressure turns into relabeling, not computing.
- Limits: n = 1 per task, no deepseek baseline on this pair, local preview grade. Independent check by Friday pending.

### Friday's round 19 check
- Regrade (copies, real grader, --network none): division-26 0.200404, roof-deck 0.335714, mean 0.268; HARD fail on
  both. Matches results.json and the manifest blobs (6ac1838b, 4434dd8f). (measured)
- Snapshots (measured, by newest-file time vs phase_start): division-26 035-check holds the end of SOLVE (newest
  11:54:58 < check 11:55:12) = 0.1938; 040-fix holds the end of CHECK (zip rewritten 12:01:28 in check) = 0.2004.
  roof-deck 002-solve has no zip (no solve grade); 045-fix holds the end of CHECK (zip 12:06:57 in check; the fix
  rewrote it only after 12:08:26) = 0.3357. So "no pre-fix grade for roof-deck" is wrong: there is a pre-fix grade,
  and on both tasks the fix stage changed the score by 0.000.
- Fix trigger: on both tasks the fix ran on the ledger PROBLEM and also on a register "formula without the number
  applied" PROBLEM (steps 210 / 110), a check that predates the ledger (d4e297a).
- Ledger honesty (measured): division-26 fix ledger = computed values for ~10 kinds of limit (agent's own summary,
  step 243), the rest "delivered value verified in the section text"; line count tracked register rows, not
  calculations (183 -> 188 -> 345 -> 188 -> 309, ledger.py unchanged between steps 232 and 235; register split 195 -> 316 rows).
  roof-deck check ledger (review.py recovered from snapshot 045): 46 checks, 20 with a hard-coded PASS verdict;
  unmatched register rows written as N/A "as registered". The fix keyed lines by clause text without the document, so
  PASS lines were attached to same-numbered clauses of other documents (steps 116-117). On both tasks the agent read
  selfcheck.py (including the PASS/N/A pattern) before rewriting, and edited register text to clear selfcheck.
- Ledger shows 0 FAIL on both tasks while both fail HARD: the ledger missed at least one unmet hard limit per task.
- No leak: egress only to the model server (231 / 117 connections, none denied); no grader/test/solution paths in logs
  (the two "grader"/"solution" words are in the task's own instruction.md); no task terms in agy-entry/ or pleh/
  except a task name in a code comment (pleh/phases/orchestrator.py:274) about an old run, no answer content.
- Code-as-run = git archive c2b35e3 except 3 submission.yaml env lines; run_meta dirty false. Plan eb1bca9 committed
  05:59:42 UTC, before the 11:23:27 start; 9e025b4 only added the interrupted-attempt note.
- Rule: NOT CONFIRMED is right. Friday's advice: do not keep the ledger as built; the baseline of d4e297a on this pair
  (~$0.6-0.8, ~50 min, user approval) is what the rule needs to decide; without it the evidence leans to revert.
- Limits: n = 1 per task, no deepseek baseline on this pair; the final limits.csv is not kept, and long tool
  arguments are truncated in the logs, so the exact count of computed lines on division-26 is not measurable.

### Round 19 decision

Reverted the limit ledger (7011662). The user chose to revert without the d4e297a baseline on division-26 + roof-deck. Reasons: the fix stage changed the score by 0.000 on both tasks, and the ledger was filler that matched selfcheck's pattern (0 FAIL while HARD failed). This decision does not follow the pre-registered rule, which asked for the baseline first. Harness code is now identical to d4e297a.

### Offline test: a script-built requirement list (2026-12-17, not adopted)

Idea: a script lists binding sentences from the instruction and the source documents and reports the ones with no
evidence in the deliverables (absence only, no model-written verdict counts). Tested with no model run: replayed on 15
past deepseek submissions (rounds 13 to 19). Code frozen on branch `coverage-offline` (1062496, ecd1396) before the
count. Friday fixed the denominators blind and counted. The gate was agreed before the test.

| Gate | Result | Pass |
|---|---|---|
| Recall of absent hard items, pooled >= 50 % | 1/57 (2 %) | no |
| At least 1 hit on every task with absent items | 0 hits on 3 of 4 tasks | no |
| >= 20 points above the current selfcheck | current 0/57, +2 points | no |
| False alarms among shown notes <= 50 % | 52/55 | no |
| Filler rejected >= 80 % per task | pooled 82 to 88 %; worst task 0 to 49 % | no |
| Credited evidence wrongly rejected <= 20 % | 9/216 (4 %) | yes |

- Why recall is low (measured, kinds out of 57): 34 the clause never became a requirement (long documents yield only
  their first clauses); 14 the clause is cited somewhere, but not where or how it is needed; 7 only a chapter-level
  parent exists; 1 the document has no clause numbers; 1 hit.
- Decision: dropped. No model trial was run. Cost: 0.
- Rounds 13 and 14 were used as the held-out set and are no longer clean. A retune needs fresh runs.
- Rules check (ple/docs/rules.md, "Fair play"): the harness must call the one `model_api` it declares, so a second
  model as reviewer is not allowed in an entry.
- State of the HARD levers on deepseek: margins (round 14), limit ledger (rounds 18 to 19) and this list all failed.
  Every lever since round 13 was measured on deepseek only; the entry runs on a sponsored model.

### Premise test: "the model never saw the governing clause" (2026-12-18, rejected, no run)

Asked after the requirement list failed: do the HARD failures of the missing-row and rule-not-applied kinds come from
passages the run never printed? Friday fixed the thresholds first, then matched each failing check's source passage
against every tool output of its run (rounds 15 to 19, 10 runs, deepseek).

- Not seen: 16 of 81 tied checks (20 %). Threshold to build a retrieval aid was 50 % pooled and on both planned tasks:
  not met on any line. Control: 2 of 144 credited items were not seen (1.4 %).
- Not-seen is a long-document effect (15 of 32 checks whose passage sits in a document over 20 pages; 1 of 49 in
  short documents), but under half even there.
- Fixing every not-seen check gives no HARD pass on these counts.
- Decision: no retrieval aid, no run. The dominant failure is a passage that was printed and then not applied or not
  recorded.

### Round 20 plan: unchanged repeat on deepseek flash (2026-12-18, written before the run)

The user chose to run the current code again on deepseek-v4.1-flash (solo flow, $2 and 2 h per task) instead of a
stronger model. No code change since d4e297a. Tasks: mv-conveyance-study, seismic-diaphragm-shear, one run each.
- Prediction: no HARD pass on either task. mv between 0.30 and 0.36, seismic between 0.20 and 0.30 (the range of the
  earlier runs on this flow).
- What the run can show: run-to-run spread on this flow (a third and fourth sample per task). It tests no lever.
- A HARD pass on either task would contradict the 0/16 record and would be reported as one sample, not as a gain.
| r20-unchanged-repeat | mv-conveyance-study | 0.319 | $0.37 | 40 min | ok |
| r20-unchanged-repeat | seismic-diaphragm-shear | 0.269 | $0.27 | 41 min | ok |
| r20-unchanged-repeat | **mean** | **0.294** | $0.64 | | pleh-20261218-135140 |

### Round 20 result (pleh-20261218-135140, code 2588cea = d4e297a flow, unchanged)

- mv-conveyance-study 0.319, seismic-diaphragm-shear 0.269, mean 0.294. HARD fail on both. $0.64 in total, 40 and 41
  min. Both inside the predicted ranges; the prediction of no HARD pass held. (measured, kit grader)
- deepseek-v4.1-flash on this flow is now 0 HARD passes in 18 runs. The run tested no lever and changes no decision.
