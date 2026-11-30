workspace "B2BPlatform_V2" "Draft v0.1; only ARCH-01–09 accepted" {
    model {
        owner = person "Сотрудник Владельца" "Управление платформой, СТП, аудит"
        user = person "Сотрудник Пользователя" "Работа в собственном тенанте"
        client = person "Сотрудник Клиента" "Доступ к разрешенным договорам"
        registry = softwareSystem "Юридические реестры" "Ручная проверка в MVP; автоматизация не утверждена" {
            tags "External"
        }
        channels = softwareSystem "Каналы уведомлений" "Отправка и подтверждение доставки" {
            tags "External"
        }
        edo = softwareSystem "Внешний ЭДО" "Будущая интеграция, вне MVP" {
            tags "External"
        }
        platform = softwareSystem "B2BPlatform_V2" "Управление организациями, договорами, тенантами и доступом" {
            edge = container "Edge / Reverse Proxy" "HTTPS, внешняя точка входа" "Reverse proxy"
            spa = container "Web SPA" "Пользовательские интерфейсы" "React (кандидат)"
            gateway = container "API Gateway" "JWT, маршрутизация и технические политики" "HTTP API"
            bff = container "BFF" "Агрегация разрешенных данных" "HTTP API"
            iam = container "IAM" "Идентичность и учетные записи" "Keycloak (кандидат)"
            management = container "Platform Management API" "Registry, Joining Contracts, Lifecycle, Contract Access, Guest Access" "Модульное приложение"
            business = container "Tenant Business API" "Directory, Contracts, Documents, Field Access" "Модульное приложение"
            workers = container "Workflow Workers" "Saga, provisioning, migrations, revocation" "Background workers"
            broker = container "Event Broker" "Асинхронные события" "RabbitMQ (кандидат)"
            ownerDb = container "Owner DB" "Центральные данные Владельца" "PostgreSQL logical DB" {
                tags "Database"
            }
            iamDb = container "IAM DB" "Служебное хранилище IAM" "Logical DB" {
                tags "Database"
            }
            tenantA = container "Tenant A DB" "Данные тенанта A" "PostgreSQL logical DB" {
                tags "Database"
            }
            tenantN = container "Tenant N DB" "Данные тенанта N; шаблон масштабирования" "PostgreSQL logical DB" {
                tags "Database"
            }
            documents = container "Document Storage" "Документы в tenant scope" "TBD" {
                tags "Database"
            }
            audit = container "Audit Storage" "WORM и поисковая проекция" "TBD" {
                tags "Database"
            }
            observability = container "Observability" "Метрики, логи, трассы" "TBD"
            notifications = container "Notification Adapter" "Отправка и подтверждения" "TBD"
        }
        owner -> platform "Управляет платформой"
        user -> platform "Выполняет хозяйственные операции"
        client -> platform "Просматривает разрешенные договоры"
        platform -> registry "Проверка реквизитов; возможна вручную"
        platform -> channels "Уведомления и подтверждения"
        platform -> edo "Будущая интеграция (вне MVP)"
        owner -> edge "HTTPS"
        user -> edge "HTTPS"
        client -> edge "HTTPS"
        edge -> spa "Доставляет интерфейс"
        edge -> gateway "Маршрутизирует API"
        edge -> iam "Вход"
        spa -> edge "API и вход" "HTTPS"
        gateway -> iam "Проверяет идентичность"
        gateway -> bff "Клиентский API"
        gateway -> management "Административный API"
        gateway -> business "Хозяйственный API"
        bff -> management "Доверенные источники и полномочия"
        bff -> business "Разрешенные страницы"
        management -> iam "Проверяет идентичность"
        business -> iam "Проверяет идентичность"
        business -> management "Проверяет полномочия и состояние"
        management -> ownerDb "Владеет центральными данными"
        iam -> iamDb "Владеет данными IAM"
        business -> tenantA "Tenant-scoped операции"
        business -> tenantN "Tenant-scoped операции"
        business -> documents "Авторизованное чтение и запись"
        management -> broker "Публикует события через Outbox"
        business -> broker "Публикует события через Outbox"
        broker -> workers "Доставляет события"
        workers -> management "Команды жизненного цикла"
        workers -> business "Команды и подтверждения"
        workers -> audit "Записывает аудит"
        workers -> notifications "Запрашивает отправку"
        notifications -> channels "Отправляет и подтверждает"
        gateway -> observability "Телеметрия"
        business -> observability "Телеметрия"
        management -> observability "Телеметрия"
    }
    views {
        systemContext platform "L1" {
            include *
            autolayout tb
        }
        container platform "L2" {
            include *
            autolayout tb
        }
        styles {
            element "Person" {
                shape Person
                background #174b83
                color #ffffff
            }
            element "Software System" {
                background #2471b9
                color #ffffff
            }
            element "Container" {
                background #2471b9
                color #ffffff
            }
            element "Database" {
                shape Cylinder
                background #26866a
                color #ffffff
            }
            element "External" {
                background #737e8c
                color #ffffff
            }
        }
    }
}
