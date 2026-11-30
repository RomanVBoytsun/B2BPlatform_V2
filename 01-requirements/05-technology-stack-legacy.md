# Архивный снимок технологического стека B2BPlatform

> **Архивная копия прежней смешанной спецификации.** Она содержит как формулировки технических требований, так и исторические архитектурные решения. Не считать её текущим стеком или нормативной версией требований. Исходный §15 технических требований оставлен неизменным. Актуальный [стек на основании C4](../05-technology-stack/README.md).

**Правило проекта:** согласованная **C4 в целом** (L1/L2/L3) — источник истины. Любая согласованная правка синхронизируется со всеми затронутыми текущими документами. Постановка задачи v1.0 (DOCX/Markdown) — исключительно исторический артефакт, не источник требований. При дальнейшей работе её не изучать, не сравнивать с C4 и не фиксировать расхождения. [Регламент](../02-architecture/06-c4-source-of-truth.md).

**Основание:** постановка задачи v1.0, §§12–17 и приложения A–H.  
**Статус:** документ объединяет требования исходника и отдельно помеченные проектные решения, согласованные владельцем. Исходный DOCX не изменяется.

[Историческая иллюстрация стека](../assets/images/originals/06-technology-stack.png) — архивная, не действующая схема C4. Актуальная [Container Diagram](../02-architecture/05-c4-models.md).

## 1. Сводная таблица

| Слой | Технология | Статус |
|---|---|---|
| Frontend | React SPA | Требование v1.0 |
| Backend | C# / .NET | Требование v1.0 |
| Архитектура backend | DDD, Bounded Contexts | Принцип декомпозиции v1.0 |
| ORM | Entity Framework Core | Требование v1.0 |
| Edge Reverse Proxy | Caddy | Согласованное проектное решение |
| API Gateway | YARP на ASP.NET Core | Согласованное проектное решение |
| BFF | Отдельный ASP.NET Core сервис | Согласованное проектное решение |
| Control Plane API | Отдельный deployable ASP.NET Core API | **Утверждено C4-L2-001** |
| Tenant Domain API | Отдельный deployable ASP.NET Core API | **Утверждено C4-L2-001** |
| Identity / IAM | Keycloak | Базовый выбор; Keycloak Organizations и единый Realm — PoC-3 / ADR-005 |
| Авторизация | Гибридная: локальная обычная, центральная критическая; registered permits и tenant fencing | **C4-L2-002/004 согласованы**; технические форматы и численные TTL — ADR/PoC |
| Реляционные данные | PostgreSQL | Требование v1.0 |
| Изоляция данных | DB-per-tenant, отдельные логические БД | Требование v1.0; физическая топология — ADR-001 |
| Межсервисные события | RabbitMQ | Требование v1.0 |
| Надёжная публикация событий | Transactional Outbox, идемпотентность, retry, DLQ | Требования v1.0 |
| Поиск аудита | OpenSearch | Согласованное проектное решение; ClickHouse исключён |
| Первичный аудит | WORM | Требование v1.0; backend и контроль неизменяемости — ADR-007 |
| Мониторинг | Zabbix | Требование v1.0 |
| Телеметрия и трассировка | OpenTelemetry, Jaeger, W3C Trace Context | Требование v1.0 |
| Контейнеризация | OCI images | Одни и те же образы для Prototype и Production |
| Оркестрация Prototype | Docker Engine + Docker Compose | Согласованное проектное решение |
| Управление Prototype | Вручную через Docker Compose CLI | Согласованное проектное решение |
| Оркестрация Production | Kubernetes | Согласованное проектное решение |
| Конфигурация и секреты | Prototype: локальный `.env`; Production: ConfigMaps + Kubernetes Secrets и/или внешний secrets manager | Принцип согласован; конкретный Production provider — ADR-012/013 |
| Перспективные интеграции | Telegram, MAX | Контракты без реализации в рамках текущего задания |
| ЭДО, 1С, HR | ЭДО — будущий этап; 1С и HR — за рамками задания | Не считать частью реализованного MVP |

## 2. Архитектурные слои

### 2.1. Frontend

React SPA — единый веб-интерфейс. Конкретные версии React, библиотека компонентов, маршрутизатор и сборщик не заданы исходной постановкой; они фиксируются в lock-файле и проектной документации frontend.

### 2.2. Edge и API

**Caddy — Reverse Proxy.** Принимает внешний HTTP/HTTPS-трафик, завершает TLS, отдаёт статические файлы React SPA и направляет `/api` в YARP, `/auth` в Keycloak. Caddy не выполняет бизнес-авторизацию и не определяет tenant.

**YARP — API Gateway.** Отдельный ASP.NET Core сервис. Отвечает за проверку JWT, API routing, технические политики, rate limiting и tracing. Не содержит бизнес-правил Entitlement/Grant и не подключается напрямую к PostgreSQL или RabbitMQ.

**BFF — отдельный ASP.NET Core сервис.** Агрегирует разрешённые представления и списки договоров, вызывает два отдельных deployable API: **Control Plane API** для центрального управления и **Tenant Domain API** для tenant operations (C4-L2-001). Определяет целевые тенанты по доверенным серверным данным и не имеет прямых учётных данных tenant DB. Детальный routing — Draft.

### 2.3. IAM и авторизация

Keycloak обеспечивает аутентификацию, идентичность и выдачу токенов. Keycloak Organizations и единый Realm проверяются в PoC-3; решение фиксируется в ADR-005.

JWT валидируется на YARP, BFF и обоих API; сам JWT не является бизнес-разрешением. **C4-L2-002:** обычный runtime-запрос проверяется по актуальному локальному версионированному контексту, критическая операция требует обязательного центрального check от Control Plane API. **C4-L2-003** закрепляет режимы O-CP/O-T/K-CP/K-T/K-X/SYS/DENY и D-01…D-06; [утверждённая матрица](../02-architecture/08-critical-operations-matrix.md). Tenant Domain API принимает окончательное решение по tenant, договору, Entitlement, Grant, GuestAssignment, ресурсу и действию; недоступный центральный check критическую операцию не разрешает. TTL, token propagation, proof, revoke SLO — Draft в [L2 протоколе](../02-architecture/07-hybrid-authorization-protocol.md). Caddy не выполняет бизнес-авторизацию.

Конкретный способ передачи пользовательского контекста от BFF к доменным сервисам (forwarded token или token exchange/on-behalf-of) и политики YARP фиксируются в ADR-002. Нельзя доверять клиентским tenant headers или неподписанному контексту.

### 2.4. Данные

PostgreSQL с отдельными логическими БД для Владельца и каждого Пользователя платформы (DB-per-tenant). Границы схем, роли сервисов, tenant-to-database registry и физическое размещение БД фиксируются в ADR-001.

Постоянные данные не хранятся внутри эфемерной файловой системы контейнеров. Prototype использует Docker volumes на диске данных; Production — Persistent Volumes и/или внешние управляемые хранилища после выбора StorageClass/поставщика.

### 2.5. Асинхронное взаимодействие

RabbitMQ и Transactional Outbox. Для событий требуются версии схем, идемпотентность, повторная доставка, DLQ и correlation identifiers. В Prototype доступ к RabbitMQ имеют только сервисы, которым он необходим; YARP и BFF прямого доступа к брокеру не получают.

### 2.6. Наблюдаемость

OpenTelemetry и Jaeger используются для распределённой трассировки, W3C Trace Context и корреляции. Zabbix — для мониторинга доступности и инфраструктурных метрик. Централизованные технические логи предусматриваются отдельно.

### 2.7. Аудит и безопасность

WORM — первичный неизменяемый источник аудита. OpenSearch — согласованная поисковая копия; он не заменяет WORM и должен восстанавливаться из первичного источника. ClickHouse в проектном стеке не используется. Конкретный WORM backend, event pipeline, контроль целостности и доступа — ADR-007.

Секреты и ключи: Prototype — локальная конфигурация вне Git; Production — Kubernetes Secrets и/или внешний secrets manager. Конкретный Vault/KMS/External Secrets вариант — ADR-012; шифрование полей и ключей — ADR-013.

## 3. Модель развертывания

### 3.1. Prototype

- Ubuntu Server 24.04 LTS, 4 vCPU, 16 ГБ RAM, системный SSD 40 ГБ и SSD данных от 150 ГБ.
- Все runtime-компоненты на одной VM.
- Docker Engine + Docker Compose.
- Ручное управление через CLI; автоматический deploy/GitOps не входит в согласованную модель Prototype.
- Caddy → YARP → отдельный BFF → **Control Plane API / Tenant Domain API** (два deployable API утверждены C4-L2-001).
- PostgreSQL DB-per-tenant, RabbitMQ, Keycloak, OpenSearch, Zabbix, OpenTelemetry и Jaeger.
- Persistent data — Docker volumes на диске данных; backup — вне VM.

### 3.2. Production

- Kubernetes выбран как целевая платформа оркестрации.
- Caddy, YARP, BFF и отдельно развёртываемые **Control Plane API / Tenant Domain API** сохраняют согласованное разделение обязанностей.
- Одни и те же OCI images продвигаются из Prototype в Production без пересборки; в Production закрепляются по digest.
- Stateful-компоненты могут размещаться как внешние managed services или в Kubernetes с подходящими операторами; выбор не сделан.
- Количество узлов, дистрибуция Kubernetes, сеть, StorageClass, edge/Ingress, CI/CD/GitOps и secrets provider требуют отдельного проектирования.

Подробности: [модель развертывания](../02-architecture/02-deployment-model.md), [план установки Prototype](../02-architecture/03-prototype-installation-plan.md).

## 4. Открытые технологические решения

1. Физическая модель PostgreSQL, схемы и tenant-to-database registry — ADR-001.
2. Политики YARP, доверенные заголовки и способы передачи токенов — ADR-002.
3. Keycloak Organizations и единый Realm — PoC-3 / ADR-005.
4. WORM backend и восстановление OpenSearch — ADR-007.
5. Production Kubernetes topology, CNI, ingress/edge и StorageClass — отдельный проектный ADR.
6. Vault/KMS/External Secrets и процедуры ротации — ADR-012/013.
7. CI/CD или GitOps, Helm или Kustomize — отдельное решение Production.
8. Конкретные версии библиотек, runtime и image digests — фиксируются при подготовке релизов.

> Выбор технологий и моделей развертывания не означает, что компоненты уже реализованы, развернуты или прошли PoC. Статус реализации подтверждается кодом, конфигурациями и отчётами проверок.

## Соответствие утверждённой C4 L2

Архитектура C4-L2-001…007 утверждена: два самостоятельных API, гибридная авторизация, матрица критических операций, central permits и tenant fencing, OBO Standard V2, Central Tenant Registry и отдельные Central/Tenant Worker classes, Outbox/Inbox, RabbitMQ, WORM/OpenSearch и логические документы/уведомления.

**Утверждение архитектуры не закрывает ADR/PoC.** PoC-3, TR-01…TR-24 и AS-01…AS-28 — NOT RUN. Не выбраны точные Keycloak/SQL/RabbitMQ настройки, Secret Store и WORM backend, Document/Notification providers, worker replica counts, API/AsyncAPI, audit compliance gating и численные TTL/SLO.

[Каноническая модель C4](../02-architecture/05-c4-models.md) · [Навигатор L1/L2](../02-architecture/README.md) · [Открытые вопросы и испытания](../04-analysis/README.md).
