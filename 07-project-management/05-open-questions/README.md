# Открытые вопросы

Вопросы, требующие уточнения или решения владельца проекта; основания, варианты и статус рассмотрения.

Статус: структура подготовлена; содержание ведётся по мере выполнения работ.

[К управлению проектом](../README.md)

## Договорная модель

| ID | Вопрос | Статус |
|---|---|---|
| OQ-CT-01 | Организационная модель Владельца: отдельная Owner Business DB; Владелец не может быть Пользователем или Клиентом; [OM-01–OM-09](../../02-architecture/02-domain-model/03-organizational-model.md) | Закрыт |
| OQ-CT-02 | Проработка 15 типов договоров: ответственный за ведение, авторитетный источник, роли и полномочия. Терминология и CT-001 вариант Б (JC-01–JC-510) согласованы; CT001-AUD-16 и CT001-AUD-17 закрыты; CT001-AUD-18 закрыт в документационном объёме; CI коммита 2570d68c — Passed (Пройдено). | В работе |

Основание: [согласованное распределение договоров](../../02-architecture/02-domain-model/02-contract-types.md).

В рамках OQ-CT-02 согласованы [SM-01–SM-03 и матрица применимости](../../02-architecture/02-domain-model/06-contract-signing.md). Согласованы вариант Б (ПЭП + УКЭП, расширяемость для УНЭП) и ES-01–ES-10 в том же документе. Согласованы ES-11–ES-15 и уточнения ES-02/03: двусторонние договоры на портале только УКЭП. EIA отложено. Согласованы [AUTH-01–AUTH-15, вариант Б (МЧД + IAD)](../../02-architecture/07-security-model/02-authority-delegation.md). Согласованы [ROOT-01–ROOT-21](../../02-architecture/07-security-model/03-root-authority.md) и [подключение Клиента — вариант Б](../../02-architecture/03-business-processes/02-client-onboarding.md), заменяющее обязательное ручное хозяйственное согласование в B.2. Согласованы [Authority Bootstrap, BOOT-01–BOOT-12](../../02-architecture/07-security-model/04-authority-bootstrap.md). Согласованы [SOD-01–SOD-12, вариант Б](../../02-architecture/07-security-model/05-separation-of-duties.md). Согласованы [CRIT-01–CRIT-15 и матрица критических операций, вариант Б](../../02-architecture/07-security-model/06-critical-operations.md). Согласованы [TRUST-01–TRUST-15, вариант Б](../../02-architecture/07-security-model/07-technical-root-of-trust.md). Согласованы [SEC-01–SEC-20, вариант Б](../../02-architecture/07-security-model/08-secrets-management.md). Согласованы [KEY-01–KEY-20, вариант Б](../../02-architecture/07-security-model/09-key-management.md). Согласованы [SI-01–SI-20, вариант Б](../../02-architecture/07-security-model/10-service-identity.md). Согласованы [TD-01–TD-20, вариант Б](../../02-architecture/07-security-model/11-trusted-deployment.md). Согласованы [AUD-01–AUD-25, вариант Б](../../02-architecture/07-security-model/12-independent-audit.md). Согласованы [BG-01–BG-20, вариант Б](../../02-architecture/07-security-model/13-break-glass.md). Согласованы [REC-01–REC-20, вариант Б](../../02-architecture/07-security-model/14-compromise-recovery.md). Согласованы [TM-01–TM-20, вариант Б](../../02-architecture/07-security-model/15-threat-model.md). Концептуальный блок Technical Root of Trust завершён; фактические оценки рисков, технические гарантии и PoC открыты. Согласованы [REP-01–REP-15, вариант Б](../../02-architecture/07-security-model/16-representation-policy.md). Вариант Б1 и ограничение MVP отдельно не согласованы. Согласованы [MC-01–MC-20, вариант Б](../../02-architecture/07-security-model/17-management-change.md). Согласованы [POA-01–POA-25, вариант Б](../../02-architecture/07-security-model/18-power-of-attorney-lifecycle.md). Согласованы [IAD-01–IAD-30, вариант Б](../../02-architecture/07-security-model/19-iad-lifecycle.md). Согласованы [WF-01–WF-30, вариант Б](../../02-architecture/07-security-model/20-internal-approval-signing.md). Согласованы [JC-21–JC-30 и JV-01–JV-12](../../02-architecture/02-domain-model/05-joining-contract.md). Согласованы [JC-31–JC-60, JT-01–JT-03 и JR-V01–JR-V10](../../02-architecture/02-domain-model/05-joining-contract.md). Согласованы [JC-61–JC-90 и JT-E01–JT-E09](../../02-architecture/02-domain-model/05-joining-contract.md), включая уточнённые JC-74/75 и каскадное прекращение всех клиентских доступов с сохранением независимых оснований. Согласованы [JC-91–JC-120 и RA-V01–RA-V12](../../02-architecture/02-domain-model/05-joining-contract.md). Согласованы [JC-121–JC-145](../../02-architecture/02-domain-model/05-joining-contract.md), матрицы и инварианты. CT-001 JC-01–JC-510 согласованы; CT001-AUD-16/17 закрыты. CT001-AUD-18 закрыт в документационном объёме; технические проверки и PoC остаются открытыми. Детали подключения, корневых полномочий и технического Bootstrap остаются открытыми как самостоятельные вопросы. Технические гарантии и обязательные доказательства по способам подписания открыты.

CT001-AUD-01 — Closed (Закрыт) на концептуальном уровне: [JC-146–JC-155 и LF-01–LF-11](../../02-architecture/02-domain-model/05-joining-contract.md). Следующий вопрос CT001-AUD-02 — срок действия подтверждения C2. Техническая детализация и остальные замечания аудита открыты.

CT001-AUD-02 — Closed (Закрыт) концептуально: [JC-156–JC-170 и VA-01–VA-04](../../02-architecture/02-domain-model/05-joining-contract.md), [CRIT-16–CRIT-19](../../02-architecture/07-security-model/06-critical-operations.md). Следующий вопрос CT001-AUD-03 — позднее обнаружение пролонгации. Числовые TTL, актуальность доказательств, политики и технические гарантии открыты.

CT001-AUD-03 — Closed (Закрыт) концептуально: [JC-171–JC-190 и LC-V01–LC-V12](../../02-architecture/02-domain-model/05-joining-contract.md). Следующий вопрос CT001-AUD-04 — прекращение договора во время первичного подключения. Универсальная корректировка, двухвременная модель, точка необратимости, компенсации и сроки открыты.

CT001-AUD-04 — Closed (Закрыт) концептуально: [JC-191–JC-215, PC-T01–PC-T05 и PC-V01–PC-V12](../../02-architecture/02-domain-model/05-joining-contract.md). Следующий вопрос CT001-AUD-05 — прекращение договора во время реактивации. Физический реестр, компенсации и технические гарантии открыты.

CT001-AUD-05 — Closed (Закрыт) концептуально: [JC-216–JC-240, RC-T01–RC-T09, RC-V01–RC-V14](../../02-architecture/02-domain-model/05-joining-contract.md). Следующий вопрос CT001-AUD-06 — универсальная корректировка ошибочно зарегистрированного юридического факта. Технические механизмы, сроки компенсаций и окончательные классы открыты.

CT001-AUD-06 — Closed (Закрыт) концептуально: [JC-241–JC-270, CC-01–CC-10, CC-L01–CC-L05, CC-T01–CC-T13, CC-V01–CC-V18, IA-V01–IA-V14](../../02-architecture/02-domain-model/05-joining-contract.md). Следующий вопрос CT001-AUD-07 — повторная проверка действующего договора. Окончательные классы, физическая история, межтенантные ошибки и транзакционная защита открыты.

CT001-AUD-07 — Closed (Закрыт) концептуально: [JC-271–JC-300, RV-01–RV-10, RV-M01–RV-M03, RV-T01–RV-T09, RV-O01–RV-O06, RV-V01–RV-V16](../../02-architecture/02-domain-model/05-joining-contract.md). Следующий вопрос CT001-AUD-08 — полная матрица совместимости состояний. Сроки, доказательства, физические ограничения, классы и конкурентная защита открыты.

CT001-AUD-08 — Closed (Закрыт) концептуально: [JC-301–JC-330, SC-01–SC-03, SMX-01–SMX-16, TRX-01–TRX-08, ICX-01–ICX-14, SC-V01–SC-V20](../../02-architecture/02-domain-model/05-joining-contract.md). Все восемь P1 закрыты концептуально; следующий AUD-09 (P2), конкурентная реактивация и удаление. Машинная полнота комбинаций, сроки, техническая реализация открыты.

CT001-AUD-09 — Closed (Закрыт) концептуально: [JC-331–JC-360, DC-T01–DC-T19, DC-V01–DC-V20, DC-P01–DC-P12](../../02-architecture/02-domain-model/05-joining-contract.md). Следующий AUD-10 — первичное назначение администратора. Физический fencing, технологическая необратимость, срок защиты заявки, окончательные классы открыты.

## CT001-AUD-10–AUD-18 — история комплексной проверки CT-001

CT001-AUD-10 — Closed (Закрыт) концептуально: [JC-361–JC-380](../../02-architecture/02-domain-model/05-joining-contract.md), первичное назначение администратора. Окончательные технические классы и реализация остаются открытыми.

CT001-AUD-11 — Closed (Закрыт) концептуально: [JC-381–JC-400](../../02-architecture/02-domain-model/05-joining-contract.md), доступ бывшего Пользователя к документам. Технические механизмы выдачи и приёмочные проверки остаются отдельными задачами.

CT001-AUD-12 — Closed (Закрыт) концептуально: [JC-401–JC-430](../../02-architecture/02-domain-model/05-joining-contract.md), нормативы выгрузки и архивирования. Цели приёмки не являются эксплуатационными SLA.

CT001-AUD-13 — Closed (Закрыт) концептуально: [JC-431–JC-460](../../02-architecture/02-domain-model/05-joining-contract.md), согласованность доменных событий. Контракты, физическая реализация и гарантии подтверждаются отдельно.

CT001-AUD-14 — Closed (Закрыт) концептуально: [JC-461–JC-490](../../02-architecture/02-domain-model/05-joining-contract.md), трассируемость требований и PoC. Индивидуальные связи сформированы и рассмотрены в AUD-18; выполнение PoC не подтверждено.

CT001-AUD-15 — Closed (Закрыт) концептуально: [JC-491–JC-510](../../02-architecture/02-domain-model/05-joining-contract.md), DDD-паспорт. Сам паспорт остаётся Draft (Черновик); окончательные агрегаты, контракты и сервисная граница открыты.

CT001-AUD-16 — Closed (Закрыт): контекстный справочник и двуязычное оформление статусов проверены в тексте и изображениях.

CT001-AUD-17 — Closed (Закрыт): 109/109 изображений и нормативных сверок; итоговый CI — Passed, 0 ошибок и предупреждений.

CT001-AUD-18 — Closed (Закрыт) в документационном объёме: 510/510 правил, 105 Mapped (Сопоставлено), 405 Partially Mapped (Частично сопоставлено), 510 Not Run (Не выполнено). CI коммита 2570d68c — Passed (Пройдено). [Реестр](../../02-architecture/02-domain-model/joining-contract-traceability/README.md). OQ-CT-02 остаётся открытым; технические решения и PoC не закрыты.

CT001-AUD-19 — In Progress (В работе): [реестр TD-01–TD-12](../../02-architecture/02-domain-model/joining-contract-traceability/technical-decisions.md). Все технические решения и проверки остаются открытыми; OQ-CT-02 не закрыт.

CT001-AUD-20 — In Progress (В работе): [итоговая документационная оценка](../../06-development/02-proof-of-concept/poc-documentation-assessment.md), Ready for Review (Готово к рассмотрению). PoC, подтверждение CI и технические решения открыты; OQ-CT-02 не закрыт.

CT001-AUD-21 — In Progress (В работе): [матрица конфликтующих операций](../../02-architecture/02-domain-model/joining-contract-traceability/transaction-audit.md). Транзакционные механизмы, fencing и доказательства открыты; OQ-CT-02 не закрыт.

CT001-AUD-22 — In Progress (В работе): [безопасность и юридические доказательства](../../02-architecture/02-domain-model/joining-contract-traceability/security-audit.md). AUD-21 документационно согласован, технические гарантии и CI открыты; OQ-CT-02 не закрыт.

CT001-AUD-23 — In Progress (В работе): [DDD, владение данными и межконтекстные контракты](../../02-architecture/02-domain-model/joining-contract-traceability/ddd-audit.md). Структура согласована; AUD-22 документационная оценка Ready for Review (Готово к рассмотрению), CI и визуальная проверка открыты. OQ-CT-02 не закрыт.

CT001-AUD-24 — In Progress (В работе): [итоговая готовность, доказательства и допуск](../../02-architecture/02-domain-model/joining-contract-traceability/final-audit.md). AUD-23 документационно согласован, технические гарантии и CI открыты. OQ-CT-02 не закрыт.

Итог AUD-24: FN-01–07 концептуально согласованы; [документационная оценка](../../02-architecture/02-domain-model/joining-contract-traceability/final-audit.md) Ready for Review (Готово к рассмотрению). AUD-24 In Progress (В работе) до завершения FN-06. Технический допуск не подтверждён; OQ-CT-02 открыт. Далее TD-01.


**Актуальное решение 02.12.2026:** FIN-01–06 завершены в документационном объёме; CT001-AUD-24 Closed (Закрыт) в документационном объёме, CI 46875142659 Passed (Пройдено). [Итог и остаточные задачи](../../02-architecture/02-domain-model/joining-contract-traceability/final-audit.md). Технические TD/PoC и OQ-CT-02 остаются открытыми; следующий предмет — CT-014. Предыдущие записи отражают историю, а не текущую очередь аудита.
