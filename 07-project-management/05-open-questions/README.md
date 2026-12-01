# Открытые вопросы

Вопросы, требующие уточнения или решения владельца проекта; основания, варианты и статус рассмотрения.

Статус: структура подготовлена; содержание ведётся по мере выполнения работ.

[К управлению проектом](../README.md)

## Договорная модель

| ID | Вопрос | Статус |
|---|---|---|
| OQ-CT-01 | Организационная модель Владельца: отдельная Owner Business DB; Владелец не может быть Пользователем или Клиентом; [OM-01–OM-09](../../02-architecture/02-domain-model/03-organizational-model.md) | Закрыт |
| OQ-CT-02 | Проработка 15 типов договоров: ответственный за ведение, авторитетный источник, роли и полномочия. Терминология и CT-001 вариант Б (JC-01–JC-20) согласованы; следующий вопрос — порядок подтверждения и вступления договора в силу, далее детальные переходы и связь с тенантом. | В работе |

Основание: [согласованное распределение договоров](../../02-architecture/02-domain-model/02-contract-types.md).

В рамках OQ-CT-02 согласованы [SM-01–SM-03 и матрица применимости](../../02-architecture/02-domain-model/06-contract-signing.md). Согласованы вариант Б (ПЭП + УКЭП, расширяемость для УНЭП) и ES-01–ES-10 в том же документе. Согласованы ES-11–ES-15 и уточнения ES-02/03: двусторонние договоры на портале только УКЭП. EIA отложено. Согласованы [AUTH-01–AUTH-15, вариант Б (МЧД + IAD)](../../02-architecture/07-security-model/02-authority-delegation.md). Согласованы [ROOT-01–ROOT-21](../../02-architecture/07-security-model/03-root-authority.md) и [подключение Клиента — вариант Б](../../02-architecture/03-business-processes/02-client-onboarding.md), заменяющее обязательное ручное хозяйственное согласование в B.2. Согласованы [Authority Bootstrap, BOOT-01–BOOT-12](../../02-architecture/07-security-model/04-authority-bootstrap.md). Согласованы [SOD-01–SOD-12, вариант Б](../../02-architecture/07-security-model/05-separation-of-duties.md). Согласованы [CRIT-01–CRIT-15 и матрица критических операций, вариант Б](../../02-architecture/07-security-model/06-critical-operations.md). Согласованы [TRUST-01–TRUST-15, вариант Б](../../02-architecture/07-security-model/07-technical-root-of-trust.md). Согласованы [SEC-01–SEC-20, вариант Б](../../02-architecture/07-security-model/08-secrets-management.md). Согласованы [KEY-01–KEY-20, вариант Б](../../02-architecture/07-security-model/09-key-management.md). Согласованы [SI-01–SI-20, вариант Б](../../02-architecture/07-security-model/10-service-identity.md). Согласованы [TD-01–TD-20, вариант Б](../../02-architecture/07-security-model/11-trusted-deployment.md). Согласованы [AUD-01–AUD-25, вариант Б](../../02-architecture/07-security-model/12-independent-audit.md). Согласованы [BG-01–BG-20, вариант Б](../../02-architecture/07-security-model/13-break-glass.md). Согласованы [REC-01–REC-20, вариант Б](../../02-architecture/07-security-model/14-compromise-recovery.md). Согласованы [TM-01–TM-20, вариант Б](../../02-architecture/07-security-model/15-threat-model.md). Концептуальный блок Technical Root of Trust завершён; фактические оценки рисков, технические гарантии и PoC открыты. Согласованы [REP-01–REP-15, вариант Б](../../02-architecture/07-security-model/16-representation-policy.md). Вариант Б1 и ограничение MVP отдельно не согласованы. Согласованы [MC-01–MC-20, вариант Б](../../02-architecture/07-security-model/17-management-change.md). Согласованы [POA-01–POA-25, вариант Б](../../02-architecture/07-security-model/18-power-of-attorney-lifecycle.md). Следующий вопрос — IAD Lifecycle; детали подключения, корневых полномочий и технического Bootstrap открыты. JC-21–JC-30 пока не согласованы.
