# Архивный снимок модели развёртывания B2BPlatform

> **Историческая копия прежнего смешанного документа.** Не является актуальной архитектурой, новой версией требований или утверждением физических параметров. Актуальная [модель развёртывания по C4](../06-deployment/README.md).

**Правило проекта:** согласованная **C4 в целом** (L1/L2/L3) — источник истины. Любая согласованная правка синхронизируется со всеми затронутыми текущими документами. Постановка задачи v1.0 (DOCX/Markdown) — исключительно исторический артефакт, не источник требований. При дальнейшей работе её не изучать, не сравнивать с C4 и не фиксировать расхождения. [Регламент](../02-architecture/06-c4-source-of-truth.md).

**Статус:** базовая архитектурная модель согласована владельцем проекта.  
**Источник:** постановка задачи v1.0, §§12–17 и приложения A–H. Проектные решения дополняют исходник; оригинальный DOCX не изменяется.

## 1. Согласованная базовая модель

| № | Принцип | Prototype | Production |
|---:|---|---|---|
| 1 | Оркестрация | Docker Engine + Docker Compose | Kubernetes |
| 2 | Управление Prototype | Вручную через Docker Compose CLI | Отдельная модель автоматизации будет выбрана |
| 3 | Образы приложений | OCI images | Те же OCI images, продвижение без пересборки |
| 4 | Edge/API | Caddy → YARP → отдельный BFF | Caddy → YARP → отдельный BFF |
| 5 | Внешняя поверхность | Caddy — единственная внешняя точка входа | Тот же принцип сетевой изоляции |
| 6 | Авторизация | Keycloak; JWT проверяется на YARP, BFF и доменных сервисах | Те же security-инварианты |
| 7 | Изоляция данных | PostgreSQL DB-per-tenant | DB-per-tenant; физическая модель — ADR-001 |
| 8 | Постоянные данные | Docker volumes на диске данных VM | Persistent Volumes и/или внешние хранилища |
| 9 | Backup | Внешнее хранилище вне VM | Копии вне основных отказовых доменов |
| 10 | Поиск аудита | OpenSearch | OpenSearch; кластер и sizing уточняются |
| 11 | Конфигурация и секреты | Локальный `.env`, права 600, вне Git | Конфигурация отдельно; Kubernetes Secrets и/или внешний secrets manager |

**ClickHouse не используется.** OpenSearch выбран как поисковая копия аудита. В исходной постановке v1.0 остаётся первоначальная формулировка «OpenSearch или ClickHouse»; это документ фиксирует согласованное уточнение проекта. WORM остаётся первичным источником аудита.

## 2. Архитектура запросов

~~~mermaid
flowchart TB
  USER["Пользователь / React SPA"]
  CADDY["Caddy — обратный прокси / TLS"]
  YARP["YARP — шлюз API"]
  BFF["Отдельный BFF — ASP.NET Core"]
  CP["Control Plane API — центральные операции"]
  TD["Tenant Domain API — операции тенанта"]
  IAM["Keycloak — аутентификация"]
  CDB[("Центральная БД + Outbox")]
  TDB[("PostgreSQL — отдельная БД на тенант + Outbox/Inbox")]
  CW["Центральный ретранслятор / обработчик"]
  TW["Тенантный ретранслятор / обработчик"]
  MQ["RabbitMQ — доставка событий"]
  AUD["Конвейер аудита"]
  WORM[("WORM — первичный аудит")]
  PROJ["Построение поисковой проекции"]
  OS[("OpenSearch — поисковый индекс")]
  DOC["Хранилище документов — логический контейнер"]
  NOTIFY["Доставка уведомлений — логический контейнер"]
  USER --> CADDY --> YARP --> BFF
  BFF --> CP
  BFF --> TD
  TD -. "Проверка критических полномочий" .-> CP
  CADDY --> IAM
  YARP -. "Проверка JWT" .-> IAM
  BFF -. "Проверка JWT" .-> IAM
  CP -. "Проверка JWT" .-> IAM
  TD -. "Проверка JWT" .-> IAM
  CP --> CDB
  TD --> TDB
  CDB -. "Зафиксированный центральный Outbox" .-> CW
  TDB -. "Зафиксированный Outbox тенанта" .-> TW
  CW <--> MQ
  TW <--> MQ
  CW -. "Аудиторские события" .-> AUD
  TW -. "Аудиторские события" .-> AUD
  AUD --> WORM --> PROJ --> OS
  TD -. "Разрешённые документы" .-> DOC
  TW -. "Обработка документов" .-> DOC
  CW -. "Запросы уведомлений" .-> NOTIFY
  TW -. "Уведомления тенанта" .-> NOTIFY
~~~

### 2.1. Обязанности и границы

| Компонент | Ответственность | Ограничение |
|---|---|---|
| Caddy | Внешний HTTP/HTTPS, TLS, React SPA, маршруты `/api` и `/auth` | Не выполняет бизнес-авторизацию и не определяет tenant |
| YARP | ASP.NET Core API Gateway: JWT validation, API routing, технические политики, rate limiting, tracing | Не содержит Entitlement/Grant; не подключается к tenant DB и RabbitMQ |
| BFF | Отдельный ASP.NET Core сервис: агрегация, fan-out к доменным API, разрешение целевых тенантов по доверенным данным | Не имеет прямых учётных данных всех tenant DB и RabbitMQ |
| Control Plane API | Отдельный deployable API центральных полномочий и управления (C4-L2-001) | Не получает обычных runtime credentials tenant DB |
| Tenant Domain API | Отдельный deployable API tenant operations и окончательной проверки договоров и Grant (C4-L2-001) | Не доверяет клиентским tenant headers и не имеет прямых Central Owner DB credentials |
| Keycloak | Аутентификация, идентичность, выдача токенов и OIDC metadata | Не заменяет доменную авторизацию |
| OpenSearch | Восстанавливаемая поисковая копия аудита | Не заменяет WORM |

JWT проверяется на YARP, BFF и обоих API. **Гибридный принцип C4-L2-002:** обычные запросы используют актуальный локальный контекст, критические — обязательное центральное подтверждение от Control Plane API; при недоступном подтверждении нет Allow. `tenant_id` определяется по доверенным серверным данным. Конкретный способ передачи пользовательского контекста от BFF к сервисам (forwarded token или token exchange/on-behalf-of), trusted forwarded headers и политики YARP фиксируются в ADR-002. Нельзя заменять токен доверенным заголовком, который клиент может подделать.

### 2.2. Сетевая модель Prototype

| Компонент | Docker-сети |
|---|---|
| Caddy | `edge`, `proxy_backend` |
| YARP | `proxy_backend`, `app`, `observability` |
| BFF | `app`, `observability` |
| Control Plane API | `app`, ограниченное подключение к Central Owner DB, `observability`; конкретные сети Draft |
| Tenant Domain API | `app`, ограниченное подключение к Tenant DB, `observability`; конкретные сети Draft |
| Keycloak | `proxy_backend`, `app`, `data` |
| PostgreSQL | `data` |
| RabbitMQ | `messaging` |
| OpenSearch | `search`; доступ только audit projection |

Caddy — единственная внешняя точка входа. YARP, BFF и доменные сервисы не публикуются на host. YARP и BFF не имеют прямого доступа к PostgreSQL/RabbitMQ. Базы, брокер и OpenSearch не публикуют публичные порты.

## 3. Prototype — одна VM

| Ресурс | Конфигурация |
|---|---:|
| ОС | Ubuntu Server 24.04 LTS |
| CPU | 4 vCPU |
| RAM | 16 ГБ |
| Системный диск | 40 ГБ SSD |
| Диск данных | от 150 ГБ SSD |

Все runtime-компоненты размещаются на одной VM. Один экземпляр PostgreSQL содержит отдельную логическую БД Владельца и отдельную логическую БД каждого Пользователя платформы. Это DB-per-tenant на уровне БД, но общий физический отказовый домен.

- Docker Engine + Docker Compose; управление вручную через CLI по version-controlled Compose-файлам.
- Автоматический deploy, Watchtower, Portainer или CI/CD для Prototype не входят в согласованную базовую модель.
- Все постоянные данные размещаются в Docker volumes на диске данных через Docker data-root `/srv/b2bplatform/docker`.
- Резервные копии передаются во внешнее хранилище, не зависящее от VM и её диска.
- Цели исходного ТЗ RPO ≤ 1 часа и RTO ≤ 4 часов подтверждаются PoC-5.
- Локальный OpenSearch не является WORM; backend WORM — ADR-007.

## 4. Production — Kubernetes

Kubernetes выбран как целевая платформа оркестрации Production. Конкретная дистрибуция, облако, число узлов и топология не утверждены.

| Компонент | Целевая модель |
|---|---|
| Caddy | Edge Reverse Proxy; HA-размещение и интеграция с Kubernetes Services/Ingress уточняются |
| YARP | Отдельный Deployment и внутренний Service |
| BFF | Отдельный Deployment и внутренний Service |
| Control Plane API | Отдельный Deployment/Service по C4-L2-001 |
| Tenant Domain API | Отдельный Deployment/Service по C4-L2-001 |
| Keycloak | Deployment в Kubernetes или внешний IAM — ADR/PoC |
| PostgreSQL | Отдельная БД на тенант; управляемое или внешнее размещение — ADR-001 |
| RabbitMQ | Отдельный отказоустойчивый контур; способ размещения уточняется |
| OpenSearch | Production-кластер; sizing, shards, replicas и storage уточняются |
| WORM | Отдельное неизменяемое хранилище |

Правила Production:

- Те же OCI images приложений продвигаются из Prototype без пересборки; в Production фиксируется digest.
- Внешний доступ проходит через Caddy и YARP; прямой публичный доступ к BFF, доменным сервисам, БД и брокерам запрещён.
- Сервисы без локального состояния имеют проверки готовности и здоровья, ограничения ресурсов и корректное завершение работы.
- Постоянные данные размещаются на Persistent Volumes или внешних сервисах. CSI/StorageClass и поставщик пока не выбраны.
- ConfigMaps используются для несекретных параметров; Kubernetes Secrets и/или внешний secrets manager — для секретов. Конкретный Vault/KMS/External Secrets вариант — ADR-012/013.
- Backup хранится вне основных отказовых доменов; восстановление проверяется.
- CI/CD или GitOps, Helm или Kustomize, CNI, Ingress/Gateway API и способ обновления Caddy остаются открытыми решениями.

## 5. Открытые вопросы Production

| Область | Что ещё требуется определить |
|---|---|
| Kubernetes | Managed/self-hosted, дистрибуция и версия |
| Топология | Число control-plane/worker узлов, зоны отказа, sizing |
| Edge | Размещение Caddy, балансировка и интеграция с Kubernetes |
| Сеть | CNI, NetworkPolicy, DNS и ingress/gateway path |
| Stateful services | Внешние managed services или размещение в Kubernetes |
| Хранение | CSI, StorageClass, снимки и резервное копирование/восстановление |
| PostgreSQL | Пулы кластеров и выделение tenant DB/кластеров — ADR-001 |
| Secrets | Vault/KMS/External Secrets — ADR-012/013 |
| Delivery | CI/CD или GitOps; Helm или Kustomize |
| Capacity | Нагрузочные профили, RTO/RPO, масштабирование до 100+ тенантов |

## 6. Переход Prototype → Production

1. Собрать и проверить OCI images приложений.
2. Продвигать те же образы по digest; менять только конфигурацию окружения.
3. Подготовить Kubernetes manifests/Helm/Kustomize после выбора механизма.
4. Спроектировать внешний маршрут промышленной среды: Caddy → YARP → BFF → Control Plane API / Tenant Domain API.
5. Проверить JWT, передачу токенов, маршрутизацию тенантов и авторизацию на сервере.
6. Определить размещение отдельных БД тенантов и физическую реализацию реестра по ADR-001.
7. Определить размещение PostgreSQL, RabbitMQ, OpenSearch, WORM и документного хранилища.
8. Настроить секреты, persistent storage, внешние backup и DR.
9. Провести PoC-1…8, capacity planning и подтвердить применимые SLO.
10. Утвердить runbooks, мониторинг, security review и процедуру релизов.

## 7. Статус решений

| Тема | Статус |
|---|---|
| Docker Compose для Prototype | Согласовано |
| Ручное управление Prototype через CLI | Согласовано |
| Kubernetes для Production | Согласовано как целевая платформа |
| Caddy + YARP + отдельный BFF | Согласовано |
| Многоуровневая серверная авторизация | Согласовано |
| Гибридная авторизация: local ordinary / central critical | Утверждено C4-L2-002; TTL, proof и revoke SLO — Draft |
| Единые OCI images между средами | Согласовано |
| DB-per-tenant | Требование v1.0; физическая топология — ADR-001 |
| Persistent storage и внешние backup | Согласовано как принцип |
| OpenSearch | Согласовано; ClickHouse исключён из проектного стека |
| WORM backend | Открыто — ADR-007 |
| Keycloak Organizations | PoC-3 / ADR-005 |
| Production Kubernetes topology | Открыто |
| Secrets manager и шифрование | ADR-012/013 |
| Token propagation и Gateway policies | ADR-002 |

## Проверка модели развёртывания по утверждённой C4 L2

**Утверждены C4-L2-001…007.** В Prototype и Production должны сохраняться два отдельных API (Control Plane и Tenant Domain), независимые Central/Tenant Relay/Worker классы, серверное определение Tenant DB через Central Registry и scoped locator lease, per-tenant DB credentials и ограниченные служебные роли. Caddy — единственный внешний вход, BFF/YARP не работают с DB и RabbitMQ напрямую. WORM является первичным аудитом, OpenSearch — восстановимой проекцией.

Наличие Compose scaffold не означает, что deployable приложения или отдельные обработчики уже реализованы. Не установлены реальные SQL/PG topology, queue/DLX/retry/prefetch, worker replicas, WORM/document/notification providers, Keycloak TD→CP chained exchange, точные token/OpenAPI/AsyncAPI и численные TTL/SLO. **PoC-3, TR-01…TR-24, AS-01…AS-28 — NOT RUN.**

[Диаграмма контейнеров C4](../02-architecture/05-c4-models.md) · [Аудит полноты](../02-architecture/13-c4-l2-completeness-audit.md) · [Планы PoC](../04-analysis/README.md).
