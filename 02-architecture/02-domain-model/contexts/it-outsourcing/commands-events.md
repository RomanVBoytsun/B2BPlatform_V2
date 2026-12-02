# CT-014 — команды и доменные события

**Статус:** Accepted (Согласовано), 02.12.2026 — концептуальный перечень, не API и не окончательная схема сообщений.

[DDD-паспорт](README.md) · [CT-014](../../07-it-outsourcing-contract.md)

![Команда, проверка и доменное событие](../../../diagrams/ct-014-ddd-command-event.svg)

Команда выражает намерение; событие фиксирует совершившийся бизнес-факт. Получатель самостоятельно принимает решение в пределах своей ответственности. Отказ не публикуется как успешный факт; причина и аудит сохраняются по применимой политике.

## 1. Перечень команд и событий

### 1.1. Contract Management

| Команда | Доменное событие |
|---|---|
| RegisterContract | ContractRegistered |
| ActivateContract | ContractActivated |
| AddServicePosition | ServicePositionAdded |
| AmendServicePosition | ServicePositionAmended |
| TerminateContract | ContractTerminated |

### 1.2. Service Fulfilment

| Команда | Доменное событие |
|---|---|
| RegisterRequest | RequestRegistered |
| AcceptRequest | RequestAccepted |
| RejectRequest | RequestRejected |
| RegisterIncident | IncidentRegistered |
| RegisterChange | ChangeRegistered |
| GeneratePlannedWorkItem | WorkItemGenerated |
| AssignWorkItem | WorkItemAssigned |
| StartWorkItem | WorkItemStarted |
| CompleteWorkItem | WorkItemCompleted |
| CancelWorkItem | WorkItemCancelled |
| CreateTask | TaskCreated |
| AssignTask | TaskAssigned |
| BlockTask | TaskBlocked |
| ResumeTask | TaskResumed |
| CompleteTask | TaskCompleted |
| SubmitWorkResult | WorkResultSubmitted |
| CorrectWorkResult | WorkResultCorrected |

### 1.3. SLA Management

| Команда | Доменное событие |
|---|---|
| StartSLAMeasurement | SLAMeasurementStarted |
| PauseSLAMeasurement | SLAMeasurementPaused |
| ResumeSLAMeasurement | SLAMeasurementResumed |
| CompleteSLAMeasurement | SLAMeasurementCompleted |
| RecalculateSLA | SLARecalculated |
| EvaluateSLABreach | SLABreached (только при подтверждённом нарушении) |

### 1.4. Service Acceptance

| Команда | Доменное событие |
|---|---|
| StartAcceptance | AcceptanceStarted |
| AcceptResult | ResultAccepted |
| PartiallyAcceptResult | ResultPartiallyAccepted |
| RejectResult | ResultRejected |
| ReturnResultForRework | ResultReturnedForRework |

### 1.5. Financial Settlement

| Команда | Доменное событие |
|---|---|
| RegisterAcceptedVolume | AcceptedVolumeRegistered |
| CalculateSettlement | SettlementCalculated |
| GenerateFinancialDocument | FinancialDocumentGenerated |
| CorrectSettlement | SettlementCorrected |
| RegisterPayment | PaymentRegistered |

Всего 38 пар. Перечень не исчерпывающий: ранее согласованные операции переназначения, возобновления, отзыва, сверки и другие операции CT-014 сохраняются; окончательное покрытие переходов проверяется отдельно. Событие о нарушении SLA возникает только при подтверждённом нарушении. Наименования концептуальные; юридическое вступление договора в силу не подменяется технической активацией.

## 2. IT-DDD-11–20

| ID | Согласованное правило |
|---|---|
| IT-DDD-11 | Команда обрабатывается авторитетным владельцем данных. |
| IT-DDD-12 | Перед выполнением проверяются полномочия и бизнес-инварианты. |
| IT-DDD-13 | Событие публикуется только после фиксации соответствующего бизнес-факта. |
| IT-DDD-14 | Повторная обработка команд и событий идемпотентна. |
| IT-DDD-15 | События не предоставляют получателю право прямой записи в чужие данные. |
| IT-DDD-16 | Контракты событий версионируются. |
| IT-DDD-17 | Сохраняется причинно-следственная связь операций. |
| IT-DDD-18 | Для значимых событий предусматриваются гарантии доставки, повторной обработки и сверки. |
| IT-DDD-19 | Межконтекстные события не заменяют авторитетную проверку критических условий. |
| IT-DDD-20 | Применяются ранее согласованные принципы TD-03 и TD-08 с отдельной проверкой применимости к CT-014. |

Ссылки на принципы [TD-03](../../joining-contract-traceability/td-03-transactions.md) и [TD-08](../../joining-contract-traceability/td-08-domain-events.md) не означают автоматического переноса конкретных технических решений CT-001. Механизм устойчивой публикации, границы транзакций, схема идентификаторов и доказательства доставки открыты.

## 3. Следующий пакет

Межконтекстные контракты: семантика передаваемых данных, источник, получатель, версия, критичность, проверка актуальности и отказные сценарии. Физические протоколы и микросервисы не утверждены.
