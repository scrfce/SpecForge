# UML

## Компоненты

```mermaid
flowchart LR
 UI[CLI] --> P[Lexer + Parser]
 P --> V[Semantic Validator]
 V --> E[Interpreter]
 E --> DB[(SQLite)]
 DB --> T[Traceability]
 DB --> I[Impact Analysis]
 DB --> R[HTML Report]
```

## Доменная модель

```mermaid
classDiagram
 User "1" --> "*" Booking
 Room "1" --> "*" Booking
 Booking --> Request
 Request --> Approval
 Room --> Equipment
 Booking --> CalendarSlot
 Booking --> AuditEvent
 Department --> Course
```
