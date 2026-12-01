# Доменная модель

Статус: Draft (Черновик). Канонические правила: [CT-001](../../05-joining-contract.md). [Паспорт](README.md).

![Организационный инвариант](../../../diagrams/joining-ddd-invariant.svg)

## Сущности и концептуальные объекты

| Объект | Назначение |
|---|---|
| Joining Contract | Договор присоединения, contract_id |
| Contract Legal Fact | Юридический факт |
| Contract Amendment | Дополнительное соглашение |
| Contract Terms Version | Версия условий |
| Verification Result | Результат проверки |
| Contract Evidence Reference | Ссылка на доказательство |
| Contract Termination | Основание прекращения |
| Contract Replacement | Замена |
| Contract Correction | Корректировка |
| Contract Reverification | Повторная проверка |
| Contract Basis | Применимое договорное основание |

Не утверждённые классы или таблицы.

## Агрегаты-кандидаты

| Кандидат | Граница согласованности |
|---|---|
| Joining Contract Aggregate | Состояние и версия отдельного договора |
| Organization Contract Basis | Единственное действующее основание organization_id |
| Contract Correction Aggregate | Процесс корректировки |
| Contract Reverification Aggregate | Процесс повторной проверки |

JC-02/07 требуют защищённого инварианта organization_id поверх отдельных contract_id. Окончательные агрегаты открыты. Остальные инварианты JC-I01–JC-I16 и жизненные циклы — в CT-001; оригиналы неизменяемы, регистрация и независимое подтверждение разделены, доступ не равен факту действия договора.
