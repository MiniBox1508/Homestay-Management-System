### 5. File Markdown: Nghiệp vụ Check-in (CheckIn.md)

Quản lý việc nhận phòng của khách có đặt trước và khách vãng lai (Walk-in)[cite: 1, 2].

```markdown
# Nghiệp vụ Check-in

Quy trình xác thực thông tin và chuyển trạng thái phòng vật lý sang trạng thái đang có khách sử dụng.

```mermaid
graph LR
    Actor((Actor))

    subgraph Homestay Management System
        UC1([Checkin With Reservation])
        UC2([Walkin Checkin])
        UC3([Process Checkin])
        UC4([Checkin Available Rooms])
        UC5([Enter Checkin Information])
        UC6([Validate Checkin Information])
        UC7([Assign Room Number])
        UC8([Update Room State])
    end

    Actor --> UC1
    Actor --> UC2

    UC1 --> UC3
    UC2 --> UC3

    UC2 -.->|<<Include>>| UC4
    UC2 -.->|<<Include>>| UC5

    UC3 -.->|<<Include>>| UC6
    UC3 -.->|<<Include>>| UC7
    UC3 -.->|<<Include>>| UC8
    @enduml