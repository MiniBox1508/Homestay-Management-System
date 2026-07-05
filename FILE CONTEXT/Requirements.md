# Homestay Management System - Requirements

## 1. Đặt vấn đề
Hệ thống Quản lý Homestay là một giải pháp phần mềm tối ưu hóa hoạt động của các cơ sở homestay, từ tương tác với khách đến bảo trì hàng ngày thông qua một cổng thông tin tập trung[cite: 2].

## 2. Yêu cầu chức năng (Functional Requirements)
* **Hỗ trợ lưu trú đa dạng:** Đặt phòng riêng, phòng chung, villa theo số lượng người[cite: 2].
* **Tìm kiếm & Đặt phòng:** Tra cứu phòng trống theo thời gian thực[cite: 2].
* **Tra cứu thông tin:** Quản lý xem hồ sơ, lịch sử lưu trú của khách[cite: 2].
* **Hủy phòng & Hoàn tiền:** Hoàn 100% nếu hủy trước 24h; chỉ hoàn tiền phòng (mất cọc) nếu hủy dưới 24h[cite: 2].
* **Thông báo tự động:** Gửi thông báo trước 48h và 36h cho khách và chủ nhà[cite: 2].
* **Quản lý dọn dẹp:** Nhân viên cập nhật trạng thái vệ sinh phòng[cite: 2].
* **Dịch vụ bổ sung:** Đặt đồ ăn, tiện nghi BBQ, thuê xe máy và tính phí tự động vào hóa đơn[cite: 2].
* **Thanh toán tích hợp:** Hỗ trợ VNPay, thẻ, ví điện tử; tổng hợp công thức `[Tiền phòng] + [Phí dịch vụ] - [Tiền cọc]`[cite: 2].

## 3. Yêu cầu phi chức năng (Non-functional)
* **Bảo mật:** Mã hóa thông tin cá nhân và dữ liệu thanh toán[cite: 2].
* **Hiệu năng:** Tốc độ phản hồi < 3 giây, chịu tải 100 users đồng thời[cite: 2].
* **Tính chính xác:** Tránh tuyệt đối lỗi Overbooking[cite: 2].

## 4. Yêu cầu nghiệp vụ
* Giảm 40% thời gian xử lý thủ công[cite: 2].
* Tăng 20% doanh thu từ dịch vụ bổ sung[cite: 2].
* Minh bạch tài chính 100%[cite: 2].