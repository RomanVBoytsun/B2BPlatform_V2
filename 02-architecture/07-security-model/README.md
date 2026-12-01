# Модель безопасности

Описание архитектуры авторизации, границ доступа и модели угроз. Представления согласуются с основной моделью C4; взаимодействия и состояния детализируются соответствующими UML-диаграммами.

Статус: модели предстоит разработать.

[К разделу архитектуры](../README.md)

[Авторизация — Draft](01-authorization-draft.md)

[Юридические и внутренние полномочия — AUTH-01–AUTH-15](02-authority-delegation.md) — согласованная концептуальная модель МЧД + IAD.

[Root Authority — ROOT-01–ROOT-21](03-root-authority.md) — корневые полномочия и разграничение ответственности.

[Authority Bootstrap](04-authority-bootstrap.md) — согласованные BOOT-01–BOOT-12.

[Separation of Duties — совместимость ролей Владельца](05-separation-of-duties.md) — SOD-01–SOD-12.

[Critical Operations Management](06-critical-operations.md) — согласованные CRIT-01–CRIT-19 и матрица операций.

[Technical Root of Trust](07-technical-root-of-trust.md) — TRUST-01–TRUST-15.

[Secrets Management](08-secrets-management.md) — SEC-01–SEC-20.

[Key Management](09-key-management.md) — KEY-01–KEY-20 и Envelope Encryption.

[Service Identity](10-service-identity.md) — SI-01–SI-20.

[Trusted Deployment](11-trusted-deployment.md) — TD-01–TD-20.

[Independent Audit](12-independent-audit.md) — AUD-01–AUD-25.

[Break Glass](13-break-glass.md) — BG-01–BG-20.

[Compromise Recovery](14-compromise-recovery.md) — REC-01–REC-20.

[Threat Model](15-threat-model.md) — TM-01–TM-20, предварительный реестр угроз и направления проверок. Концептуальный блок Technical Root of Trust завершён; технические гарантии остаются открытыми.

[Representation Policy](16-representation-policy.md) — REP-01–REP-15.

[Management Change](17-management-change.md) — MC-01–MC-20.

[Power of Attorney Lifecycle](18-power-of-attorney-lifecycle.md) — POA-01–POA-25.

[IAD Lifecycle](19-iad-lifecycle.md) — IAD-01–IAD-30.

[Internal Approval & Signing](20-internal-approval-signing.md) — WF-01–WF-30.

[CRIT-16–CRIT-19](06-critical-operations.md): разграничение срока разрешения и применимости результата исполненной операции.
