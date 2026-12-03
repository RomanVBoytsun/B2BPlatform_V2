# Доменная модель

DDD: границы доменных контекстов, ответственность, связи и Context Map.

Статус карты: Draft (Черновик) v0.1; требуется переработка Context Map, определение bounded contexts, владения данными и отношений между контекстами.

[Предварительная схема сервисов платформы](../diagrams/service-target-concept.svg) служит ориентиром по архитектурным контурам, но не заменяет DDD Context Map.

[К разделу архитектуры](../README.md)

[Context Map — Draft (Черновик)](01-context-map-draft.md)

## Регламент проектирования

- [Стандарт DDD и определения сервисных границ](00-ddd-design-standard.md) — согласован 1 декабря 2026 года.
- [Шаблон паспорта Bounded Context](context-template.md) — единая структура проработки.
- [Context Map](01-context-map-draft.md) — согласованные границы и предварительные предложения с явным разграничением статусов.

## Договорная модель

[Реестр типов договоров](02-contract-types.md) — согласованная классификация: 15 типов в 7 функциональных группах. Детализация доменных границ и договорных полномочий продолжается.

[Организационная модель OM-01–OM-09](03-organizational-model.md) — согласована; OQ-CT-01 закрыт.

[Терминология договорной модели](04-contract-terminology.md) — Accepted (Согласовано).

[CT-001 — Договор присоединения](05-joining-contract.md) — вариант Б и JC-01–JC-510 согласованы. Актуальные результаты аудитов, трассировка и технические решения: [единое оглавление CT-001](joining-contract-traceability/README.md).

[Способы подписания договоров](06-contract-signing.md) — SM-01–SM-03 и матрица применимости согласованы.

В [модели подписания](06-contract-signing.md) согласованы вариант Б (ПЭП + УКЭП, расширяемость для УНЭП) и ES-01–ES-10.

Уточнение [ES-11–ES-15](06-contract-signing.md): двусторонние договоры на портале, дополнительные соглашения и соглашения о расторжении подписываются исключительно УКЭП; применение ПЭП для других документов согласуется отдельно.

[Модель юридических и внутренних полномочий](../07-security-model/02-authority-delegation.md) — AUTH-01–AUTH-15, вариант Б.

[Root Authority](../07-security-model/03-root-authority.md) и [подключение Клиента — вариант Б](../03-business-processes/02-client-onboarding.md) — согласованные правила ответственности.

[Authority Bootstrap](../07-security-model/04-authority-bootstrap.md) — BOOT-01–BOOT-12.

[Разделение обязанностей Владельца](../07-security-model/05-separation-of-duties.md) — согласованные SOD-01–SOD-12.

[Критические операции Владельца](../07-security-model/06-critical-operations.md) — CRIT-01–CRIT-15.

[Технический корень доверия](../07-security-model/07-technical-root-of-trust.md) — TRUST-01–TRUST-15.

[Secrets Management](../07-security-model/08-secrets-management.md) — SEC-01–SEC-20; не определяет самостоятельный bounded context или сервис.

[Key Management](../07-security-model/09-key-management.md) — KEY-01–KEY-20; функциональная область, не утверждённый самостоятельный сервис.

[Service Identity](../07-security-model/10-service-identity.md) — согласованная функциональная модель, не решение о самостоятельном bounded context или микросервисе.

[Trusted Deployment](../07-security-model/11-trusted-deployment.md) — функциональная область, не утверждённый bounded context или микросервис.

[Independent Audit](../07-security-model/12-independent-audit.md) — AUD-01–AUD-25, функциональная модель без утверждения отдельного сервиса.

[Representation Policy](../07-security-model/16-representation-policy.md) — структурированная модель юридического представительства; границы агрегатов и сервисов открыты.

[Management Change](../07-security-model/17-management-change.md) — дифференцированная актуализация полномочий; границы агрегатов открыты.

[Power of Attorney Lifecycle](../07-security-model/18-power-of-attorney-lifecycle.md) — функциональная модель МЧД; агрегаты и владение данными открыты.

[IAD Lifecycle](../07-security-model/19-iad-lifecycle.md) — функциональная модель внутреннего делегирования; агрегаты, владение данными и границы сервисов открыты.

[Internal Approval & Signing](../07-security-model/20-internal-approval-signing.md) — функциональная модель маршрутов; агрегаты и границы сервисов открыты.

[JC-331–JC-360](05-joining-contract.md): AUD-09 — управляемый вывод из эксплуатации.

[JC-361–JC-380](05-joining-contract.md): AUD-10 — первичное назначение администратора.

[JC-381–JC-400](05-joining-contract.md): AUD-11 — доступ бывшего Пользователя к документам.

[JC-401–JC-430](05-joining-contract.md): AUD-12 — нормативы выгрузки и архивирования.

[JC-431–JC-460](05-joining-contract.md): AUD-13 — согласованность доменных событий.

[JC-461–JC-490](05-joining-contract.md): AUD-14 — [трассируемость требований и PoC](joining-contract-traceability/README.md); 

[JC-491–JC-510](05-joining-contract.md): AUD-15 — [DDD-паспорт Joining Contracts](contexts/joining-contracts/README.md), Draft (Черновик); 

AUD-16 — [контекстный справочник статусов](joining-contract-statuses.md); закрыт; текстовое и графическое оформление проверено. AUD-17 закрыт: 109/109 изображений, 109/109 нормативных сверок, CI без ошибок и предупреждений.

[CT-014 — ИТ-аутсорсинг](07-it-outsourcing-contract.md) — IT-01–84, вариант Б, договорная модель и исполнение согласованы.

[CT-014 — повторно рассмотренная модель исполнения](07-it-outsourcing-contract.md): согласованы плановый и заявочный потоки, договорное описание услуг, отдельный финансовый контур и логические DDD-границы без фиксации микросервисов.

[CT-014 — модель исполнения](07-it-outsourcing-contract.md): плановые и заявочные потоки, договорная позиция как источник условий, отдельные результаты/приёмка/финансовый контур; логические DDD-границы без утверждения микросервисов.


[CT-014 — плановое и заявочное исполнение IT-73–84](07-it-outsourcing-contract.md#77-детализация-потоков-исполнения--accepted-согласовано-02122026) — согласованные правила возникновения плановых работ, обработки обращений, Work Item/Task, Work Result, Acceptance и передачи в отдельный финансовый контур. [Схема](../diagrams/ct-014-planned-execution.svg).


[CT-014 — жизненные циклы Work Item, Task, Work Result и Acceptance](07-it-outsourcing-contract.md#773-независимые-жизненные-циклы-исполнения--accepted-согласовано) — согласованные состояния, независимость объектов, команды/события и приёмка; схемы: [состояния](../diagrams/ct-014-execution-states.svg), [связь объектов](../diagrams/ct-014-workitem-task-result.svg), [приёмка и расчёты](../diagrams/ct-014-acceptance-settlement.svg).


[CT-014 — договорные услуги, SLA и расчётные правила IT-55–72](07-it-outsourcing-contract.md#8-договорные-услуги-и-операционные-модели--accepted-согласовано-02122026) — согласованы договорная позиция и её версии, типы обращений и приоритет, воспроизводимый SLA, приёмка, финансовые документы и последствия прекращения договора. Схемы: [позиция и версии](../diagrams/ct-014-service-position-versioning.svg), [SLA](../diagrams/ct-014-sla-event-model.svg), [финансовые документы](../diagrams/ct-014-financial-document-flow.svg).

[CT-014 — DDD-паспорт](contexts/it-outsourcing/README.md) — Draft (Черновик) в целом: десять кандидатов агрегатов и IT-DDD-01–60 и логические контракты IC-01–10 согласованы; физические контракты открыты; пять логических областей согласованы в [CT-014](07-it-outsourcing-contract.md).

[CT-014 — команды и события](contexts/it-outsourcing/commands-events.md) — Accepted (Согласовано), 54 концептуальные операции.

[CT-014 — межконтекстные контракты](contexts/it-outsourcing/context-contracts.md) — Accepted (Согласовано), IC-01–10 и IT-DDD-21–30.

[CT-014 — транзакции и конкурентные операции](contexts/it-outsourcing/transactions.md) — Accepted (Согласовано), TX-01–10 и IT-DDD-31–40; технические испытания открыты.

[CT-014 — полномочия и безопасность](contexts/it-outsourcing/security.md) — Accepted (Согласовано), IT-DDD-41–50; технические проверки открыты.

[CT-014 — оценка сервисных границ](contexts/it-outsourcing/service-boundary-assessment.md) — Accepted (Согласовано), IT-DDD-51–60; физическая декомпозиция открыта.

[CT-014 — комплексный аудит](contexts/it-outsourcing/audit.md) — In Progress (В процессе).

[CT-014 — индивидуальная трассируемость](contexts/it-outsourcing/traceability.md) — In Progress (В процессе), 164 строки, первичное сопоставление.

[CT-014 — открытые технические решения](contexts/it-outsourcing/technical-decisions.md) — Draft (Черновик), девять кандидатов.

[Комплексный стандарт проработки договоров](contract-development-standard.md) — Accepted (Согласовано).

[CT-015 — сопровождение продуктов 1С](08-onec-support-contract.md) — основа 1C-01–16 Accepted (Согласовано), 45 правил детализации Accepted (Согласовано); аудит открыт.

[Совместная модель Owner Business](09-owner-business-common-model.md) — Accepted (Согласовано), OB-C01–09.

[Перевозочные договоры CT-002/003/012](10-transport-contract-group.md) — Accepted (Согласовано), 45 правил; аудит открыт.

[Ремонт и обслуживание CT-004/008](11-wagon-maintenance-contract-group.md) — Accepted (Согласовано), WR/WC-01–15, MW-01–04; аудит открыт.

[CT-006/007/013/009 — договоры управления вагонным парком](12-wagon-fleet-contract-group.md) — Accepted (Согласовано), LS/RI/RO/SA-01–15; аудит открыт.

[CT-005/010/011 — отстой и выбытие подвижного состава](13-wagon-storage-disposal-contract-group.md) — Accepted (Согласовано), ST/SC/DS-01–15; аудит открыт.







[Общая модель UM](14-unified-contract-model.md) · [Применимость AM](15-unified-model-applicability.md) · [Матрица CM](16-cross-contract-domain-matrix.md) · [Владение DS](17-data-ownership-source-of-truth.md) — Accepted (Согласовано); доказательства открыты.

[DDD-декомпозиция DM-01–15](18-ddd-context-decomposition.md) — Accepted (Согласовано).

[Паспорта DP-01–27](19-ddd-domain-passports.md) — Accepted (Согласовано), концептуальная детализация.

[Направленные контракты DR/RC](20-ddd-directed-contracts.md) — Accepted (Согласовано), концептуальные кандидаты.

[Оценка границ BG/BC/BT](21-ddd-boundary-assessment.md) — Accepted (Согласовано), блокеры открыты.

[Разрешение блокеров BR](22-ddd-blocker-resolution.md) — Accepted (Согласовано), 27 правил; BT открыты.

[Сверка блокеров BV-01–09](23-ddd-blocker-verification.md) — Accepted (Согласовано).

[Реестр технических проверок VT](24-ddd-verification-register.md) — Accepted (Согласовано), испытания Not Run (Не выполнено).

[Сквозная трассировка TRM](25-cross-contract-traceability.md) — Draft (Черновик).

[TM-01–15 — проверка трассировки](26-traceability-verification.md) — Accepted (Согласовано).

[SV-01–15](27-semantic-traceability-review.md) — Accepted (Согласовано).

[RA-01–15](28-requirement-uc-audit.md) — Accepted (Согласовано).

[Реестр UA и профильных UC](29-uc-registry-review.md) — Accepted (Согласовано), концептуально.

[Паспорта UC UP-01–15](33-uc-passport-review.md) — Accepted (Согласовано), концептуально.

[AH](34-uc-appendix-audit.md) — Accepted (Согласовано), первичная сверка.

[RV-01–15 — комплексная проверка](35-comprehensive-review.md) — Accepted (Согласовано), план; A03-01–08 подтверждены повторно, без изменения статуса аудита.

[RV — 60 критериев](36-rv-acceptance-criteria.md) — Accepted (Согласовано), проверки Not Run (Не выполнено).

[EV-01–15 — доказательная база](37-ev-evidence-plan.md) — Accepted (Согласовано), исполнение открыто.

[FND — реестр несоответствий](38-fnd-register.md) — Accepted (Согласовано); [первичные результаты EV](39-ev-initial-results.md).

## Прототип — согласованный объём

[Prototype Scope — границы прототипа и минимальная логическая архитектура](40-prototype-scope.md) — согласовано 03.12.2026. Достаточно для определения объёма; целевая карта контекстов остаётся черновиком. Технический проект требует актуализации после расширения охвата; следующий этап — комплексный аудит.

[Согласование документов в прототипе — TD-P09](../41-prototype-technical-design.md) — 13-й функциональный блок, согласовано.

[Управление доверенностями — TD-P10](../41-prototype-technical-design.md) — согласовано включение в прототип, 14-й функциональный блок.

[Contract Management — состав работы с договорами](43-contract-management-coverage.md) — согласовано 03.12.2026.

[Numbering Management — управление нумераторами](44-numbering-management.md) — согласовано для прототипа и целевой версии.

[Document Template Management — управление шаблонами документов](45-document-template-management.md) — согласовано для прототипа.

[Users, Roles & Permissions — пользователи, роли и права доступа](46-users-roles-permissions.md) — функциональный состав прототипа согласован.

[Notifications & Chat — уведомления и чаты](47-notifications-and-chat.md) — согласовано для прототипа.

[My Tasks, Mail Client & Business Calendar — задачи, почта и производственный календарь](48-tasks-mail-calendar.md) — согласовано для прототипа.

[Reference Data Management — справочники и классификаторы](49-reference-data-management.md) — согласовано, открытый каталог.

[Integration Management — управление интеграциями](50-integration-management.md) — согласовано.

[Functional Grouping — функциональная группировка и расширение охвата](51-functional-grouping-and-coverage.md) — согласовано; границы новых контекстов открыты.

[Модульная функциональная архитектура — 50 блоков](52-modular-functional-architecture.md) — согласовано.

[Приоритеты P1–P4 всех 50 функциональных блоков](53-functional-priorities.md) — согласовано.

[Функциональный состав прототипа P1 — иерархия реализации](54-prototype-functional-scope.md) — согласовано.

### Дальнейшие шаги

[Дорожная карта проектирования и разработки прототипа P1](55-prototype-development-roadmap.md) — план этапов, результатов, согласований и комплексного аудита AUD-01–AUD-10.

[Блок 10 — учёт пользователей и использования платформы (Core) и блок 51 — коммерческое управление платформой (специализированная деятельность Владельца)](52-modular-functional-architecture.md).


## Управление функциональностью

[Единый каталог функциональных блоков и спецификаций](../../05-technical-specification/02-functional-specifications/functional-management/README.md) — Core/Basic/Industry, приоритеты P1–P4 и паспорта функциональных блоков. Архитектурные решения и DDD остаются в настоящем разделе.
