### 6. File Markdown: Nghiệp vụ Check-out (CheckOut.md)

Xử lý tính toán công thức hóa đơn và thông báo cho bộ phận dọn dẹp[cite: 1, 2].

```markdown
# Nghiệp vụ Check-out

Xử lý thanh toán số dư hóa đơn cuối cùng và đổi trạng thái phòng về "Cần dọn dẹp".

```mermaid
graph LR
    Staff((Staff))
    CleaningStaff((Cleaning Staff))
    Receptionists((Receptionists))
    Customer((Customer))
    BankSystem((Bank System))

    CleaningStaff --> Staff
    Receptionists --> Staff

    subgraph Homestay Management System
        UC_ReceiveNotif([Receive Checkout Notification])
        UC_ProcessCheckout([Process Checkout])
        UC_UpdateRoom([Update Room State])
        UC_ProcessPayment([Process Final Payment])
        UC_CalcCharges([Calculate Extra Charges])
        UC_SelectMethod([Select Payment Method])
        UC_EnterInfo([Enter Payment Method's Information])
    end

    CleaningStaff --> UC_ReceiveNotif
    Receptionists --> UC_ProcessCheckout
    Customer --> UC_ProcessCheckout
    Customer --> UC_SelectMethod
    Customer --> UC_EnterInfo
    BankSystem --> UC_ProcessPayment

    UC_ProcessCheckout -.->|<<Include>>| UC_UpdateRoom
    UC_ProcessCheckout -.->|<<Include>>| UC_ProcessPayment
    UC_ProcessCheckout -.->|<<Include>>| UC_CalcCharges
    UC_UpdateRoom -.->|<<Include>>| UC_ReceiveNotif

    UC_SelectMethod -.->|<<Extend>>| UC_ProcessPayment
    UC_EnterInfo -.->|<<Extend>>| UC_ProcessPayment
@enduml