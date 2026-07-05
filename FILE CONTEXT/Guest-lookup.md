### 7. File Markdown: Nghiệp vụ Tìm khách (GuestLookup.md)

Nghiệp vụ dành riêng cho cấp quản lý để tra cứu và chăm sóc khách hàng[cite: 1, 2].

```markdown
# Nghiệp vụ Tìm khách & Đặt phòng

Giúp Chủ nhà/Quản lý tìm kiếm lịch sử lưu trú để cung cấp các ưu đãi cá nhân hóa.

```plantuml
@startuml
left to right direction
skinparam monochrome true
skinparam shadowing false
skinparam packageStyle package

actor "Homestay manager" as Manager

package "Homestay Management" {
    usecase "Tra cứu thông tin khách & đặt phòng" as UC_Find_Guest
    usecase "Tìm theo tên hoặc mã khách" as UC_Search_By_Name
    usecase "Tìm theo ngày trên lịch" as UC_Search_By_Date
    usecase "Xem lịch sử lưu trú & ghi chú cá nhân hóa" as UC_View_History
    usecase "Đăng nhập hệ thống" as UC_Login
}

Manager -- UC_Find_Guest

UC_Find_Guest ..> UC_View_History : Include
UC_Find_Guest ..> UC_Login : Include

UC_Search_By_Name ..> UC_Find_Guest : Extend
UC_Search_By_Date ..> UC_Find_Guest : Extend
@enduml