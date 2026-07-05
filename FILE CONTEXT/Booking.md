# Nghiệp vụ Đặt/Tạo phòng & Dịch vụ

Sơ đồ dưới đây mô tả luồng đặt phòng, lọc dịch vụ và thanh toán cọc qua hệ thống.

```plantuml
@startuml
left to right direction
skinparam monochrome true
skinparam shadowing false
skinparam packageStyle package

actor "Guest" as Guest
actor "Homestay manager" as Manager
actor "Payment System" as PaymentSystem

package "Homestay Management" {
    usecase "Đăng nhập hệ thống" as UC_Login
    usecase "Đặt phòng & Dịch vụ" as UC_Book_Room
    usecase "Tìm kiếm phòng thời gian thực" as UC_Search_Room
    usecase "Tạo đơn đặt phòng" as UC_Make_Booking
    usecase "Thanh toán tiền cọc" as UC_Make_Payment
    usecase "Lọc theo loại hình lưu trú" as UC_Filter_Type
    usecase "Chọn gói dịch vụ bổ sung" as UC_Select_Services
}

Guest -- UC_Book_Room
Guest -- UC_Search_Room
UC_Book_Room -- Manager
UC_Make_Payment -- PaymentSystem

UC_Book_Room ..> UC_Search_Room : Include
UC_Book_Room ..> UC_Make_Booking : Include
UC_Book_Room ..> UC_Make_Payment : Include
UC_Make_Booking ..> UC_Login : Include

UC_Filter_Type ..> UC_Search_Room : Extend
UC_Select_Services ..> UC_Book_Room : Extend
@enduml