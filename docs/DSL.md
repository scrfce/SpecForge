# DSL CampusForge

Грамматика построена вручную. Ключевые конструкции: `forge`, `entity`, `machine`, `state`, `from A to B on event`, `rule`, `invariant`.

```text
forge Name { entity User { id: text; } machine Booking {
 state Draft; state Pending; from Draft to Pending on submit;
} rule R-001 role Student can request Booking; invariant I-001 Booking.finish > Booking.start; }
```

Лексер выделяет идентификаторы, числа и служебные символы. Рекурсивный спуск собирает диагностики вида line/column и после ошибки пропускает токены до `;` или `}`. Семантический слой проверяет ссылки состояний и недостижимость.
