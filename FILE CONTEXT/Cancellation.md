### 4. File Markdown: Nghiệp vụ Huỷ phòng (Cancellation.md)

Mô tả luồng kiểm tra điều kiện thời gian 24h và tính toán hoàn tiền tự động[cite: 2].

```markdown
# Nghiệp vụ Huỷ phòng & Hoàn tiền

Hệ thống bắt buộc kiểm tra mốc 24h để quyết định trả lại tiền cọc hay thu cọc.

```mermaid
graph LR
    Guest((Guest))
    PaymentSystem((Payment System))

    subgraph Homestay Management System
        UC_Cancel([Huỷ đặt phòng])
        UC_Refund([Xử lý hoàn tiền])
        UC_Method([Chọn phương thức thanh toán])
        UC_Confirm([Xác nhận huỷ phòng])
        UC_Select([Chọn đơn đặt phòng])
        UC_Login([Đăng nhập hệ thống])
    end

    Guest --> UC_Cancel
    UC_Refund --> PaymentSystem

    UC_Cancel -.->|<<Include>>| UC_Refund
    UC_Cancel -.->|<<Include>>| UC_Method
    UC_Cancel -.->|<<Include>>| UC_Confirm
    UC_Cancel -.->|<<Include>>| UC_Select
    UC_Cancel -.->|<<Include>>| UC_Login
@enduml