# Трассируемость CT-001

Сформировано из [traceability.json](traceability.json). Групповые связи предварительные; индивидуальные записи сопоставляются поэтапно. Частичное сопоставление источника и сценария не означает подтверждённое покрытие или успешную проверку.

| Группа | Правила | Область | Источник-кандидат | UC / сценарии | PoC-кандидат | ADR-кандидат |
|---|---|---|---|---|---|---|
| TG-01 | JC-01–30 | Основная модель и регистрация | §3–5, B.1 | UC-01/02, UC-13 | PoC-2, PoC-6 | ADR-003, ADR-014 |
| TG-02 | JC-31–60 | Продление и замена | §3; договорная модель | UC-01/02 | PoC-2, PoC-7 | ADR-003, ADR-018 |
| TG-03 | JC-61–90 | Прекращение | §9–11, G, H | UC-10, UC-17–19 | PoC-3, PoC-7 | ADR-002, ADR-018 |
| TG-04 | JC-91–120 | Реактивация | §10–11, C | UC-16, UC-18/20 | PoC-4, PoC-7 | ADR-004, ADR-021 |
| TG-05 | JC-121–170 | Полномочия и юридические факты | §3, §6, D, G | UC-01/02, UC-03/16 | PoC-3, PoC-8 | ADR-015, ADR-017 |
| TG-06 | JC-171–190 | Поздняя пролонгация | §3, §10 | UC-01/02, UC-18 | PoC-7 | ADR-018, ADR-021 |
| TG-07 | JC-191–215 | Отмена подключения | B.1, §10–11 | UC-01/02 | PoC-2 | ADR-003 |
| TG-08 | JC-216–240 | Отмена реактивации | §10–11 | UC-18 | PoC-4, PoC-7 | ADR-021 |
| TG-09 | JC-241–270 | Корректировка фактов | A, G | UC-13/14 | PoC-6, PoC-8 | ADR-020 |
| TG-10 | JC-271–300 | Повторная проверка | §3, G | UC-01/02, UC-17 | PoC-3, PoC-7 | ADR-002, ADR-017 |
| TG-11 | JC-301–330 | Совместимость состояний | §10–11, D, G | UC-17–20 | PoC-2, PoC-7 | ADR-018, ADR-021 |
| TG-12 | JC-331–360 | Вывод из эксплуатации | §11, H.2–3 | UC-19/20 | PoC-4, PoC-7 (смежные) | ADR-018, ADR-021 |
| TG-13 | JC-361–380 | Первичный администратор | §6, B, C | UC-03/16 | PoC-2, PoC-3, PoC-6 | ADR-015 |
| TG-14 | JC-381–400 | Доступ к документам | §11, D, H | UC-19/20 | UC-19/20: приёмка, не отдельный PoC | ADR-007, ADR-018 |
| TG-15 | JC-401–430 | Нормативы | §11, H | UC-19/20 | UC-19/20: приёмка | ADR-007, ADR-018 |
| TG-16 | JC-431–460 | Доменные события | §19–23, G | UC-01/02, UC-17–20 | PoC-2, PoC-7, PoC-8 (кандидаты) | ADR-009–011 |
| TG-17 | JC-461–490 | Трассируемость | §18–23 | TR-P01–14 | PoC-1–8: применимость | ADR-001–021: зависимости |
| TG-18 | JC-491–510 | DDD-паспорт | Регламент DDD; §23 | DDD-P01–10 | Применимость согласно §23 | Сервисная граница открыта |

## Индивидуальные записи

| Правило | Группа | Архитектура | Покрытие | Проверка |
|---|---|---|---|---|
| JC-01 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-02 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-03 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-04 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-05 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-06 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-07 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-08 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-09 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-10 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-11 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-12 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-13 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-14 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-15 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-16 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-17 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-18 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-19 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-20 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-21 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-22 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-23 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-24 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-25 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-26 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-27 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-28 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-29 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-30 | TG-01 | Accepted (Согласовано) | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-31 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-32 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-33 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-34 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-35 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-36 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-37 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-38 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-39 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-40 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-41 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-42 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-43 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-44 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-45 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-46 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-47 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-48 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-49 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-50 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-51 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-52 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-53 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-54 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-55 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-56 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-57 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-58 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-59 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-60 | TG-02 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-61 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-62 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-63 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-64 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-65 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-66 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-67 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-68 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-69 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-70 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-71 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-72 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-73 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-74 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-75 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-76 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-77 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-78 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-79 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-80 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-81 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-82 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-83 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-84 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-85 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-86 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-87 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-88 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-89 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-90 | TG-03 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-91 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-92 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-93 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-94 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-95 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-96 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-97 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-98 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-99 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-100 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-101 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-102 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-103 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-104 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-105 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-106 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-107 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-108 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-109 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-110 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-111 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-112 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-113 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-114 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-115 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-116 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-117 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-118 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-119 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-120 | TG-04 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-121 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-122 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-123 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-124 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-125 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-126 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-127 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-128 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-129 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-130 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-131 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-132 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-133 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-134 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-135 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-136 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-137 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-138 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-139 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-140 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-141 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-142 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-143 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-144 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-145 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-146 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-147 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-148 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-149 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-150 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-151 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-152 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-153 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-154 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-155 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-156 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-157 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-158 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-159 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-160 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-161 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-162 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-163 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-164 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-165 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-166 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-167 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-168 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-169 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-170 | TG-05 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-171 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-172 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-173 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-174 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-175 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-176 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-177 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-178 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-179 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-180 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-181 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-182 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-183 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-184 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-185 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-186 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-187 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-188 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-189 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-190 | TG-06 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-191 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-192 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-193 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-194 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-195 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-196 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-197 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-198 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-199 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-200 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-201 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-202 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-203 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-204 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-205 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-206 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-207 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-208 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-209 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-210 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-211 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-212 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-213 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-214 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-215 | TG-07 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-216 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-217 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-218 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-219 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-220 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-221 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-222 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-223 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-224 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-225 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-226 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-227 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-228 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-229 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-230 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-231 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-232 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-233 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-234 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-235 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-236 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-237 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-238 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-239 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-240 | TG-08 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-241 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-242 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-243 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-244 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-245 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-246 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-247 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-248 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-249 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-250 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-251 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-252 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-253 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-254 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-255 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-256 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-257 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-258 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-259 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-260 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-261 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-262 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-263 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-264 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-265 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-266 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-267 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-268 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-269 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-270 | TG-09 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-271 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-272 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-273 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-274 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-275 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-276 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-277 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-278 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-279 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-280 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-281 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-282 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-283 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-284 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-285 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-286 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-287 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-288 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-289 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-290 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-291 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-292 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-293 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-294 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-295 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-296 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-297 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-298 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-299 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-300 | TG-10 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-301 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-302 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-303 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-304 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-305 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-306 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-307 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-308 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-309 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-310 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-311 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-312 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-313 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-314 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-315 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-316 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-317 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-318 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-319 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-320 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-321 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-322 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-323 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-324 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-325 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-326 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-327 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-328 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-329 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-330 | TG-11 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-331 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-332 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-333 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-334 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-335 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-336 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-337 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-338 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-339 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-340 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-341 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-342 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-343 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-344 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-345 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-346 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-347 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-348 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-349 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-350 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-351 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-352 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-353 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-354 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-355 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-356 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-357 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-358 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-359 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-360 | TG-12 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-361 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-362 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-363 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-364 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-365 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-366 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-367 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-368 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-369 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-370 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-371 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-372 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-373 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-374 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-375 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-376 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-377 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-378 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-379 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-380 | TG-13 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-381 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-382 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-383 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-384 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-385 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-386 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-387 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-388 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-389 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-390 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-391 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-392 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-393 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-394 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-395 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-396 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-397 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-398 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-399 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-400 | TG-14 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-401 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-402 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-403 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-404 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-405 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-406 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-407 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-408 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-409 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-410 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-411 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-412 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-413 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-414 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-415 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-416 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-417 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-418 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-419 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-420 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-421 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-422 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-423 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-424 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-425 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-426 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-427 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-428 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-429 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-430 | TG-15 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-431 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-432 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-433 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-434 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-435 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-436 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-437 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-438 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-439 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-440 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-441 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-442 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-443 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-444 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-445 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-446 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-447 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-448 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-449 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-450 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-451 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-452 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-453 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-454 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-455 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-456 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-457 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-458 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-459 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-460 | TG-16 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-461 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-462 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-463 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-464 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-465 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-466 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-467 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-468 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-469 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-470 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-471 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-472 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-473 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-474 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-475 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-476 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-477 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-478 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-479 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-480 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-481 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-482 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-483 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-484 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-485 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-486 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-487 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-488 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-489 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-490 | TG-17 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-491 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-492 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-493 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-494 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-495 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-496 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-497 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-498 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-499 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-500 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-501 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-502 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-503 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-504 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-505 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-506 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-507 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-508 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-509 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-510 | TG-18 | Accepted (Согласовано) | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
