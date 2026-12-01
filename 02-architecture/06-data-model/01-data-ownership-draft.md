# Владение данными — Draft v0.1

![DB-per-tenant](../diagrams/db-per-tenant.svg)

ARCH-03/05 согласованы. Предварительный вариант Prototype — один PostgreSQL-кластер с отдельными логическими БД; Production — группы БД по кластерам или выделенный кластер. Выбор в ADR-001, с проверками pooling, изоляции и независимого восстановления.

| Данные | Авторитетный источник |
|---|---|
| organization_id | Organization Registry |
| Person, Account, Employment, Administrator | Identity & Access |
| TenantState | Tenant Lifecycle |
| tenant_id → DB | Защищённый реестр размещения |
| Карточка | Contractor Directory принимающего тенанта |
| Договор присоединения CT-001 | Joining Contracts, Central Owner DB; защищённое локальное представление в Tenant DB |
| CT-014/015, карточки контрагентов ИТ-услуг и Entitlement | Owner Business DB |
| Хозяйственный договор Пользователя и Entitlement | Tenant Data Plane; исходная гипотеза Service Contracts Исполнителя, распределение между сторонами новых типов уточняется |
| EmployeeGrant | Contract Access |
| ResourceBinding | Бизнес-сервис Исполнителя |
| Документ и версия | Service Contracts / Document Storage |
| Аудит | WORM |

Общая глобальная БД хозяйственных договоров отсутствует. [Вариант Б](../08-adr/02-owner-business-storage.md): отдельная Owner Business DB, раздельные credentials и pools, независимый backup/restore. Физические схемы и ERD не утверждены.

![Договорные области](../diagrams/owner-business-boundaries.svg)

Согласно [OM-01–OM-09](../02-domain-model/03-organizational-model.md), обычная Tenant DB Владельца не создаётся. Owner Business DB остаётся отдельной логической БД.

[Согласованная терминология](../02-domain-model/04-contract-terminology.md): отдельно указываются ответственный за ведение договора и авторитетный источник данных. Для CT-001 ответственным является Владелец; [JC-01–JC-07](../02-domain-model/05-joining-contract.md) требуют транзакционно обеспечиваемого инварианта не более одного действующего договора на organization_id. Физический механизм ограничения не определён.
