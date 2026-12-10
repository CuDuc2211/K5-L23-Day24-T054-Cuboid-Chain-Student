# Hồ sơ phiên làm việc · Day 24 (Nhóm T054)

- **Mã nhóm:** T054
- **Lớp:** K5-L2
- **Ngày thực hiện:** 2026-12-10
- **SEED phiên:** `T054-DAY24-20261210`
- **Nguồn danh sách frame:** 24 frame duy nhất chọn cân bằng trên 5 sequence của `Data-VF` (`sequence_01`–`sequence_05`, lưu tại `local/frames.txt`).
- **SHA256 danh sách frame (`local/frames.txt`):** `600961ce1670beb920a8c5c6fb3d57ee5d9f7ff2e5c25aaf42cc1b1197d52733`
- **Cấu hình PointPillars chung (T2):** `best_config.json` từ Day 14 (`score_thr=0.5`, `range_m=50.0`, `size_pad_m=0.1`, `voxel_size=0.16`).
- **Môi trường CVAT local:** `http://localhost:8080` · CVAT `v2.84.0` · `cvat-sdk 2.84.0`.

## 1. Bảng phần việc và lịch chuyền tay — Vòng 1

| Phần việc | Danh sách 6 frame | Tác giả (T) | Kiểm 1 (K1) | Kiểm 2 (K2) | Máy giữ task CVAT | CVAT Task ID |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L1` | `s01f05 s02f08 s03f10 s04f12 s05f06 s01f35` | `Duc` | `Van` | `Hoa` | Máy `Duc` (tại lớp) | `#36` (`DAY24-T054-L1`) |
| `L2` | `s02f20 s03f22 s04f24 s05f18 s01f45 s02f50` | `Van` | `Hoa` | `Giang` | Máy `Van` (remote) | *(Van điền sau khi tạo task)* |
| `L3` | `s03f34 s04f36 s05f30 s01f15 s02f32 s03f48` | `Hoa` | `Giang` | `Duc` | Máy `Hoa` (remote) | *(Hoa điền sau khi tạo task)* |
| `L4` | `s04f48 s05f42 s01f25 s02f40 s03f56 s04f06` | `Giang` | `Duc` | `Van` | Máy `Giang` (tại lớp) | *(Giang điền sau khi tạo task)* |

## 2. Phân vai phụ trách cố định & phương thức phối hợp

| Bí danh | Hình thức tham gia | Vai phụ trách cố định | Nhiệm vụ chính |
| :--- | :--- | :--- | :--- |
| `Duc` | Trực tiếp tại lớp | Script Lead & Điều phối kỹ thuật | Chạy `session.py`, tạo task CVAT + PointPillars, xuất snapshot, giữ `checks.py`, chạy `script_eval.py`, `bev_viz.py`, `labkit`, commit/push fork |
| `Giang` | Trực tiếp tại lớp | QA Lead (Nghiệm thu QC 5) & Đầu mối lớp | Đồng thao tác CVAT tại lớp, chốt mẫu ≥ 60 cuboid (`qc5.csv`), quét frame E5 (`qc5-frames.csv`), lập `decision.md`, ghi số Gold (`gold_report.md`), cùng `Duc` trình bày |
| `Hoa` | Từ xa (Remote) | Guideline Owner & Slide Lead | Giữ `guideline_v0.md`, tổng hợp `cr_form.csv`, cập nhật `guideline_v1.md` + changelog, thiết kế `present.pdf` (5 slide); kiểm chéo CVAT qua remote/share screen |
| `Van` | Từ xa (Remote) | Audit Lead & Theo dõi cải thiện | Gom và soát `audit_log_r1.csv`, `audit_log_r2.csv`, lập `member_report_v0.md`, `member_report_v1.md`, điền `TEAM.md`; kiểm chéo CVAT qua remote/share screen |

> **Cơ chế phối hợp 4 máy riêng (Hướng 2):** Mỗi tác giả tạo và giữ phần việc của mình trên CVAT local riêng (`Duc`: L1, `Van`: L2, `Hoa`: L3, `Giang`: L4) để chạy song song Lượt 1. Ở Lượt 2 (K1) và Lượt 3 (K2), cặp tại lớp (`Duc ↔ Giang`) đổi trực tiếp sang máy nhau; các lượt có thành viên remote (`Van`, `Hoa`) truy cập máy tác giả qua UltraViewer/AnyDesk/RustDesk (hoặc nạp bản snapshot vào máy kiểm và đối chiếu lại `box_id` về snapshot lượt trước). Snapshot CSV luôn được xuất ngay sau khi bấm Save, trước khi chuyền vai.

## 3. Nhật ký thay đổi vòng 2 (`schedule_r2.csv` & `guideline_v1.md`)

- **Lịch Vòng 2 (`ket-qua/schedule_r2.csv`):** Tạo bằng `python scripts/session.py local/frames.txt Duc Van Hoa Giang --round 2 --out ket-qua/schedule_r2.csv` (cùng SHA256 `600961ce1670beb920a8c5c6fb3d57ee5d9f7ff2e5c25aaf42cc1b1197d52733`), giữ nguyên tác giả và 6 frame mỗi phần việc, **đổi chỗ K1 và K2**:
  - `L1` (`Duc`): `Hoa (K1) → Van (K2)`
  - `L2` (`Van`): `Giang (K1) → Hoa (K2)`
  - `L3` (`Hoa`): `Duc (K1) → Giang (K2)`
  - `L4` (`Giang`): `Van (K1) → Duc (K2)`
- **Đề xuất đổi quy tắc áp dụng ở Vòng 2:** `DX-01`, `DX-02`, `DX-03` (`da_duyet` trong `ket-qua/cr_form.csv`); `DX-04` giữ `cho_duyet` để cố định ngưỡng `checks.py` giữa hai vòng.
- **Khóa bản `v1` trước QC 5:** `r2_L1_K2.csv` (`102` hộp), `r2_L2_K2.csv` (`80` hộp), `r2_L3_K2.csv` (`52` hộp), `r2_L4_K2.csv` (`79` hộp) — tổng `313` hộp (`308` hộp `≤ 50 m`, `0` cờ tồn dư trên `checks.py`).
