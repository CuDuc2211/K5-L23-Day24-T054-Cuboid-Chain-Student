# Báo cáo Script kiểm lỗi (`checks.py`) · Nhóm T054

## 1. Danh sách 7 luật trong `ket-qua/checks.py`

| Luật | Mã lỗi | Nguồn | Mô tả cơ chế & ngưỡng |
| :--- | :---: | :---: | :--- |
| `R_DAY` | `E2` | Starter | So đáy hộp (`z - h/2`) với mặt đường cục bộ (`ground_z`, phân vị 5% vòng đệm 4 m); gắn cờ khi `|bottom - ground| > 0,30 m`. |
| `R_SIZE` | `E3` | Starter | Kiểm tra `l, w, h` nằm trong dải Bảng 4.3 `±15%` theo từng lớp. |
| `R_PTS` | `E6` | Starter | Gắn cờ hộp có `< 5` điểm LiDAR bên trong. |
| `R_OVERLAP` | `E6` | T054 mới | Tính BEV-IoU đa giác xoay giữa các hộp lân cận; gắn cờ hộp trùng/chồng lấn khi `BEV-IoU > 0,30`. |
| `R_YAW_PCA` | `E1` | T054 mới | Với `Car/Truck/Bus` (`l/w ≥ 1,5`, `≥ 15` điểm trên đất `0,25 m`, tỷ số trị riêng `≥ 3,0`, trải trục `≥ 0,45·l`), gắn cờ khi `yaw` lệch trục PCA `> 30°`. |
| `R_CENTER_OFFSET` | `E7` | T054 mới | Với hộp không che khuất (`occluded=0`, `≥ 15` điểm trên đất, phủ trục `≥ 55%`), gắn cờ khi tâm cụm điểm lệch tâm hộp `> 0,35 m`. |
| `R_GHOST_GROUND` | `E6` | T054 mới | Với hộp `≥ 5` điểm nhưng `≥ 85%` điểm nằm sát mặt đường (`≤ ground + 0,25 m`) và đỉnh cao nhất `< 0,40 m`, gắn cờ hộp ma trùng nền. |

## 2. Kết quả đo `scripts/script_eval.py` — Vòng 1 (`script_eval_r1.json`)

Chạy trên cả 8 snapshot trước lượt kiểm (`r1_L1..L4_T.csv` cho lượt 2 và `r1_L1..L4_K1.csv` cho lượt 3).

- **Tổng quan Vòng 1:** `audit_so_duoc = 74`, `audit_ngoai_mau = 0`, `co = 100`, `khop = 72`.
  - **Recall tổng:** **`72 / 74 = 0,973` (`97,3%`)**
  - **Precision tối thiểu tổng:** **`72 / 100 = 0,720` (`72,0%`)**

### Bảng 2a · Recall & Precision tối thiểu theo mã lỗi (Vòng 1)

| Mã lỗi | Audit (`mẫu số Recall`) | Số cờ (`mẫu số Precision`) | Khớp (`tử số`) | Recall | Precision tối thiểu | Lý do / Giải thích |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `E1` | `2` | `2` | `2` | `1,000` (`2/2`) | `1,000` (`2/2`) | `R_YAW_PCA` bắt trúng cả 2 ca lệch hướng `> 30°`. |
| `E2` | `26` | `38` | `26` | `1,000` (`26/26`) | `0,684` (`26/38`) | 12 cờ không khớp trên `_T` là các ca `0,30–0,35 m` bị K1 bỏ lọt, sang `_K1` mới được K2 ghi nhận (precision cận dưới). |
| `E3` | `11` | `11` | `11` | `1,000` (`11/11`) | `1,000` (`11/11`) | `R_SIZE` bắt đúng 100% ca vượt dải Bảng 4.3 `±15%`. |
| `E6` | `1` | `1` | `1` | `1,000` (`1/1`) | `1,000` (`1/1`) | `R_GHOST_GROUND` bắt trúng hộp ma sát đất `#3738`. |
| `E7` | `33` | `48` | `32` | `0,970` (`32/33`) | `0,667` (`32/48`) | 15 cờ ở `_T` bị K1 bỏ lọt sang K2, 1 cờ là ca che khuất (`E8`) chứ không phải lệch tâm. |
| `E8` | `1` | `0` | `0` | `0,000` (`0/1`) | `null` (`0/0`) | Mẫu số cờ = `0` vì 7 luật hình học không gắn cờ thuộc tính `occluded` (`E8`). |

### Bảng 2b · Hiệu năng theo từng luật (Vòng 1)

| Luật | Số cờ (`mẫu số`) | Khớp audit (`tử số`) | Precision tối thiểu | Nhận xét |
| :--- | :---: | :---: | :---: | :--- |
| `R_YAW_PCA` | `2` | `2` | `1,000` (`2/2`) | Chặt chẽ, không cờ nhầm nhờ lọc điểm nền & tỷ số trị riêng `≥ 3,0`. |
| `R_SIZE` | `11` | `11` | `1,000` (`11/11`) | Bắt toàn bộ lỗi kích thước hộp vẽ mới (đặc biệt `Cyclist` và `Bus`). |
| `R_GHOST_GROUND` | `1` | `1` | `1,000` (`1/1`) | Bắt hộp ma sát mặt đất mà `R_PTS` bỏ qua do có `≥ 5` điểm. |
| `R_DAY` | `38` | `26` | `0,684` (`26/38`) | Cờ nhiều nhất; 12 cờ chưa khớp lượt 2 đều là lỗi thật `0,30–0,35 m` được K2 bắt ở lượt 3. |
| `R_CENTER_OFFSET` | `48` | `32` | `0,667` (`32/48`) | Cần kết hợp cờ `occluded=1` (`DX-03`) để tránh gắn cờ các xe chỉ lộ một mặt. |
| `R_PTS` | `0` | `0` | `null` (`0/0`) | Không có hộp `< 5` điểm trong `r1_T`/`r1_K1` (các hộp ít điểm đã bị xóa ở Lượt 1). |
| `R_OVERLAP` | `0` | `0` | `null` (`0/0`) | Không có hộp chồng lấn `IoU > 0,30` trên dữ liệu thật; đã minh họa trên ca tổng hợp (2 hộp Car cách nhau `0,2 m`, `IoU = 0,91` → gắn cờ `E6`). |

## 3. Minh họa ví dụ cờ đúng & cờ không khớp / cờ nhầm

### Ba ví dụ cờ đúng (dữ liệu thật `Data-VF`)
1. **`L4 s03f56 #3738` (`Car`, `R_GHOST_GROUND` → `E6`):** Hộp nằm sát nền đất (`100%` điểm nằm `≤ ground + 0,25 m`, đỉnh cao nhất `0,00 m` trên mặt đường, đáy chìm `1,11 m`). Đã xác minh là hộp ma từ pre-label và xóa ở lượt K1.
2. **`L4 s04f48 #3770` (`Car`, `R_YAW_PCA` → `E1`):** Hướng hộp lệch `36,9°` (`> 30°`) so với trục chính PCA của `21` điểm thân xe. Đã xoay khớp lại ở lượt K1.
3. **`L4 s01f25 #3790` (`Cyclist`, `R_SIZE` → `E3` & `R_DAY` → `E2`):** Hộp vẽ mới có chiều dài `l = 0,95 m` (ngoài dải `[1,36; 4,02] m` của Bảng 4.3 `±15%`) và đáy lơ lửng `0,47 m`. Đã chỉnh về chuẩn ở lượt K1.

### Hai ví dụ cờ `khop_audit=0` / cờ nhầm
1. **`L4 s01f25 #3709` (`Car`, `R_CENTER_OFFSET` trên `r1_L4_T.csv`, `khop_audit=0` ở lượt 2):** Cụm điểm chỉ lộ `~58%` chiều dài do bị che khuất một phần (`44` điểm) và tác giả chưa bật `occluded = 1`. Khi kiểm ở lượt 3 (`K2`), đây là lỗi thiếu thuộc tính che khuất (`E8`), không phải lỗi dịch tâm `E7` → dẫn tới đề xuất `DX-03`.
2. **`L1 s03f10 #4354` (`Car`, `R_DAY` trên `r1_L1_T.csv`, `khop_audit=0` ở lượt 2):** Đáy hộp lơ lửng `0,32 m` (`> 0,30 m`) nên `R_DAY` gắn cờ đúng, nhưng K1 bỏ lọt ở lượt 2 (`khop_audit=0` trên `_T`) và đến lượt 3 K2 mới bắt (`khop_audit=1` trên `_K1`). Điều này minh họa trực tiếp vì sao precision đo trên nhật ký người chỉ là **cận dưới**.

## 4. Kết quả Cổng QC và đo lại Vòng 2 (`script_eval_r2.json`)

- **Số cờ ở Vòng 2:** `co = 0` trên toàn bộ 8 snapshot `r2_L1..L4_T/K1.csv` và `0` cờ tồn dư trên bản cuối `r2_L1..L4_K2.csv` (`v1`).
- **Kết quả `script_eval_r2.json`:** `audit_so_duoc = 29`, `co = 0`, `khop = 0`, **`recall = 0 / 29 = 0,000`**, **`precision_toi_thieu = null` (`0 / 0`)**.
- **Giải thích số đo `0 / 29` và `null`:** Nhờ **Cổng QC bắt buộc** ở Vòng 2, `100%` lỗi vượt ngưỡng script (`|bottom - ground| > 0,30 m`, `E3`, `E6`, `E7`) đã được tác giả dọn sạch trước khi chuyền lượt (`co = 0`, mẫu số precision = `0` → `null`). Toàn bộ `29` dòng ghi nhận trong `audit_log_r2.csv` là các ca tinh chỉnh sâu đáy hộp trong dải **`0,16–0,24 m`** khi nhóm siết quy tắc `DX-01` xuống `≤ 0,20 m` (nhỏ hơn ngưỡng `0,30 m` của `R_DAY`). Nhóm đã lập đề xuất `DX-04` (`cho_duyet`) để hạ ngưỡng `R_DAY` xuống `0,20 m` ở các đợt sau mà không làm sai lệch cơ sở so sánh giữa Vòng 1 và Vòng 2.
