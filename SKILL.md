---
name: tax-pit-annual-05qtt-finalization
description: >-
  Kích hoạt khi: Cuối năm tài chính (hạn chậm nhất ngày cuối tháng thứ 3 kể từ ngày kết thúc năm dương lịch, thường là 31/03) tổ chức chi trả thu nhập lập 05/QTT-TNCN. Hướng dẫn lập Quyết toán Thuế TNCN năm Mẫu 05/QTT-TNCN và các phụ lục 05-1BK, 05-2BK, 05-3BK; kiểm soát điều kiện ủy quyền quyết toán thay và xử lý số thuế nộp thừa hoặc còn phải nộp. Đầu ra: Tờ khai 05/QTT-TNCN kèm đủ 3 bảng kê 05-1BK, 05-2BK, 05-3BK.
---

# Lập Quyết toán Thuế TNCN năm 05/QTT-TNCN và ủy quyền quyết toán

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Repository:** `vbc-official/tax-pit-annual-05qtt-finalization`

## 1. Khi nào kích hoạt
- Cuối năm tài chính (hạn chậm nhất ngày cuối tháng thứ 3 kể từ ngày kết thúc năm dương lịch, thường là 31/03) tổ chức chi trả thu nhập lập 05/QTT-TNCN.
- Cần sàng lọc danh sách nhân viên đủ điều kiện ủy quyền cho doanh nghiệp quyết toán thay vs nhân viên phải tự đi quyết toán.
- Đối chiếu tổng chi phí tiền lương trên sổ kế toán (TK 334) với tổng thu nhập chịu thuế trên 05-1BK/QTT-TNCN.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Quản lý thuế 108/2025/QH15 về thời hạn nộp hồ sơ quyết toán thuế TNCN của tổ chức chi trả (ngày cuối tháng thứ 3) và cá nhân tự quyết toán (ngày cuối tháng thứ 4).
- Luật Thuế TNCN và các nghị quyết điều chỉnh mức giảm trừ gia cảnh áp dụng cho năm quyết toán.
- Thông tư 80/2021/TT-BTC quy định mẫu biểu 05/QTT-TNCN và các bảng kê 05-1BK, 05-2BK, 05-3BK.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tổng hợp 12 bảng lương năm** | Chi tiết thu nhập thực trả cả năm (từ 01/01 đến 31/12 theo thời điểm thực chi), các khoản bảo hiểm và thuế đã khấu trừ. |
| **Giấy ủy quyền quyết toán** | Mẫu 08/UQ-QTT-TNCN có chữ ký của các nhân viên đủ điều kiện ủy quyền. |
| **Hồ sơ người phụ thuộc** | Danh sách đăng ký người phụ thuộc thành công trong năm, ngày bắt đầu và kết thúc tính giảm trừ. |
| **Tờ khai 05/KK-TNCN 12 tháng/4 quý** | Tổng số thuế TNCN đã kê khai và đã nộp vào NSNN trong năm để đối chiếu bù trừ. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Sàng lọc điều kiện ủy quyền quyết toán thuế TNCN
  - Đủ điều kiện ủy quyền: Chỉ có thu nhập từ tiền lương tại một nơi (HĐLĐ >= 3 tháng) và đang làm việc tại thời điểm quyết toán (hoặc có thu nhập vãng lai nơi khác <= 10 triệu/tháng đã khấu trừ 10% và không yêu cầu quyết toán phần này).
  - Không đủ điều kiện ủy quyền (phải tự quyết toán và cấp chứng từ khấu trừ): Làm việc từ 2 nơi trở lên có HĐLĐ >= 3 tháng, đã nghỉ việc trước thời điểm quyết toán, hoặc có thu nhập vãng lai chưa khấu trừ đủ.

### Bước 2: Lập Bảng kê 05-1BK/QTT-TNCN (HĐLĐ >= 3 tháng)
  - Nhập toàn bộ cá nhân có HĐLĐ >= 3 tháng trong năm (kể cả người đã nghỉ việc, không phân biệt có phát sinh khấu trừ hay không).
  - Tích chọn ô 'Cá nhân ủy quyền quyết toán thay' cho nhóm đủ điều kiện; tính lại giảm trừ gia cảnh đủ 12 tháng cho cá nhân ủy quyền (kể cả tháng không có thu nhập nếu làm đủ năm).

### Bước 3: Lập Bảng kê 05-2BK/QTT-TNCN và 05-3BK/QTT-TNCN
  - Đưa toàn bộ lao động thời vụ (< 3 tháng), cộng tác viên, cá nhân không cư trú vào Bảng kê 05-2BK/QTT-TNCN.
  - Khai báo đầy đủ thông tin người phụ thuộc (họ tên, ngày sinh, MST/CCCD, quan hệ, số tháng giảm trừ) vào Bảng kê 05-3BK/QTT-TNCN.

### Bước 4: Đối chiếu tổng hợp 05/QTT-TNCN với 05/KK-TNCN và Sổ kế toán
  - Khớp tổng số thuế đã khấu trừ trong năm trên 05-1BK + 05-2BK với tổng số thuế đã kê khai trên 12 tháng/4 quý 05/KK-TNCN.
  - Xác định số thuế còn phải nộp thêm (thu của nhân viên nộp NSNN) hoặc số thuế nộp thừa (bù trừ kỳ sau hoặc hoàn trả cho nhân viên).

### Bước 5: Nộp hồ sơ và cấp chứng từ khấu trừ cho người không ủy quyền
  - Nộp Tờ khai 05/QTT-TNCN và các bảng kê qua eTax trước hạn cuối tháng 3.
  - Xuất Chứng từ khấu trừ thuế TNCN điện tử và Thư xác nhận thu nhập năm cho nhân viên không ủy quyền để họ tự quyết toán trước cuối tháng 4.

## 5. Công thức & Quy tắc kiểm soát
- Nguyên tắc tính thu nhập quyết toán TNCN: Tính theo thời điểm thực chi trả (Cash basis) từ 01/01 đến 31/12 (lương tháng 12 chi trả vào tháng 1 năm sau tính vào thu nhập năm sau).
- Cá nhân ủy quyền quyết toán thay: Giảm trừ bản thân được tính đủ 12 tháng (15,5 triệu x 12 = 186 triệu đồng/năm), người phụ thuộc tính đủ theo tháng phát sinh nghĩa vụ nuôi dưỡng.
- Tổng thuế TNCN còn phải nộp khi quyết toán = Tổng thuế phải nộp của người ủy quyền - Tổng thuế đã khấu trừ của người ủy quyền.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Đưa nhầm thu nhập của lương tháng 12 nhưng thực chi vào tháng 1 năm sau vào quyết toán năm hiện tại (nhầm với nguyên tắc dồn tích của TNDN).
- [!] Không kê khai những nhân viên có thu nhập dưới ngưỡng chịu thuế (0 đồng thuế) vào Bảng kê 05-1BK.
- [!] Cho nhân viên làm việc 2 nơi (hoặc mới chuyển công ty trong năm mà có thu nhập nơi cũ) ký giấy ủy quyền quyết toán thay.

### Checklist đầu ra bắt buộc
- [ ] Tờ khai 05/QTT-TNCN kèm đủ 3 bảng kê 05-1BK, 05-2BK, 05-3BK.
- [ ] Bộ Giấy ủy quyền quyết toán Mẫu 08/UQ-QTT-TNCN của nhân viên đủ điều kiện.
- [ ] Bảng đối chiếu 3 bên: Chi phí lương TK 334 - Tổng 05/KK-TNCN các kỳ - Quyết toán 05/QTT-TNCN.
- [ ] Chứng từ khấu trừ thuế TNCN điện tử đã cấp cho nhóm nhân viên tự quyết toán.
