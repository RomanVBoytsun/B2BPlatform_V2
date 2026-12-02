# Трассируемость CT-001

Сформировано из [traceability.json](traceability.json). Индивидуальные связи заполняются по пакетам; покрытие исходных требований и архитектурной детализации различается.

## Сводка групп

| Группа | Правила | Область | Источник-кандидат | UC / сценарии | PoC-кандидат | ADR-кандидат | Статус сопоставления |
|---|---|---|---|---|---|---|---|
| TG-01 | JC-01–30 | Основная модель и регистрация | §3–5, B.1 | UC-01/02, UC-13 | PoC-2, PoC-6 | ADR-003, ADR-014 | Mapped (Сопоставлено) |
| TG-02 | JC-31–60 | Продление и замена | §3; договорная модель | UC-01/02 | PoC-2, PoC-7 | ADR-003, ADR-018 | Partially Mapped (Частично сопоставлено) |
| TG-03 | JC-61–90 | Прекращение | §9–11, G, H | UC-10, UC-17–19 | PoC-3, PoC-7 | ADR-002, ADR-018 | Partially Mapped (Частично сопоставлено) |
| TG-04 | JC-91–120 | Реактивация | §10–11, C | UC-16, UC-18/20 | PoC-4, PoC-7 | ADR-004, ADR-021 | Partially Mapped (Частично сопоставлено) |
| TG-05 | JC-121–170 | Полномочия и юридические факты | §3, §6, D, G | UC-01/02, UC-03/16 | PoC-3, PoC-8 | ADR-015, ADR-017 | Draft (Черновик) |
| TG-06 | JC-171–190 | Поздняя пролонгация | §3, §10 | UC-01/02, UC-18 | PoC-7 | ADR-018, ADR-021 | Draft (Черновик) |
| TG-07 | JC-191–215 | Отмена подключения | B.1, §10–11 | UC-01/02 | PoC-2 | ADR-003 | Draft (Черновик) |
| TG-08 | JC-216–240 | Отмена реактивации | §10–11 | UC-18 | PoC-4, PoC-7 | ADR-021 | Draft (Черновик) |
| TG-09 | JC-241–270 | Корректировка фактов | A, G | UC-13/14 | PoC-6, PoC-8 | ADR-020 | Draft (Черновик) |
| TG-10 | JC-271–300 | Повторная проверка | §3, G | UC-01/02, UC-17 | PoC-3, PoC-7 | ADR-002, ADR-017 | Draft (Черновик) |
| TG-11 | JC-301–330 | Совместимость состояний | §10–11, D, G | UC-17–20 | PoC-2, PoC-7 | ADR-018, ADR-021 | Draft (Черновик) |
| TG-12 | JC-331–360 | Вывод из эксплуатации | §11, H.2–3 | UC-19/20 | PoC-4, PoC-7 (смежные) | ADR-018, ADR-021 | Draft (Черновик) |
| TG-13 | JC-361–380 | Первичный администратор | §6, B, C | UC-03/16 | PoC-2, PoC-3, PoC-6 | ADR-015 | Draft (Черновик) |
| TG-14 | JC-381–400 | Доступ к документам | §11, D, H | UC-19/20 | UC-19/20: приёмка, не отдельный PoC | ADR-007, ADR-018 | Draft (Черновик) |
| TG-15 | JC-401–430 | Нормативы | §11, H | UC-19/20 | UC-19/20: приёмка | ADR-007, ADR-018 | Draft (Черновик) |
| TG-16 | JC-431–460 | Доменные события | §19–23, G | UC-01/02, UC-17–20 | PoC-2, PoC-7, PoC-8 (кандидаты) | ADR-009–011 | Draft (Черновик) |
| TG-17 | JC-461–490 | Трассируемость | §18–23 | TR-P01–14 | PoC-1–8: применимость | ADR-001–021: зависимости | Draft (Черновик) |
| TG-18 | JC-491–510 | DDD-паспорт | Регламент DDD; §23 | DDD-P01–10 | Применимость согласно §23 | Сервисная граница открыта | Draft (Черновик) |

## Индивидуальная трассировка

Критерии описывают ожидаемый результат, но не свидетельствуют о выполнении теста. Mapped означает наличие источников, UC и критериев. Partially Mapped означает, что правило является архитектурной детализацией либо исходное требование покрывает его не полностью. Not Run сохраняется до регистрации доказательств.

| Правило | Исходные требования | UC | Критерий приёмки | Метод проверки | PoC / ADR | Покрытие | Проверка |
|---|---|---|---|---|---|---|---|
| JC-01 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Несколько договоров одной организации сохраняются в истории; завершение одного не удаляет предыдущие записи. | Проверка модели данных и сценарный тест истории. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-02 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§4](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Для одного organization_id невозможно иметь более одного договора Effective. | Негативный сценарный тест; проверка инварианта organization_id. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-03 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Дополнительное соглашение связано с исходным договором, а не регистрируется как самостоятельный договор присоединения. | Проверка связности модели; сценарный тест регистрации соглашения. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-04 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§4](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Регистрация дополнительного соглашения не создаёт новый tenant_id или отдельную Tenant DB. | Интеграционный тест; проверка отсутствия побочного Provisioning. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-05 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§4](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02; UC-18 | Прекращённый договор и история юридически значимых операций остаются доступны уполномоченным лицам; история не удаляется физически. | Сценарный тест прекращения; проверка аудита и истории. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-06 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§4](../../../01-requirements/01-business-model-and-organization-identity.md); [§5](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02; UC-13 | При замене договора organization_id сохраняется; история и локальные карточки не теряют принадлежность. | Сценарный тест замены; проверка неизменности organization_id и tenant_id. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-07 | [§4](../../../01-requirements/01-business-model-and-organization-identity.md); [§5](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02; UC-13 | Две конкурентные операции для одного organization_id не могут создать два Effective-договора. | Конкурентный интеграционный тест транзакционной гарантии. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-08 | [§1](../../../01-requirements/01-business-model-and-organization-identity.md); [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-01/02; UC-17; UC-18 | Изменение договора не подменяет автоматически состояние Пользователя, тенанта или Provisioning. | Матрица состояний; тесты приостановки, прекращения и реактивации. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-09 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02; UC-17; UC-18 | Используются только семь состояний договора из канонической модели; новые состояния требуют отдельного согласования. | Проверка модели состояний и таблицы переходов. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-10 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Договор не переходит в Effective до подтверждения проверки и наступления Legal Effective At и обязательных условий. | Позитивные и негативные тесты дат и условий. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-11 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-17 | При переводе тенанта в Suspended договор остаётся в прежнем состоянии, если отдельное юридическое событие его не изменило. | Сценарный тест приостановки; проверка независимости состояний. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-12 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-17; UC-18 | Истечение срочного договора приводит к Expired; досрочное прекращение — к Terminated. | Табличные тесты переходов по сроку и юридическому основанию. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-13 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Отмена незавершённой регистрации не фиксируется как юридическое прекращение действующего договора. | Негативный тест отмены; проверка аудита причины. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-14 | [§1](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [UC-01/02](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02; UC-17; UC-18 | Доступ есть только при действующем договоре, статусе Пользователя, Active-тенанте и индивидуальных полномочиях. | Матрица позитивных и негативных тестов по комбинациям состояний. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-15 | [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Создание тенанта и изменение его статуса не меняют юридическое состояние договора. | Сценарный тест Provisioning с контролем состояния договора. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-16 | [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md); [UC-01/02](../../../01-requirements/04-design-validation-and-acceptance.md); [UC-18](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02; UC-18 | Provisioning имеет отдельные состояния и историю; сбой или повтор не переписывает состояние договора без предусмотренного перехода. | Проверка автомата состояний; интеграционные тесты успеха и сбоя. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-17 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [UC-01/02](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02 | Карточка раздельно показывает состояние договора, признак Пользователя, состояние тенанта и состояние Provisioning. | Проверка карточки; UI/API контрактный тест. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-18 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02; UC-18 | Ошибка Provisioning переводит процесс в Failed и закрывает доступ, но не меняет договор на Terminated или Cancelled. | Fault-injection тест Provisioning; проверка состояний и доступа. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-19 | [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md); [PoC-2](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02; UC-18 | Повтор после сбоя использует действующее основание и не создаёт второй tenant_id, процесс или ресурсы. | PoC-2: повтор после сбоя, идемпотентность и отсутствие дубликатов; выполнение не подтверждено. | PoC-2 / ADR-003 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-20 | [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md); [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [UC-01/02](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02; UC-03 | Вход разрешён после Active, готовности БД, локальной записи сотрудника, действующего назначения и проверки полномочий. | Gate-тесты до каждого условия; интеграционный тест полной активации. | PoC-2 / ADR-003 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-21 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [UC-01/02](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02 | Хранятся реквизиты и доказательства подписания бумажного договора или договора в ЭДО; подписание внутри платформы не предполагается. | Проверка PaperSigning/DiadocSigning и состава доказательств. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-22 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [UC-01/02](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02 | Регистрация договора не считается независимым подтверждением; подтверждение фиксируется отдельным действием и результатом. | Проверка последовательности операций и API/Permission контрактов. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-23 | [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Регистратор и проверяющий имеют разные person_id; попытка подтвердить собственную регистрацию отклоняется. | Негативный тест разделения обязанностей; проверка C2/SOD и аудита. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-24 | [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02; UC-03 | Регистрация и подтверждение доступны только субъектам с соответствующими Permission и полномочиями; роль администратора сама по себе не даёт права подтверждения. | Позитивные и негативные тесты авторизации; проверка матрицы Permission. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-25 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [H.1](../../../01-requirements/appendices/h-audit-export-and-archive.md); [UC-01/02](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02 | Сохраняются проверенная версия договора, результат, доказательства, проверяющий и временные отметки; запись доступна аудиту. | Проверка полноты audit event; тест целостности доказательств по H.1. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-26 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Отрицательная проверка блокирует Effective и Provisioning; результат и причина отказа сохраняются. | Негативный тест проверки; отсутствие события запуска Provisioning. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-27 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Договор с будущей датой или ненаступившими условиями остаётся PendingEffective; доступ и Provisioning закрыты. | Граничные тесты дат и условий; запрет преждевременной активации. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-28 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | После наступления даты система повторно проверяет актуальность основания и отсутствие прекращения, истечения и конфликта, затем переводит договор в Effective. | Тест наступления даты; негативные тесты изменения условий и появления конфликта. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-29 | [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md); [UC-01/02](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02 | Provisioning не запускается без подтверждения, до Legal Effective At, при прекращении/истечении или если подключение не требуется. | Gate-тесты Provisioning; проверка существующего tenant_id и действующего основания. | PoC-2 / ADR-003 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-30 | [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md); [§19](../../../01-requirements/04-design-validation-and-acceptance.md); [PoC-2](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02; UC-18 | Повторная команда и повторная доставка события не создают второй тенант или процесс; параллельные вызовы фиксируют один результат. | PoC-2: повторная доставка, параллельные вызовы и частичный сбой; выполнение не подтверждено. | PoC-2 / ADR-003 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-31 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Дополнительное соглашение регистрируется в составе действующего договора. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-32 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§4](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Два соглашения имеют разные идентификаторы и ссылку на один contract_id. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-33 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Неподписанное или независимо не подтверждённое соглашение не применяется. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-34 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Изменение условий не меняет подписанный оригинал и его контрольную сумму. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-35 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Сохраняются старая и новая версии условий; применимость определяется датой и проверками. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-36 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§4](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Продление сохраняет contract_id. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-37 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Автопролонгация фиксируется только при подтверждённом юридическом основании. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-38 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | При исчерпании лимита или действительном отказе автопролонгация не фиксируется. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-39 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | При неподтверждённом обязательном условии продление не фиксируется. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-40 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Новый договор, включая замену бессрочного, регистрируется и проверяется до прекращения прежнего без второго Effective. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-41 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Замена создаёт новый contract_id с самостоятельным основанием. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-42 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-01/02; UC-18 | Разрыв или недопустимое пересечение исключает непрерывную замену. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-43 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§14](../../../01-requirements/03-technical-requirements.md) | UC-01/02 | При конкурентной замене или сбое не фиксируются частичный результат или два Effective. | Конкурентный интеграционный тест с инъекцией сбоя и проверкой инварианта. | PoC-2 / ADR-003 | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-44 | [§4](../../../01-requirements/01-business-model-and-organization-identity.md); [§5](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-01/02; UC-13; UC-18 | При непрерывной замене organization_id и tenant_id неизменны. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-45 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Непрерывная замена не создаёт новый Provisioning Workflow. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-46 | [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md) | UC-01/02; UC-16; UC-18 | Действующие независимые назначения и полномочия сохраняются. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-47 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.7](../../../01-requirements/appendices/d-client-authorization.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md) | UC-01/02; UC-18 | Отозванные полномочия не восстанавливаются, ограничения безопасности не снимаются. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-48 | [§13](../../../01-requirements/03-technical-requirements.md); [D.7](../../../01-requirements/appendices/d-client-authorization.md); [G.1](../../../01-requirements/appendices/g-authority-confirmation-and-write-revocation.md) | UC-01/02; UC-18 | Затронутые основания доступа пересмотрены; независимые основания не изменены. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-49 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Контроль сроков учитывает вид договора, продление, замену и условия прекращения. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-50 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§16](../../../01-requirements/03-technical-requirements.md); [H.1](../../../01-requirements/appendices/h-audit-export-and-archive.md); [§19](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-01/02 | Аудит содержит изменение, продление, замену и результаты проверок; технические гарантии проверяются отдельно. | Проверка полноты и корреляции записей аудита. | PoC-2 / ADR-003 | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-51 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Поддерживаются три согласованных вида договора по сроку. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-52 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Вид договора явно указан и соответствует подтверждённым юридическим условиям. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-53 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | У бессрочного договора отсутствует дата окончания. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-54 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Срочный договор без даты окончания отклоняется, а не признаётся бессрочным. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-55 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Для бессрочного договора не создаются задачи периодического продления. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-56 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Бессрочный договор не становится Expired при сохранении бессрочных условий. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-57 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Вид меняется только после проверки надлежаще оформленного соглашения. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-58 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§4](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-01/02 | Изменение вида сохраняет contract_id и не создаёт новый тенант. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-59 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Замена бессрочного договора без подтверждённого основания прекращения прежнего блокируется. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-60 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§4](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-01/02 | Два Effective для одного organization_id невозможны независимо от вида договора. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-61 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Прекращение фиксируется только при применимом юридическом основании. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-62 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Истечение срока и иное прекращение отражаются разными состояниями Expired и Terminated. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-63 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-18 | Основания прекращения проверяются с учётом вида договора. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-64 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md) | UC-18 | Условная дата сама по себе не прекращает бессрочный договор. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-65 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Contract Termination отделён от состояния договора и технического прекращения тенанта. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-66 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Будущее прекращение не меняет текущий Effective до наступления основания. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-67 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Ручное подтверждение выполняет другой уполномоченный person_id; самоподтверждение отклонено. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-68 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Наступление подтверждённого срока не требует повторного ручного подтверждения. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-69 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Юридическая дата прекращения и дата применения последствий хранятся отдельно. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-70 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-01/02; UC-18 | Перед прекращением проверено наличие непрерывного нового основания. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-71 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-01/02; UC-18 | Непрерывная замена не прекращает статус Пользователя. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-72 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | При отсутствии действующего договорного основания статус Пользователя прекращён. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-73 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§13](../../../01-requirements/03-technical-requirements.md); [D.7](../../../01-requirements/appendices/d-client-authorization.md) | UC-18 | После прекращения статуса доступ к собственному тенанту заблокирован согласно правилам отзыва. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-74 | [§9](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.7](../../../01-requirements/appendices/d-client-authorization.md) | UC-07/08; UC-10; UC-18 | Все клиентские и гостевые доступы к прекращённому тенанту блокируются независимо от состояния хозяйственных договоров. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-75 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md) | UC-18 | Независимые доступы к другим тенантам и собственному тенанту сохраняются при действующих основаниях. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-76 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Прекращение CT-001 не изменяет автоматически юридическое состояние хозяйственных договоров. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-77 | [§4](../../../01-requirements/01-business-model-and-organization-identity.md); [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Организация, учётные записи и Employment не удаляются автоматически. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-78 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [F.1](../../../01-requirements/appendices/f-cross-tenant-card-editing.md) | UC-15; UC-18 | Право внешней записи профиля по прекратившемуся статусу Пользователя закрывается. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-79 | [§13](../../../01-requirements/03-technical-requirements.md); [D.7](../../../01-requirements/appendices/d-client-authorization.md); [G.1](../../../01-requirements/appendices/g-authority-confirmation-and-write-revocation.md) | UC-10; UC-18 | Ранее выданные токены и сессии не дают новых разрешений после отзыва в пределах SLO; начатые операции обрабатываются по D.7/G. | PoC-3: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-3 / ADR-002 | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-80 | [§13](../../../01-requirements/03-technical-requirements.md); [G.1](../../../01-requirements/appendices/g-authority-confirmation-and-write-revocation.md); [G.2](../../../01-requirements/appendices/g-authority-confirmation-and-write-revocation.md); [G.4](../../../01-requirements/appendices/g-authority-confirmation-and-write-revocation.md) | UC-18 | Защищённая запись при конкурентном прекращении проверяется по актуальному основанию и не фиксируется при недопустимом доступе. | Конкурентный интеграционный тест с инъекцией сбоя и проверкой инварианта. | PoC-8 / ADR-017 | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-81 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [H.2](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-18; UC-19 | При Terminated рабочая БД сохраняется до отдельной процедуры удаления. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-82 | [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [H.2](../../../01-requirements/appendices/h-audit-export-and-archive.md); [H.3](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-19 | Удаление допускается после обязательных проверок готовности, уведомлений, выгрузок и бэкапа. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-83 | [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [H.2](../../../01-requirements/appendices/h-audit-export-and-archive.md); [H.3](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-19 | Выгрузка предоставляется бывшему Пользователю через СТП без рабочего доступа. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-84 | [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§16](../../../01-requirements/03-technical-requirements.md); [H.1](../../../01-requirements/appendices/h-audit-export-and-archive.md); [H.2](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-18; UC-19 | Аудит связывает прекращение, отзыв доступа и хранение с основаниями и исполнителями. | Проверка полноты и корреляции записей аудита. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-85 | [§13](../../../01-requirements/03-technical-requirements.md); [§19](../../../01-requirements/04-design-validation-and-acceptance.md); [D.7](../../../01-requirements/appendices/d-client-authorization.md); [G.5](../../../01-requirements/appendices/g-authority-confirmation-and-write-revocation.md) | UC-18 | PoC проверяет блокировку, сохранение независимых оснований и идемпотентность обработки. | PoC-7: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-7 / ADR-021 | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-86 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Все Клиенты прекращённого тенанта и их сотрудники теряют доступ к нему. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-87 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§13](../../../01-requirements/03-technical-requirements.md); [D.7](../../../01-requirements/appendices/d-client-authorization.md) | UC-18 | Отзыв ограничен затронутым тенантом и связанными основаниями. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-88 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Статус Клиента другого Исполнителя сохраняется при действующем независимом основании. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-89 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Клиент прекращённого тенанта сохраняет собственный статус Пользователя при действующем CT-001. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-90 | [§4](../../../01-requirements/01-business-model-and-organization-identity.md); [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | При отсутствии всех оснований доступ закрыт; идентичность и исторические записи сохраняются по правилам хранения. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-91 | [§3](../../../01-requirements/01-business-model-and-organization-identity.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-18 | Повторное присоединение без подтверждённого действующего договора запрещено. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-92 | [§4](../../../01-requirements/01-business-model-and-organization-identity.md); [§5](../../../01-requirements/01-business-model-and-organization-identity.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-13; UC-18 | При повторном присоединении используется существующий organization_id. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-93 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18; UC-20 | Существующая Terminated БД направляется на реактивацию, Decommissioned — на новое подключение. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-94 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | При существующей Terminated БД применяется реактивация прежнего тенанта. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-95 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | После реактивации tenant_id неизменен. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-96 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§14](../../../01-requirements/03-technical-requirements.md) | UC-18 | Реактивация имеет самостоятельные состояния и историю попыток. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-97 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | До успешного перехода Active тенант остаётся Terminated; старые сессии не открывают доступ. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-98 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§19](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-18 | Неподдерживаемая схема блокирует активацию до безопасной миграции. | PoC-4: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-4 / ADR-021 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-99 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18 | Неподтверждённая целостность данных блокирует Active. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-100 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§14](../../../01-requirements/03-technical-requirements.md) | UC-18 | При необходимости выполняется контролируемая миграция на поддерживаемую схему. | PoC-4: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-4 / ADR-004 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-101 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§19](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-18 | После частичной неуспешной миграции повтор допускается после восстановления согласованного состояния. | PoC-4: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-4 / ADR-021 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-102 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§19](../../../01-requirements/04-design-validation-and-acceptance.md) | UC-18 | Без безопасного пути миграции оформляется отказ; тенант остаётся Terminated. | PoC-4: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-4 / ADR-021 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-103 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18; UC-19 | Отказ не запускает удаление рабочей БД. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-104 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-18; UC-20 | Отказ не создаёт новый тенант; новый tenant_id допускается после Decommissioned. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-105 | [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-03; UC-16; UC-18 | Перед реактивацией проверено действующее назначение администратора. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-106 | [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-03; UC-16; UC-18 | При действующем администраторе второе назначение не создаётся. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-107 | [§6](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md); [C](../../../01-requirements/appendices/c-administrator-recovery.md) | UC-16; UC-18 | При утрате назначения выполняется установленная процедура восстановления. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-108 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md) | UC-18 | Сохранённые назначения, Employment, УЗ и основания полномочий проверены. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-109 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md) | UC-18 | Индивидуально отозванные полномочия не восстанавливаются автоматически. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-110 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md) | UC-18 | Истёкшие полномочия не восстанавливаются автоматически. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-111 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md) | UC-18 | Клиентский доступ возобновляется при Active и действующих клиентских и индивидуальных основаниях. | PoC-7: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-7 / ADR-021 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-112 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md) | UC-18 | Независимые доступы Клиентов к другим Исполнителям не меняются. | PoC-7: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-7 / ADR-021 | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-113 | [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [H.2](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-18; UC-19 | Конкурентные реактивация и удаление одной рабочей БД не могут обе успешно завершиться. | Конкурентный интеграционный тест с инъекцией сбоя и проверкой инварианта. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-114 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [B.1](../../../01-requirements/appendices/b-onboarding-and-initial-assignment.md) | UC-18 | При невыполнении любого обязательного условия Reactivation Gate переход Active запрещён. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-115 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [H.2](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-20 | После Decommissioned создаётся новый tenant_id при прежнем organization_id. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-116 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md) | UC-20 | Новый тенант создаётся на актуальной поддерживаемой схеме. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-117 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [H.2](../../../01-requirements/appendices/h-audit-export-and-archive.md); [H.3](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-20 | Архив не восстанавливается автоматически как рабочая БД. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Mapped (Сопоставлено) | Not Run (Не выполнено) |
| JC-118 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [D.8](../../../01-requirements/appendices/d-client-authorization.md); [H.3](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-20 | Локальные клиентские связи и Grant прежнего удалённого тенанта автоматически не переносятся. | Сценарный тест указанного результата, включая отрицательную ветвь по применимости. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-119 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§14](../../../01-requirements/03-technical-requirements.md); [§16](../../../01-requirements/03-technical-requirements.md); [H.1](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-18; UC-20 | Аудит содержит повторное присоединение, реактивацию, миграции и результаты проверок. | Проверка полноты и корреляции записей аудита. | — / — | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-120 | [§10](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§11](../../../01-requirements/02-authority-and-tenant-lifecycle.md); [§19](../../../01-requirements/04-design-validation-and-acceptance.md); [H.2](../../../01-requirements/appendices/h-audit-export-and-archive.md) | UC-18; UC-19; UC-20 | PoC проверяет реактивацию, изоляцию, идемпотентность и конфликт с удалением. | PoC-4: кандидат на проверку; требуется подтверждение применимости и результат. | PoC-4 / ADR-021 | Partially Mapped (Частично сопоставлено) | Not Run (Не выполнено) |
| JC-121 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-122 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-123 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-124 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-125 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-126 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-127 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-128 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-129 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-130 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-131 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-132 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-133 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-134 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-135 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-136 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-137 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-138 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-139 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-140 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-141 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-142 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-143 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-144 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-145 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-146 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-147 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-148 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-149 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-150 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-151 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-152 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-153 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-154 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-155 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-156 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-157 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-158 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-159 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-160 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-161 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-162 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-163 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-164 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-165 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-166 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-167 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-168 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-169 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-170 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-171 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-172 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-173 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-174 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-175 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-176 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-177 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-178 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-179 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-180 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-181 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-182 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-183 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-184 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-185 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-186 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-187 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-188 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-189 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-190 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-191 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-192 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-193 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-194 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-195 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-196 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-197 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-198 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-199 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-200 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-201 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-202 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-203 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-204 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-205 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-206 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-207 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-208 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-209 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-210 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-211 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-212 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-213 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-214 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-215 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-216 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-217 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-218 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-219 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-220 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-221 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-222 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-223 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-224 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-225 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-226 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-227 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-228 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-229 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-230 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-231 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-232 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-233 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-234 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-235 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-236 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-237 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-238 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-239 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-240 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-241 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-242 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-243 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-244 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-245 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-246 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-247 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-248 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-249 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-250 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-251 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-252 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-253 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-254 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-255 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-256 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-257 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-258 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-259 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-260 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-261 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-262 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-263 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-264 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-265 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-266 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-267 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-268 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-269 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-270 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-271 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-272 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-273 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-274 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-275 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-276 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-277 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-278 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-279 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-280 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-281 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-282 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-283 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-284 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-285 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-286 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-287 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-288 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-289 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-290 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-291 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-292 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-293 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-294 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-295 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-296 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-297 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-298 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-299 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-300 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-301 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-302 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-303 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-304 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-305 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-306 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-307 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-308 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-309 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-310 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-311 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-312 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-313 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-314 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-315 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-316 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-317 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-318 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-319 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-320 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-321 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-322 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-323 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-324 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-325 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-326 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-327 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-328 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-329 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-330 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-331 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-332 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-333 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-334 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-335 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-336 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-337 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-338 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-339 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-340 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-341 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-342 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-343 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-344 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-345 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-346 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-347 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-348 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-349 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-350 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-351 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-352 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-353 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-354 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-355 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-356 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-357 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-358 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-359 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-360 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-361 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-362 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-363 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-364 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-365 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-366 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-367 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-368 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-369 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-370 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-371 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-372 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-373 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-374 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-375 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-376 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-377 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-378 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-379 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-380 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-381 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-382 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-383 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-384 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-385 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-386 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-387 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-388 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-389 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-390 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-391 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-392 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-393 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-394 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-395 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-396 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-397 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-398 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-399 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-400 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-401 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-402 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-403 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-404 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-405 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-406 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-407 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-408 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-409 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-410 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-411 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-412 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-413 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-414 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-415 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-416 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-417 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-418 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-419 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-420 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-421 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-422 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-423 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-424 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-425 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-426 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-427 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-428 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-429 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-430 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-431 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-432 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-433 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-434 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-435 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-436 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-437 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-438 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-439 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-440 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-441 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-442 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-443 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-444 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-445 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-446 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-447 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-448 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-449 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-450 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-451 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-452 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-453 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-454 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-455 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-456 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-457 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-458 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-459 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-460 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-461 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-462 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-463 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-464 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-465 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-466 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-467 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-468 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-469 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-470 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-471 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-472 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-473 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-474 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-475 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-476 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-477 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-478 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-479 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-480 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-481 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-482 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-483 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-484 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-485 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-486 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-487 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-488 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-489 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-490 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-491 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-492 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-493 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-494 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-495 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-496 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-497 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-498 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-499 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-500 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-501 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-502 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-503 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-504 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-505 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-506 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-507 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-508 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-509 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
| JC-510 | — | — | — | — | — / — | Unmapped (Не сопоставлено) | Not Run (Не выполнено) |
