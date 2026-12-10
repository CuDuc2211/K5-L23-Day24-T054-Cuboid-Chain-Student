# Báo cáo đối chiếu Gold ẩn (T8) · Nhóm T054

> **Tuân thủ quy định bảo mật Gold:** Dữ liệu Gold ẩn của Coach không tồn tại trên máy học viên và không bao giờ đưa lên fork Public. Bộ snapshot `v1` khóa để Coach chấm là `ket-qua/snapshots/r2_L1_K2.csv`…`r2_L4_K2.csv` (`313` cuboid tổng, `308` cuboid `≤ 50 m`, `0` cờ tồn dư trên `checks.py`, quyết định QC 5: `Release`).

## 1. Bảng kết quả đối chiếu Gold *(điền trực tiếp từ bảng chiếu của Coach)*

| Chỉ số chấm Gold (Rubric 23 điểm) | Kết quả nhóm T054 | Ngưỡng đạt tối đa |
| :--- | :---: | :---: |
| F1 có trọng số theo lớp (`BEV-IoU ≥ 0,50`) | *(chờ Coach chiếu trên `v1`)* | `≥ 0,85` → `15/15` điểm |
| F1 từng lớp (`Car / Truck / Bus / Cyclist / Pedestrian`) | *(chờ Coach chiếu)* | — |
| Số ca ngược đầu (`yaw` lệch `> 90°`) | *(chờ Coach chiếu)* | `0` ca → `4/4` điểm |
| Sai số đáy trung bình (m) | *(chờ Coach chiếu)* | `≤ 0,20 m` (nội kiểm LiDAR đạt `≤ 0,20 m` trên `64/64` mẫu QC 5) |
| Sai số kích thước trung bình (`%`) | *(chờ Coach chiếu)* | `≤ 15%` (`0/308` hộp vượt dải Bảng 4.3 `±15%` trên `v1`) |
| Bảng chuyển tiếp (`bắt thật / gây thêm / bỏ lọt`) | *(chờ Coach chiếu)* | So sánh các cặp `T → K1` và `K1 → K2` |

## 2. Ba nhận xét có số liệu về rủi ro tồn dư & bài học *"đồng thuận cao ≠ đúng"*

1. **Lỗi còn có khả năng sót sau bản `v1` (mù điểm của LiDAR & script):** Dù `checks.py` đạt `0/308` cờ trên `v1` và `74 + 29 = 103` dòng audit đã dọn sạch lỗi đáy (`E2`), kích thước (`E3`), hộp ma (`E6`) và lệch tâm (`E7`), toàn bộ `313` hộp vẫn có rủi ro ở 3 mã lỗi phụ thuộc ảnh camera mà script không đo được: **ngược đầu `180°` (`E1`)** (PCA chỉ đo góc modulo `180°`, không phân biệt đầu/đuôi xe), **nhầm lớp (`E4`)** ở bán tải/van chở hàng, và **thiếu vật (`E5`)** ở vùng `30–50 m` (nhất là phần `L3` sau khi tác giả xóa `28/73` hộp pre-label, giảm từ `73 → 52` hộp).
2. **Nguy cơ thao tác kiểm gây thêm lỗi (`đúng → sai`) và cách phòng tránh:** Trên `74` dòng audit Vòng 1 và `29` dòng Vòng 2, nhóm không ghi nhận ca `nguon_loi = K1` bằng mắt LiDAR (`0` ca), nhưng rủi ro lớn nhất trên CVAT 3D xảy ra khi người kiểm **kéo nhầm chấm xoay ở Side/Front view** (gây nghiêng `rx/ry ≠ 0` — thực tế đã gặp ngay ở lượt xuất `r1_L1_T.csv` và phải dựng thẳng lại) hoặc **kéo riêng cạnh đáy thay vì hạ nguyên khung**, làm biến dạng chiều cao `h`. Cách phòng tránh: chỉ xoay ở Top view, hạ đáy bằng cách kéo trong lòng hộp ở Side view và chạy `checks.py` + kiểm tra thẳng đứng trước khi lưu.
3. **Ca đồng thuận sai từ pre-label (`PL` giữ nguyên qua 3 lượt):** Trong tổng số `332` hộp `r0`, có **`178` hộp (`53,6%`)** được giữ nguyên không sửa hình học quá ngưỡng chỉnh sửa (`kept`) qua cả dây chuyền Vòng 1 (`L1: 39`, `L2: 53`, `L3: 37`, `L4: 49`). Nếu PointPillars dự đoán ngược đầu `180°` hoặc nhầm nhãn `Car/Truck` trên bất kỳ hộp nào trong `178` hộp này mà cả 3 lượt `T → K1 → K2` cùng tin tưởng giữ nguyên (nhật ký không có dòng nào, đồng thuận IAA rất cao), hộp đó vẫn sai khi mở Gold — minh chứng trực tiếp cho bài học cốt lõi của Day 24: **đồng thuận cao giữa các lượt kiểm không đồng nghĩa với độ đúng so với Gold**.
