# DDD Context Map — Draft (Черновик) v0.1

![Текущая концептуальная схема контекстов](../diagrams/context-map.svg)

> Схема ниже — ранняя концептуальная иллюстрация, не полноценная DDD Context Map и не схема микросервисов. Последовательные блоки не обозначают поток вызовов или зависимости между контекстами. Новая [схема предполагаемых сервисных границ](../diagrams/service-target-concept.svg) также является предварительной и не заменяет определение bounded contexts.

| Контекст | Ответственность | Область |
|---|---|---|
| Identity & Employment | Person, Account, Employment | Центральная; граница согласована |
| Authority & Access | Бизнес-полномочия; точное владение назначениями и основаниями уточняется | Центральная; граница согласована |
| Organization Registry | Сопоставление организаций | Центральная |
| Joining Contracts | [CT-001](05-joining-contract.md), ведение договора присоединения, инвариант одного действующего договора на организацию | Владелец как оператор |
| Tenant Lifecycle | Создание, блокировка, миграции, удаление | Центральная |
| Contract Access | Индивидуальные Grant | Центральная |
| Cross-Tenant Access | Гостевые заявки | Центральная |
| Contractor Directory | Локальные карточки | Тенант |
| Owner Business (кандидат на контекст) | CT-014/015, ИТ-услуги, Owner Business DB | Владелец; доменные границы уточняются |
| Service Contracts | Хозяйственные договоры, договорные основания; [реестр типов](02-contract-types.md) | Тенант; границы уточняются |
| Audit / Observability | Аудит и телеметрия | Общая инфраструктура |
| Logistics | Логистика | Post-MVP |

Документы первоначально предложены внутри Service Contracts. Формальные отношения upstream/downstream и Published Language предстоит определить. Основание §12 и приложения A–H.

## Согласованное решение от 01.12.2026

Identity & Employment и Authority & Access — отдельные Bounded Context с раздельными жизненными циклами и взаимодействием через определённые контракты и события. Это не означает выделения двух исполняемых микросервисов. Точные агрегаты, владение Entitlement, Grant, Appointment и границы Contract Access / Cross-Tenant Access подлежат дальнейшей проработке с учётом исходных требований. Ранняя иллюстрация выше пока не отражает это разделение; её нельзя использовать как актуальную карту. Остальная карта сохраняет статус Draft (Черновик).

[Регламент DDD](00-ddd-design-standard.md).

## Классификация договоров

Согласованный [реестр типов договоров](02-contract-types.md) содержит 15 типов: CT-001 в Control Plane, CT-014/015 в Owner Business, 12 типов в Tenant Business. Пользователь может быть Клиентом Владельца по ИТ-услугам. [Вариант Б](../08-adr/02-owner-business-storage.md) определяет отдельную Owner Business DB, но не состав контекстов или микросервисов. Владелец не может быть Пользователем или Клиентом; обычный тенант ему не создаётся. [OM-01–OM-09](03-organizational-model.md). Предыдущая схема не отражает Owner Business.

Согласованы [AUTH-01–AUTH-15](../07-security-model/02-authority-delegation.md): юридические МЧД, внутреннее IAD, отдельные полномочия руководителя. Authority & Access рассматривается как область проверки бизнес-полномочий; точное владение данными, агрегаты и границы взаимодействия остаются открытыми. Document Signing и Approval Workflow — функциональные области, не утверждённые микросервисы.

[ROOT-01–ROOT-21](../07-security-model/03-root-authority.md) и [вариант Б подключения Клиента](../03-business-processes/02-client-onboarding.md): централизованная идентичность, децентрализованное хозяйственное решение. Границы сервисов и авторитетное владение данными корневых полномочий требуют DDD-проработки.

[Critical Operations Management](../07-security-model/06-critical-operations.md) — согласованная функциональная область координации критических операций; принадлежность bounded context, контракты и сервисная граница не утверждены.

[Independent Audit](../07-security-model/12-independent-audit.md): Audit и Observability функционально разделены, авторитетное хранение отдельно от поискового представления; точные bounded contexts и сервисные границы открыты.

[DDD-паспорт Joining Contracts](contexts/joining-contracts/README.md) — Draft (Черновик); логические границы, кандидаты агрегатов и сервисной границы, без утверждения новых контекстов или сервисов.

## Joining Contracts — детализация AUD-23 / DD-R02

Согласована концептуальная схема CC-01–08. Общая Context Map сохраняет статус Draft (Черновик).

![Логические взаимодействия Joining Contracts](joining-contract-traceability/ddd-audit-context-map.svg)

[Матрица контрактов](contexts/joining-contracts/context-contracts.md) · [AUD-23](joining-contract-traceability/ddd-audit.md). Согласована концептуальная детализация. Направления передачи сведений не определяют протокол, синхронность, формальные отношения Upstream/Downstream или физические границы. Contract Document Access, Critical Operations Management и Independent Audit не утверждаются здесь как отдельные Bounded Context или сервисы. Конкретные ACL, Published Language, схемы и версии контрактов остаются открытыми.

## CT-014 — предварительное логическое разделение ответственности

Согласованы принципы: плановое и заявочное возникновение работ; договор как авторитетный источник состава услуг; отдельный финансовый контур; логическое DDD-разделение без утверждения микросервисов. Кандидаты областей: Owner Business / Contract Management, Service Fulfilment, SLA Management, Service Acceptance, Financial Settlement. Это рабочая декомпозиция ответственности; окончательные Bounded Context, агрегаты, владение данными, Published Language и сервисные границы подлежат DDD-проработке. См. [CT-014](07-it-outsourcing-contract.md) и [схему исполнения](../diagrams/ct-014-service-fulfilment.svg).

## CT-014 — согласованная модель исполнения

Согласованы два инициирующих потока: плановые обязательства и заявочное/событийное исполнение. Договорная позиция непосредственно задаёт состав услуги и условия; глобальный каталог необязателен. Финансовый контур логически отделён от исполнения и получает подтверждённые данные через явный контракт. Кандидаты ответственности: Owner Business / Contract Management, Service Fulfilment, SLA Management, Service Acceptance, Financial Settlement. Это логическое разделение, не утверждение микросервисов. Подробности: [CT-014](07-it-outsourcing-contract.md), [модель исполнения](../diagrams/ct-014-execution-model.svg).

## CT-014 — согласованные логические области (02.12.2026)

Пять областей ответственности согласованы в [CT-014](07-it-outsourcing-contract.md): Contract Management, Service Fulfilment, SLA Management, Service Acceptance, Financial Settlement. Прямое изменение чужих данных запрещено. Формальные Bounded Context и сервисная декомпозиция открыты. Предложения по агрегатам и контрактам: [DDD-паспорт](contexts/it-outsourcing/README.md).

![Логические области CT-014](../diagrams/ct-014-ddd-responsibilities.svg)

## CT-014 — направление сервисной эволюции

[Согласованная оценка вариантов](contexts/it-outsourcing/service-boundary-assessment.md): А — исходная гипотеза Prototype, Б — кандидат дальнейшего развития; В не утверждён без обоснования. Общая Context Map остаётся Draft (Черновик), физические границы открыты.

## CT-014 / CT-015 — совместная оценка

Оба типа концептуально согласованы; [OB-C01–09](09-owner-business-common-model.md) — Accepted (Согласовано), логические общие возможности. [CT-002/003/012](10-transport-contract-group.md) — согласованная концептуальная модель Tenant Business, не утверждённые BC.

## CT-004 / CT-008 — ремонт и обслуживание

[Предложения WR/WC-01–15 и MW-01–04](11-wagon-maintenance-contract-group.md) — Accepted (Согласовано); общие кандидаты договорного ядра, реестра вагонов, приёмки и расчётов, специализированные факты ремонта и очистки. Авторитет операционной занятости и физические границы открыты.

## CT-006 / CT-007 / CT-013 / CT-009 — управление вагонным парком

[Пакет предложений](12-wagon-fleet-contract-group.md) — Accepted (Согласовано). Лизинг, входящая аренда, исходящая аренда и купля-продажа имеют самостоятельные юридические основания; общий реестр титула и совместимости периодов — кандидат, не утверждённый BC.

## CT-005 / CT-010 / CT-011 — отстой и выбытие

[Пакет предложений](13-wagon-storage-disposal-contract-group.md) — Accepted (Согласовано). Отстой, продажа лома и подряд на утилизацию/разделку сохраняют самостоятельные юридические основания; общие возможности Tenant Business — кандидаты.

## Общая модель договоров CT-001–015

[UM](14-unified-contract-model.md), [AM](15-unified-model-applicability.md), [CM](16-cross-contract-domain-matrix.md) и [DS](17-data-ownership-source-of-truth.md) — Accepted (Согласовано); доказательства и точные источники открыты.

## Логическая декомпозиция CT-001–015

[DM-01–15](18-ddd-context-decomposition.md) — Accepted (Согласовано). Общая карта остаётся Draft (Черновик); ранее согласованные BC сохраняются.

![Кандидаты областей](../diagrams/ddd-contract-domain-candidates.svg)

[DP-01–27](19-ddd-domain-passports.md) — Accepted (Согласовано), 12 разделов; границы BC открыты.

## Направленные контракты

[DR-01–15 / RC-01–35](20-ddd-directed-contracts.md) — Accepted (Согласовано), концептуальные кандидаты, существующие CC/IC сохранены. Формальные отношения и физические сервисы открыты.

## Оценка границ BC

[BG-01–15, BC-01–25, BT-01–09](21-ddd-boundary-assessment.md) — Accepted (Согласовано), классификация и план; блокеры открыты. Два согласованных BC сохраняются; остальные группы не утверждены как BC.

![Группы оценки](../diagrams/ddd-boundary-assessment.svg)

[BR-01-01–BR-09-03](22-ddd-blocker-resolution.md) — Accepted (Согласовано), решения по девяти блокерам.

[Сверка BV-01–09](23-ddd-blocker-verification.md) — Accepted (Согласовано).

[VT-01–38](24-ddd-verification-register.md) и [C4 delta](../01-c4/owner-business-delta.md) — Accepted (Согласовано) как план и направление; BT открыты.

[Трассировка TRM](25-cross-contract-traceability.md) — Draft (Черновик).

[TM](26-traceability-verification.md) — Accepted (Согласовано); [SV](27-semantic-traceability-review.md) — Accepted (Согласовано).

[RA-01–15](28-requirement-uc-audit.md) — Accepted (Согласовано).

[UA и профильные UC](29-uc-registry-review.md) — Accepted (Согласовано), концептуально.

[UP-01–15](33-uc-passport-review.md) — Accepted (Согласовано), концептуально.

[AH](34-uc-appendix-audit.md) — Accepted (Согласовано), первичная сверка.

## Прототип (03.12.2026)

[Согласованный объём и минимальная логическая архитектура прототипа](40-prototype-scope.md): три прикладные границы, восемь логических моделей, CT-001/014/002, 14 верхнеуровневых функциональных модулей, PoC-1–8 (проверки реализуемости). Общая карта целевой платформы сохраняет статус черновика.

[Согласование документов в прототипе — TD-P09](../41-prototype-technical-design.md) — 13-й функциональный блок, согласовано.

[Управление доверенностями — TD-P10](../41-prototype-technical-design.md) — самостоятельный функциональный модуль прототипа, не новый микросервис или утверждённый ограниченный контекст.
