# Memo Quyết định Nghiệm thu QC 5 · Nhóm T054

- **Phiên bản lô khóa kiểm:** Bản nhãn `v1` (`ket-qua/snapshots/r2_L1_K2.csv`…`r2_L4_K2.csv`, tổng `313` cuboid, gồm `308` cuboid trong `≤ 50 m`) · `ket-qua/guideline_v1.md` · `ket-qua/schedule_r2.csv`
- **QA Lead ký nghiệm thu:** `Giang` (đối chiếu độc lập cùng `Duc`, `Van`, `Hoa`)
- **Seed bốc mẫu ngẫu nhiên:** `24054` (chạy qua `local/run_qc5_verify.py` trên bản `v1` đã khóa)
- **Phạm vi kiểm:** Toàn bộ 4 phần việc `L1–L4` (`24` frame), bán kính ngang `≤ 50 m`.

## 1. Tổng hợp kết quả từ `ket-qua/qc5.csv` và `ket-qua/qc5-frames.csv`

| Hạng mục kiểm soát | Yêu cầu tối thiểu (Mục 8.5) | Thực tế nhóm T054 | Trạng thái |
| :--- | :---: | :---: | :---: |
| Tổng cuboid mẫu duy nhất trong `50 m` (`qc5.csv`) | `≥ 60` hộp | **`64` hộp** (`L1: 16`, `L2: 16`, `L3: 16`, `L4: 16`) | Đạt |
| Hạn ngạch xe cỡ lớn (`Truck` / `Bus`) | `≥ 1` hộp (nếu có) | **`5` hộp** (`Bus` & `Truck`) | Đạt |
| Độ phủ dải khoảng cách (`≤ 30 m` / `30–50 m`) | Có cả hai dải | **`29` hộp `≤ 30 m`** · **`35` hộp `30–50 m`** | Đạt |
| Số lỗi **nặng** trong mẫu cuboid | `0` | **`0 / 64`** (`0,00%`) | Đạt |
| Số lỗi **chính** trong mẫu cuboid | `≤ 5%` | **`0 / 64`** (`0,00%`, Wilson 95%: `0,00% – 5,66%`) | Đạt |
| Số lỗi **nhẹ** trong mẫu cuboid | Ghi nhận | **`0 / 64`** (`0,00%`) | Đạt |
| Số ca chờ phân xử (`ambiguous_pending=yes`) | `0` | **`0 / 64`** | Đạt |
| Số frame đã quét `E5` (`qc5-frames.csv`) | `≥ 1`/phần (`≥ 4` frame) | **`8` frame** (`2`/phần việc, ưu tiên frame thưa) | Đạt |
| Số frame có `E5` **nặng** (`≤ 30 m`) đã xác minh | `0` | **`0 / 8` frame** | Đạt |

## 2. Áp dụng 6 bước quyết định (khớp `docs/qc5.html`)

1. Lỗi nặng trong mẫu (`0`) hoặc `E5` nặng đã xác minh ở lượt quét (`0/8`)? → **Không** (không kích hoạt `Rework`).
2. Số liệu mâu thuẫn, ngoài phạm vi `50 m` hoặc thiếu thông tin bắt buộc? → **Không** (cả 64 hộp khớp `r2_*_K2.csv`, khoảng cách `≤ 50 m`).
3. Thiếu hạn ngạch mẫu cuboid (`< 60` hoặc `< 10`/phần)? → **Không** (`64` hộp, `16`/phần, `5` Truck/Bus, `35` hộp `30–50 m`).
4. Tỷ lệ lỗi chính `> 5%` (`0 / 64 = 0,00%`)? → **Không**.
5. Quét chưa đủ danh sách frame (`8/8`) hoặc còn ca `ambiguous_pending=yes` (`0`)? → **Không**.
6. Bước cuối → **QUYẾT ĐỊNH LÔ: `Release`** *(đủ điều kiện bàn giao bản `v1` để Coach đối chiếu Gold ẩn)*.

## 3. Lưu ý thống kê & rủi ro tồn dư (Mục 8.5)

- Với cỡ mẫu `n = 64`, kết quả `0/64` lỗi chính có khoảng tin cậy **Wilson 95% là `[0,00%, 5,66%]`** — cận trên `5,66%` vẫn hơi vượt ngưỡng `5%` do kích thước mẫu nhỏ; muốn khẳng định chặt hơn ở mức ý nghĩa 95% cần tăng cỡ mẫu hoặc áp dụng kế hoạch lấy mẫu theo ISO 2859-1 (AQL).
- Kiểm định hình học LiDAR đã xác nhận `0` cờ tồn dư trên `checks.py` và sai số đáy `≤ 0,20 m` trên toàn bộ `64/64` hộp mẫu. Trước khi giao khách hàng thực tế, khuyến nghị rà soát thêm bằng mắt trên ảnh camera đối với các xe đỗ xa `30–50 m` để loại trừ hoàn toàn nguy cơ ngược đầu `180°` hoặc thiếu vật che khuất sâu (`E5`).

- **Người ký quyết định:** `Giang` (QA Lead) · **Xác nhận:** `Duc`, `Van`, `Hoa` · **Ngày:** `2026-12-10`.
