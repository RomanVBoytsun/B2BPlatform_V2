# Доменная модель

Доменная модель описывает предметные области платформы, границы Bounded Context, владение данными, агрегаты, инварианты, команды, события и межконтекстные контракты.

## Текущее состояние

- Identity & Employment и Authority & Access — два явно определённых Bounded Context.
- Остальные доменные области из паспортов DP-01–27 являются кандидатами для дальнейшей проверки; само наличие паспорта не утверждает отдельный Bounded Context или микросервис.
- Общая Context Map остаётся рабочей моделью до завершения проверки отношений между контекстами, владельцев данных и Published Language.
- Физическая декомпозиция сервисов выполняется после проверки доменных границ и не выводится напрямую из функциональных блоков или типов договоров.

## Методика

- [Стандарт DDD и определения сервисных границ](00-ddd-design-standard.md).
- [Шаблон паспорта Bounded Context](context-template.md).
- [Рабочая Context Map](01-context-map-draft.md).
- [Логическая декомпозиция CT-001–015](18-ddd-context-decomposition.md).
- [Паспорта доменных областей DP-01–27](19-ddd-domain-passports.md).
- [Направленные межконтекстные контракты](20-ddd-directed-contracts.md).
- [Оценка границ и блокеров](21-ddd-boundary-assessment.md), [решения по блокерам](22-ddd-blocker-resolution.md), [проверка блокеров](23-ddd-blocker-verification.md).
- [Реестр технических проверок](24-ddd-verification-register.md).

## Организационная и договорная модель

- [Типы договоров CT-001–015](02-contract-types.md).
- [Организационная модель](03-organizational-model.md).
- [Терминология договорной модели](04-contract-terminology.md).
- [CT-001 — договор присоединения](05-joining-contract.md).
- [Способы подписания](06-contract-signing.md).
- [CT-014 — ИТ-аутсорсинг](07-it-outsourcing-contract.md).
- [CT-015 — сопровождение продуктов 1С](08-onec-support-contract.md).
- [Общая модель Owner Business](09-owner-business-common-model.md).
- [Группы хозяйственных договоров](10-transport-contract-group.md), [11 — ремонт и обслуживание](11-wagon-maintenance-contract-group.md), [12 — управление вагонным парком](12-wagon-fleet-contract-group.md), [13 — отстой и выбытие](13-wagon-storage-disposal-contract-group.md).
- [Унифицированная модель договоров](14-unified-contract-model.md), [применимость](15-unified-model-applicability.md), [матрица доменов](16-cross-contract-domain-matrix.md), [владение данными и источники истины](17-data-ownership-source-of-truth.md).

## Трассируемость и проверка полноты

- [Сквозная трассировка требований](25-cross-contract-traceability.md).
- [Проверка трассировки](26-traceability-verification.md) и [семантическая проверка](27-semantic-traceability-review.md).
- [Сопоставление требований и сценариев](28-requirement-uc-audit.md), [реестр UC](29-uc-registry-review.md), [паспорта UC](30-uc-passports-original.md), [31 — IT-аутсорсинг](31-uc-passports-it-outsourcing.md), [32 — специализированные сценарии](32-uc-passports-specialized.md).
- [Проверка приложений](34-uc-appendix-audit.md).
- [Комплексный обзор](35-comprehensive-review.md), [критерии приёмки](36-rv-acceptance-criteria.md), [план доказательств](37-ev-evidence-plan.md), [реестр несоответствий](38-fnd-register.md), [первичные результаты](39-ev-initial-results.md).
- [Трассировка CT-001](joining-contract-traceability/README.md) и [CT-014](contexts/it-outsourcing/traceability.md).

## Функциональная модель и прототип

- [Границы прототипа](40-prototype-scope.md).
- [Технический проект прототипа](../41-prototype-technical-design.md).
- [Функциональная карта: прототип и полная версия](../42-functional-coverage.md).
- [Детализация функциональности договоров](43-contract-management-coverage.md).
- [Нумераторы](44-numbering-management.md), [шаблоны документов](45-document-template-management.md), [пользователи, роли и разрешения](46-users-roles-permissions.md), [уведомления и чаты](47-notifications-and-chat.md), [задачи, почта и календарь](48-tasks-mail-calendar.md), [справочники](49-reference-data-management.md), [интеграции](50-integration-management.md).
- [Функциональная группировка 51 блока](51-functional-grouping-and-coverage.md), [модульная функциональная архитектура](52-modular-functional-architecture.md), [приоритеты P1–P4](53-functional-priorities.md), [функциональный состав прототипа P1](54-prototype-functional-scope.md), [дорожная карта разработки прототипа](55-prototype-development-roadmap.md).
- [Трассировка функциональных блоков к доменным областям](56-functional-domain-traceability.md).

## Связанные области архитектуры

- [Бизнес-процессы](../03-business-processes/README.md).
- [Модели состояний](../04-state-models/README.md).
- [Взаимодействия](../05-interactions/README.md).
- [Модель данных](../06-data-model/README.md).
- [Модель безопасности](../07-security-model/README.md).
- [Архитектурные решения](../08-adr/README.md).

[К архитектуре](../README.md)
