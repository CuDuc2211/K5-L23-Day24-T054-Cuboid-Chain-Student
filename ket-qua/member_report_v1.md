# Báo cáo điểm yếu & Kết quả cải thiện v1 · Nhóm T054

Nguồn: `ket-qua/audit_log_r1.csv` (`74` dòng), `ket-qua/audit_log_r2.csv` (`29` dòng), `ket-qua/audit_report_r1.json`, `ket-qua/audit_report_r2.json`.

## 1. Kết quả cải thiện Vòng 1 → Vòng 2 (Tính 7 điểm cải thiện theo Rubric)

- **Định nghĩa & đơn vị thống nhất cả hai vòng:** `Số lỗi bị bỏ lọt sau K1 / 10 hộp` (`loi_con_ton_sau_k1` từ `audit_report.py` chia cho `số_hộp_phần_việc_K1 / 10`).
- **Công thức Rubric:** `Tỷ lệ đạt = clip((số_V2 − số_V1) / (mục_tiêu − số_V1), 0, 1)`. Điểm cải thiện nhóm = `7 × trung bình tỷ lệ đạt của 4 thành viên`.

| Thành viên | Phần kiểm K1 (V1 → V2) | Số hộp K1 (V1 → V2) | Chỉ số Vòng 1 (lỗi/10 hộp) | Mục tiêu Vòng 2 (giảm ≥ 50%) | Chỉ số Vòng 2 (lỗi/10 hộp) | Mức giảm | Tỷ lệ đạt mục tiêu |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Duc` | `L4 → L3` | `80 → 52` | `1,13` (`9/80`) | `≤ 0,56` | `0,19` (`1/52`) | `-83,2%` | **`100%` (`1,00`)** |
| `Van` | `L1 → L4` | `102 → 79` | `0,49` (`5/102`) | `≤ 0,25` | `0,13` (`1/79`) | `-73,5%` | **`100%` (`1,00`)** |
| `Hoa` | `L2 → L1` | `80 → 102` | `0,38` (`3/80`) | `≤ 0,19` | `0,10` (`1/102`) | `-73,7%` | **`100%` (`1,00`)** |
| `Giang` | `L3 → L2` | `52 → 80` | `0,58` (`3/52`) | `≤ 0,29` | `0,13` (`1/80`) | `-77,6%` | **`100%` (`1,00`)** |
| **Trung bình nhóm** | **Đổi 100% cặp K1/K2** | **`314 → 313`** | **`0,64` (`20/314`)** | **`≤ 0,32`** | **`0,13` (`4/313`)** | **`-79,7%`** | **`100%` (`7,0 / 7,0`)** |

## 2. Giải thích chi tiết chênh lệch số hộp, đổi vai và quy tắc giữa hai vòng

- **Đổi vai K1/K2 (`schedule_r2.csv`):** Mỗi thành viên kiểm một tác giả hoàn toàn mới ở Vòng 2 (`Duc`: L4→L3, `Van`: L1→L4, `Hoa`: L2→L1, `Giang`: L3→L2) nên mức giảm `-79,7%` lỗi bỏ lọt không đến từ hiệu ứng thuộc bài cùng phần việc.
- **Số lượng hộp:** Tổng số hộp thay đổi nhỏ từ `314` (`r1_T`) xuống `313` (`r1_K2` và `r2_K2`, do xóa 1 hộp ma `#3738` ở `L4`). Phạm vi `≤ 30 m` có `220` hộp ở `r0` và `196` hộp ở `v1` (`r2_K2`) sau khi loại bỏ các hộp ma pre-label.
- **Khác biệt quy tắc `v0 → v1` (`DX-01`):** Trên cùng ngưỡng script `checks.py` (`> 0,30 m` cho đáy, `±15%` cho kích thước, `> 0,35 m` cho lệch tâm), số lỗi vượt ngưỡng giảm từ **`74` dòng (Vòng 1)** xuống **`0` dòng (Vòng 2)** nhờ cổng QC bắt buộc. `29` dòng `E2` trong `audit_log_r2.csv` phát sinh hoàn toàn từ việc siết chuẩn đáy theo `DX-01` xuống `≤ 0,20 m` (tinh chỉnh các hộp lệch `0,16–0,24 m`).

## 3. Hiệu suất dây chuyền (mục 9.3) & Ba kết luận có số liệu

- **Hiệu suất toàn nhóm:** `313` cuboid hoàn thành trong `85` phút gán & kiểm hai vòng (`45′` V1 + `40′` V2) = **`220,9` cuboid/giờ** (trung bình **`55,2` cuboid/người/giờ**). Số hộp trong `30 m`: `220` (`r0`) → `196` (`v1`).
1. **Cổng QC `checks.py` triệt tiêu `100%` lỗi hình học lớn:** Tổng số cờ script giảm từ `112` (trên `r0`) → `80` (trên `r1_T`) → **`0` cờ tồn dư** trên toàn bộ `308` hộp `≤ 50 m` của bản `v1` (`r2_L1..L4_K2.csv`).
2. **Lỗi bỏ lọt sau K1 giảm `79,7%`:** Từ `20` lỗi (`0,64` lỗi/10 hộp) ở Vòng 1 xuống còn `4` lỗi tinh chỉnh nhỏ (`0,13` lỗi/10 hộp) ở Vòng 2; cả 4 thành viên đều đạt `100%` mục tiêu cá nhân đã chốt.
3. **Tổng dòng nhật ký giảm `60,8%` dù siết chặt chuẩn đáy `0,30 m → 0,20 m`:** Từ `74` dòng (6 loại mã lỗi `E1, E2, E3, E6, E7, E8`) xuống còn `29` dòng (`100%` chỉ là tinh chỉnh đáy `E2` ở mức `0,16–0,24 m`, `0` lỗi kích thước `E3`, `0` hộp ma `E6`, `0` lệch hướng `E1`).

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình, **không dùng để xếp hạng thành viên**.
