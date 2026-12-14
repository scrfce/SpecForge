# SpecForge — практическая работа

**Студент:** Максим Шабалин  
**Группа:** ИСП431  
**Тема:** локальное управление бронированием учебных аудиторий

## Запуск

Требуется Python 3.11+. Зависимостей нет.

```text
python main.py demo
python main.py parse data/campus.sf
python main.py tests
python main.py trace
python main.py impact CR-001
python main.py report
```

После `demo` создаётся SQLite база в `data/specforge.db`, выполняются 60 тестов и генерируется `data/report.html`.

## Структура

- `specforge/dsl.py` — собственный лексер и рекурсивный спуск с восстановлением ошибок.
- `specforge/engine.py` — семантический анализ, state machine и интерпретация сценариев.
- `specforge/store.py` — SQLite, версии, трассируемость и результаты прогонов.
- `specforge/impact.py` — hash based граф зависимостей и минимальный impact analysis.
- `specforge/generator.py` — 20 сценарных, 20 граничных и 20 генеративных тестов.
- `data/campus.sf` — демонстрационная DSL спецификация.
- `docs/` — SRS, DSL, UML и алгоритмы.

Приложение полностью офлайн и использует только стандартную библиотеку Python.
