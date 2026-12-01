# DDD Context Map — Draft v0.1

![Текущая концептуальная схема контекстов](../diagrams/context-map.svg)

> Схема ниже — ранняя концептуальная иллюстрация, не полноценная DDD Context Map и не схема микросервисов. Последовательные блоки не обозначают поток вызовов или зависимости между контекстами. Новая [схема предполагаемых сервисных границ](../diagrams/service-target-concept.svg) также является предварительной и не заменяет определение bounded contexts.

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
