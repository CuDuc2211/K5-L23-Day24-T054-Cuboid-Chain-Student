# Guideline 3D Cuboid v0 · Nhóm T054 (Day 24)

**Phạm vi:** Cuboid chế độ **Shape** từng frame, bán kính ngang `≤ 50 m` tính theo tâm `(x, y)`. Năm lớp cố định (không thêm/đổi tên): `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`. Hệ tọa độ VF: `+x` trái, `+y` sau, `+z` lên; `yaw` tính từ `+x` ngược chiều kim đồng hồ (rad).

## 1. Quy tắc đo được (Rule ID)

| Rule ID | Chủ đề | Quy tắc & tiêu chí đo được |
| :--- | :--- | :--- |
| `[R-T054-01]` | Phạm vi & thưa điểm | Chỉ gán vật có tâm cách cảm biến `≤ 50 m`. Vật thấy `≥ 15–20%` thể tích (hoặc `≥ 5` điểm LiDAR kèm nhận diện rõ trên camera) thì vẽ; ít hơn thì bỏ qua và ghi chú. |
| `[R-T054-02]` | Đáy chạm đường | Khoảng hở hoặc độ chìm của đáy hộp (`z - h/2`) so với mặt đường cục bộ phải `≤ 0,30 m` (mục tiêu chuẩn Gold `≤ 0,20 m`). Chỉnh đáy bằng cách hạ nguyên hộp ở góc nhìn **Side** để giữ nguyên chiều cao `h`. |
| `[R-T054-03]` | Kích thước & tâm | Chiều dài `l`, rộng `w`, cao `h` bám sát 6 mặt cụm điểm, sai lệch `≤ 15%` so với vật và nằm trong dải Bảng 4.3 (`±15%`). Mục tiêu thực hành: `±5%` cho `Car/Truck/Bus`, `±10%` cho `Pedestrian/Cyclist`. Tâm hộp lệch cụm điểm `≤ 0,30 m` (BEV-IoU `≥ 0,70`). |
| `[R-T054-04]` | Hướng đầu (`yaw`) | Mũi tên/vạch đỏ `+X` của cuboid chỉ về **đầu xe** (hoặc hướng di chuyển; xe đỗ hướng về đầu xe dựa vào đèn pha/đèn hậu trên ảnh camera; người đi bộ theo hướng đi/mặt). Sai lệch hướng cho phép `≤ 30°`; lệch `> 90°` là lỗi nặng ngược đầu. |
| `[R-T054-05]` | Ranh giới lớp | **Car vs Truck:** Xe bán tải, van chở hàng, xe công trình → `Truck`; rơ-moóc vẽ cuboid `Truck` riêng tách khỏi đầu kéo. **Pedestrian vs Cyclist:** Người dắt xe hai bánh → `Pedestrian`; xe 2–3 bánh **có người ngồi/lái** → `Cyclist` (bao cả người + xe); xe dựng không người → không vẽ. |
| `[R-T054-06]` | Che khuất (`occluded`) | Bật `occluded = 1` khi `≥ 15–20%` thể tích vật bị vật khác che khuất; cuboid vẫn bao trọn phần thân suy luận hợp lý. Dưới ngưỡng giữ `occluded = 0`. |

## 2. Kích thước tham chiếu nhanh (Bảng 4.3 · mét)

| Class | Dài `l` | Rộng `w` | Cao `h` | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| `Car` | `3,8 – 5,3` | `1,70 – 2,10` | `1,40 – 2,10` | Sedan, hatchback, SUV, minivan chở người |
| `Truck` | `2,0 – 16,0` | `1,50 – 2,60` | `0,80 – 4,10` | Bán tải (`5,2–6,2`), tải hộp/nặng, rơ-moóc |
| `Bus` | `10,0 – 18,5` | `2,50 – 3,10` | `3,00 – 3,50` | Bus thường (`10–12,5`), bus nối toa (`17–18,5`) |
| `Cyclist` | `1,6 – 3,5` | `0,50 – 1,50` | `1,40 – 2,00` | Xe đạp, xe máy, xe 3 bánh có người lái |
| `Pedestrian` | `0,3 – 0,9` | `0,30 – 0,90` | `0,90 – 1,95` | Người lớn (`1,50–1,95`), trẻ em (`0,90–1,40`) |

## 3. Bảng mã lỗi chốt cho Nhật ký kiểm (`E1–E8`)

| Mã | Tên lỗi | Tiêu chí nhận biết | Mức mặc định |
| :--- | :--- | :--- | :--- |
| `E1` | Sai hướng | Lệch `> 90°` = ngược đầu (`nang`); lệch `30°–90°` = lệch hướng (`chinh`) | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy hộp lơ lửng hoặc chìm `> 0,30 m` so với mặt đường | `chinh` |
| `E3` | Sai kích thước | `l, w, h` lệch `> 15%` so với vật hoặc ngoài dải Bảng 4.3 | `chinh` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian ↔ Cyclist` = `nang`; `Car/Truck/Bus` = `chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điều kiện trong `50 m` không có hộp (`≤ 30 m` = `nang`; `30–50 m` = `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma / trùng | Không có vật thật (trùng đất/tường/cây, `< 5` điểm) hoặc 2 hộp chồng IoU `> 0,30` | `chinh` |
| `E7` | Lệch tâm | Tâm hộp lệch cụm điểm `> 0,30 m` (so Gold: BEV-IoU thuộc `[0,50; 0,70)`) | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che `15–20%` (`[R-T054-06]`) | `nhe` |

**Quy trình đổi quy tắc:** Không tự ý sửa quy tắc bằng miệng. Mọi đề xuất gửi qua `cr_form.csv` kèm bằng chứng frame/số liệu và chỉ áp dụng ở vòng 2 sau khi được duyệt (`da_duyet`).
