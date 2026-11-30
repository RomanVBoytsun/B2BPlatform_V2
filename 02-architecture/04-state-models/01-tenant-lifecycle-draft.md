# Жизненный цикл тенанта — Draft v0.1

```mermaid
stateDiagram-v2
    [*] --> Provisioning: Первое подключение
    Provisioning --> Active: БД и администратор готовы
    Provisioning --> Provisioning: Повтор после сбоя
    Active --> Suspended: Приостановка
    Suspended --> Active: Возобновление
    Active --> Terminated: Прекращение статуса
    Suspended --> Terminated: Прекращение статуса
    Terminated --> Active: Реактивация после проверок
    Terminated --> Terminated: Сбой или отказ реактивации
    Terminated --> Decommissioned: Выгрузка и ручное удаление
    Decommissioned --> [*]
```

После Decommissioned новый tenant_id; старую рабочую БД не восстанавливать. До удаления реактивация исходного тенанта после миграции и проверок. Другие клиентские связи сохраняются. Удаление блокируется незавершённой реактивацией и условиями H.2. Детальная модель требует согласования.
