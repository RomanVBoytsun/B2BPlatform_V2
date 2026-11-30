# DDD Context Map — Draft v0.1

![Контексты](../diagrams/context-map.svg)

| Контекст | Ответственность | Область |
|---|---|---|
| Identity & Access | Person, Account, Employment, назначения | Центральная |
| Organization Registry | Сопоставление организаций | Центральная |
| Joining Contracts | Присоединение | Владелец |
| Tenant Lifecycle | Создание, блокировка, миграции, удаление | Центральная |
| Contract Access | Индивидуальные Grant | Центральная |
| Cross-Tenant Access | Гостевые заявки | Центральная |
| Contractor Directory | Локальные карточки | Тенант |
| Service Contracts | Договоры, Entitlement | Тенант |
| Audit / Observability | Аудит и телеметрия | Общая инфраструктура |
| Logistics | Логистика | Post-MVP |

Документы первоначально предложены внутри Service Contracts. Формальные отношения upstream/downstream и Published Language предстоит определить. Основание §12 и приложения A–H.
