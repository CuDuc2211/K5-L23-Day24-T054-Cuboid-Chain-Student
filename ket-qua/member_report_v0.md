# Báo cáo điểm yếu v0 · Nhóm T054

Nguồn: `ket-qua/audit_log_r1.csv` (`74` dòng lỗi xác nhận sau lượt 3: `54` dòng lượt 2 K1, `20` dòng lượt 3 K2; `36` nguồn `T`, `38` nguồn `PL`) và `ket-qua/audit_report_r1.json`.

## 1. Hiệu quả sửa Pre-label Vòng 1 (`r0` → `r1_K2`)

| Thành viên (Phần) | `r0 → r1_K2` | Giữ / Sửa / Xóa / Thêm | Chi phí sửa / Vẽ tay | Tỷ lệ tiết kiệm |
| :--- | :---: | :---: | :---: | :---: |
| `Duc` (`L1`) | `78 → 102` | `39 / 22 / 17 / 41` | `57,1 / 102` | `44,0%` |
| `Van` (`L2`) | `98 → 80` | `53 / 22 / 23 / 5` | `22,9 / 80` | `71,4%` |
| `Hoa` (`L3`) | `73 → 52` | `37 / 8 / 28 / 7` | `19,4 / 52` | `62,7%` |
| `Giang` (`L4`) | `83 → 79` | `49 / 16 / 18 / 14` | `27,4 / 79` | `65,3%` |
| **Tổng lô** | **`332 → 313`** | **`178 / 68 / 86 / 67`** | **`126,8 / 313`** | **`59,5%`** |

## 2. Bảng 1 · Mã lỗi × Tác giả (`nguon_loi = T`, từ `audit_report_r1.json`)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng (`T`) | Mật độ (lỗi / 10 hộp) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Duc` (`L1`, `102` hộp) | `0` | `8` | `6` | `0` | `0` | `0` | `6` | `0` | **`20`** | `1,96` |
| `Giang` (`L4`, `80` hộp) | `0` | `3` | `3` | `0` | `0` | `0` | `2` | `0` | **`8`** | `1,00` |
| `Van` (`L2`, `80` hộp) | `0` | `2` | `0` | `0` | `0` | `0` | `3` | `0` | **`5`** | `0,63` |
| `Hoa` (`L3`, `52` hộp) | `0` | `0` | `2` | `0` | `0` | `0` | `1` | `0` | **`3`** | `0,58` |
| **Tổng** | **`0`** | **`13`** | **`11`** | **`0`** | **`0`** | **`0`** | **`12`** | **`0`** | **`36`** | **`1,15`** |

*(Ngoài `36` lỗi nguồn `T`, có `38` lỗi nguồn `PL` thừa hưởng từ PointPillars: `2 E1`, `13 E2`, `1 E6`, `21 E7`, `1 E8`.)*

## 3. Bảng 2 · Lỗi bị bỏ lọt × Người kiểm K1 (K1 bỏ, K2 mới bắt — từ `audit_report_r1.json`)

| Người kiểm K1 (Phần nhận kiểm) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Bỏ lọt / 10 hộp | Gây thêm (`nguon_loi=K1`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Duc` (`L4`, `80` hộp) | `0` | `4` | `0` | `0` | `0` | `0` | `4` | `1` | **`9`** | `1,13` | `0` |
| `Van` (`L1`, `102` hộp) | `0` | `2` | `0` | `0` | `0` | `0` | `3` | `0` | **`5`** | `0,49` | `0` |
| `Hoa` (`L2`, `80` hộp) | `0` | `0` | `0` | `0` | `0` | `0` | `3` | `0` | **`3`** | `0,38` | `0` |
| `Giang` (`L3`, `52` hộp) | `0` | `1` | `0` | `0` | `0` | `0` | `2` | `0` | **`3`** | `0,58` | `0` |
| **Tổng** | **`0`** | **`7`** | **`0`** | **`0`** | **`0`** | **`0`** | **`12`** | **`1`** | **`20`** | **`0,64`** | **`0`** |

## 4. Mỗi người một điểm yếu, một hành động đo được (chốt trước Vòng 2)

| Thành viên | Điểm yếu (có số liệu Vòng 1) | Hành động đo được ở Vòng 2 | Chỉ số kiểm tra & mục tiêu Vòng 2 |
| :--- | :--- | :--- | :--- |
| `Duc` | Vai K1 bỏ lọt `9/80` hộp (`1,13` lỗi/10 hộp: `4 E2`, `4 E7`, `1 E8`); vai tác giả có `8 E2` & `6 E3` ở hộp vẽ mới | Chạy cổng QC `checks.py` trước khi chuyền và kiểm kỹ dải đáy `0,20–0,35 m` ở Side view cùng thuộc tính `occluded` | Lỗi K1 bỏ lọt / 10 hộp giảm `≥ 50%` (từ `1,13` xuống `≤ 0,56`) |
| `Van` | Vai K1 bỏ lọt `5/102` hộp (`0,49` lỗi/10 hộp: `2 E2`, `3 E7`) | Soi Side view cho mọi hộp vẽ mới và rà cờ `R_CENTER_OFFSET` trước khi xuất snapshot K1 | Lỗi K1 bỏ lọt / 10 hộp giảm `≥ 50%` (từ `0,49` xuống `≤ 0,25`) |
| `Hoa` | Vai K1 bỏ lọt `3/80` hộp (`0,38` lỗi/10 hộp, `100%` là `E7` lệch tâm `0,35–0,50 m`) | Kiểm Top view + bật `occluded=1` theo `DX-03` cho các xe lộ một mặt trước khi xuất K1 | Lỗi K1 bỏ lọt / 10 hộp giảm `≥ 50%` (từ `0,38` xuống `≤ 0,19`) |
| `Giang` | Vai K1 bỏ lọt `3/52` hộp (`0,58` lỗi/10 hộp: `1 E2`, `2 E7`); vai tác giả có `3 E3` ở `Cyclist` | Chạy `checks.py` làm cổng QC, tra Bảng 4.3 cho `Cyclist` (`l ≥ 1,6 m`) và kiểm kỹ đáy `≤ 0,20 m` | Lỗi K1 bỏ lọt / 10 hộp giảm `≥ 50%` (từ `0,58` xuống `≤ 0,29`) |

## 5. Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi | Số lần Vòng 1 | Quy tắc gây ra | Mã đề xuất | Trạng thái |
| :--- | :---: | :---: | :---: | :---: |
| `E2` (Sai đáy `z`) | `26` (`13 T`, `13 PL`) | `R-T054-02` | `DX-01` | `da_duyet` |
| `E3` (Sai kích thước) | `11` (`11 T`) | `R-T054-03` | `DX-02` | `da_duyet` |
| `E7` / `E8` (Lệch tâm & `occluded`) | `34` (`33 E7`, `1 E8`) | `R-T054-06` | `DX-03` | `da_duyet` |

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình ở Vòng 2, **không dùng để xếp hạng thành viên**.
