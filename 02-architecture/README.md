# Архитектура

Основная архитектурная модель — C4 Model (L1–L4), единый источник архитектурных представлений — Structurizr DSL. Дополнительные модели описываются в специализированных нотациях согласно утверждённому стандарту.

[Стандарт описания архитектуры](00-architecture-description-standard.md) — согласован владельцем проекта 30 ноября 2026 года.

[Архитектурные принципы ARCH-01–ARCH-09](00-architecture-principles.md) — согласованы владельцем проекта 30 ноября 2026 года.

## Содержание

1. [Архитектурная модель C4](01-c4/README.md) — System Context, Container, Component, Code.
2. [Доменная модель](02-domain-model/README.md) — DDD и Context Map.
3. [Бизнес-процессы](03-business-processes/README.md) — BPMN 2.0.
4. [Модели состояний](04-state-models/README.md) — UML State Machine.
5. [Взаимодействия](05-interactions/README.md) — UML Sequence.
6. [Модель данных](06-data-model/README.md) — ERD (Crow's Foot).
7. [Модель безопасности](07-security-model/README.md) — авторизация и модель угроз.
8. [Архитектурные решения](08-adr/README.md) — ADR в Markdown.

Физическое развёртывание (C4 Deployment) описывается в отдельном разделе [04-deployment](../04-deployment/README.md).

Структура, стандарт описания и базовые архитектурные принципы согласованы. Уточнённый принцип ARCH-02 и критерии гранулярности сервисов описаны в [отдельном документе](service-granularity.md). Архитектурные модели и конкретные технические решения предстоит разработать и согласовать отдельно.

[Вернуться в оглавление](../README.md)

[Первичный архитектурный обзор v0.1 — Draft](01-architecture-overview.md) · [Графические схемы](diagrams/README.md)

[Owner Business — вариант Б](08-adr/02-owner-business-storage.md) — согласованное уточнение логических областей и хранения.
