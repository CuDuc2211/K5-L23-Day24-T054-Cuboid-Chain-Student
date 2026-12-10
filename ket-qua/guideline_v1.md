# Guideline 3D Cuboid v1 · Nhóm T054 (Day 24)

**Phạm vi:** Cuboid chế độ **Shape** từng frame, bán kính ngang `≤ 50 m` tính theo tâm `(x, y)` (ưu tiên siết chặt sai số trong `≤ 30 m`). Năm lớp cố định: `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`. Hệ tọa độ VF: `+x` trái, `+y` sau, `+z` lên; `yaw` từ `+x` ngược chiều kim đồng hồ (rad).

## 1. Quy tắc đo được (v1 — áp dụng từ Vòng 2 có cổng QC)

| Rule ID | Chủ đề | Quy tắc & tiêu chí đo được (v1) | Mã ĐX đã duyệt |
| :--- | :--- | :--- | :---: |
| `[R-T054-01]` | Phạm vi & thưa điểm | Chỉ gán vật có tâm cách cảm biến `≤ 50 m`. Vật thấy `≥ 15–20%` thể tích (hoặc `≥ 5` điểm LiDAR + rõ trên camera) thì vẽ; ít hơn thì bỏ qua và ghi chú. | v0 |
| `[R-T054-02]` | Đáy chạm đường *(siết chặt)* | Mọi hộp (đặc biệt **hộp vẽ mới**) bắt buộc kiểm ở **Side view** và kéo nguyên khung chạm mặt đường, đạt `|z_day - z_ground| ≤ 0,20 m` (khớp ngưỡng Gold). Không kéo riêng cạnh đáy. | `DX-01` (`da_duyet`) |
| `[R-T054-03]` | Kích thước & tâm *(siết chặt)* | Mọi hộp vẽ mới hoặc đổi lớp bắt buộc đối chiếu **Bảng 4.3** (`Cyclist`: `l ≥ 1,6 m, h ≥ 1,4 m`; `Bus`: `l ≥ 10,0 m, w ≥ 2,5 m`). Sai lệch kích thước mục tiêu trong `≤ 30 m`: `≤ 5%` cho `Car/Truck/Bus` và `≤ 10%` cho `Pedestrian/Cyclist` (ngoài dải Bảng 4.3 `±15%` bị cờ `R_SIZE`). Tâm hộp lệch cụm điểm `≤ 0,30 m` (BEV-IoU `≥ 0,70`). | `DX-02` (`da_duyet`) |
| `[R-T054-04]` | Hướng đầu (`yaw`) | Mũi tên/vạch đỏ `+X` trỏ đúng **đầu xe** (hoặc hướng di chuyển), đối chiếu đèn pha/đèn hậu trên ảnh camera. Sai lệch `≤ 30°`; lệch `> 90°` là lỗi nặng ngược đầu (`E1`). | v0 |
| `[R-T054-05]` | Ranh giới lớp | **Car vs Truck:** Bán tải, van chở hàng, xe tải, rơ-moóc (vẽ tách riêng) → `Truck`. **Pedestrian vs Cyclist:** Dắt xe → `Pedestrian`; ngồi/lái xe 2–3 bánh → `Cyclist`; xe dựng không người → không vẽ. | v0 |
| `[R-T054-06]` | Che khuất (`occluded`) *(làm rõ)* | Khi vật chỉ lộ một phần thân (`55–70%` chiều dài do bị che `≥ 15–20%` thể tích), **bắt buộc bật `occluded = 1`** và giữ đủ chiều dài theo Bảng 4.3 thay vì co hộp về phần điểm lộ ra. | `DX-03` (`da_duyet`) |

## 2. Cổng chất lượng tự động (QC Gate — bắt buộc ở Vòng 2)

Trước khi chuyền phần việc sang lượt kế tiếp (`T → K1 → K2`), chạy `python ket-qua/checks.py <snapshot> --data-vf <DATA_VF>`. Mọi cờ từ 7 luật phải được xử lý sạch hoặc ghi rõ lý do giữ lại trong `audit_log_r2.csv` (cột `co_bi_script_co`). Đề xuất `DX-04` (hạ ngưỡng `R_DAY` trong code xuống `0,20 m`) giữ trạng thái `cho_duyet` để không thay đổi thước đo script giữa hai vòng.

## 3. Changelog v0 → v1

| Phiên bản | Mã ĐX | Trạng thái | Tóm tắt thay đổi & bằng chứng |
| :--- | :---: | :---: | :--- |
| `v1.0` | `DX-01` | `da_duyet` | Siết chuẩn đáy từ `≤ 0,30 m` xuống `≤ 0,20 m` và bắt buộc kiểm Side view cho hộp vẽ mới (`26/74` dòng audit Vòng 1 là `E2`). |
| `v1.0` | `DX-02` | `da_duyet` | Bắt buộc tra Bảng 4.3 khi vẽ mới/đổi lớp và siết mục tiêu `±5%`/`±10%` trong `30 m` (`11/11` ca `E3` Vòng 1 đều có `nguon_loi=T`). |
| `v1.0` | `DX-03` | `da_duyet` | Chuẩn hóa tiêu chí bật `occluded = 1` với vật lộ `55–70%` chiều dài (`33` dòng `E7` + `1` dòng `E8` ở Vòng 1, `12` ca `E7` bỏ lọt qua K1). |
| `v1.0` | `DX-04` | `cho_duyet` | Đề xuất hạ ngưỡng `R_DAY` trong `checks.py` xuống `0,20 m` — chưa áp dụng ở Vòng 2 để giữ nguyên cơ sở so sánh script hai vòng. |
