# Homestay Management System - Design

## 1. Kiến trúc hệ thống
* **Kiến trúc:** Nguyên khối (Monolithic Architecture) kết hợp mô hình MVT (Model - View - Template)[cite: 1].
* **Backend:** Python & Django Framework (Sử dụng Django Admin phân quyền)[cite: 1].
* **Cơ sở dữ liệu:** SQLite (Tối ưu cho hệ thống dưới 100 concurrent users)[cite: 1].
* **Frontend:** HTML5, CSS3, Bootstrap 5, Django Templates[cite: 1].
* **Tích hợp:** VNPay API cho thanh toán và hoàn tiền[cite: 1].

## 2. Thiết kế Cơ sở dữ liệu (Models)
* **Room:** Mã phòng, Loại hình, Sức chứa, Đơn giá, Trạng thái[cite: 1].
* **Guest:** Hồ sơ khách hàng, liên hệ, lịch sử booking[cite: 1].
* **Service:** Dịch vụ bổ sung, Đơn giá, Loại tính phí[cite: 1].
* **Booking:** Liên kết Room, Guest, Service; Thời gian check-in/out, Trạng thái, Tiền cọc[cite: 1].

## 3. Giao diện (UI)
* Thiết kế Responsive Design chuẩn Bootstrap 5[cite: 1].
* Giao diện Admin có "Thao tác một chạm" (Toggle Switches) cho nhân viên dọn dẹp và dịch vụ[cite: 1].