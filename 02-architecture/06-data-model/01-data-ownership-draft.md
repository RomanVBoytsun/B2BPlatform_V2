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
| Хозяйственный договор и Entitlement | Tenant Data Plane; исходная гипотеза Service Contracts Исполнителя, распределение между сторонами новых типов уточняется |
| EmployeeGrant | Contract Access |
| ResourceBinding | Бизнес-сервис Исполнителя |
| Документ и версия | Service Contracts / Document Storage |
| Аудит | WORM |

Глобальная БД хозяйственных договоров отсутствует. Согласно [согласованному распределению](../02-domain-model/02-contract-types.md), хозяйственная деятельность организации-владельца ведётся в собственном изолированном тенанте в роли Пользователя, а не в Central Owner DB. Физические схемы и ERD не утверждены.
