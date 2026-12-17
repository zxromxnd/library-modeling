# Перевірка 17 грудня

[Джерела рішень](provenance.md) · [Відповіді](answers-2026-12-17.txt)

- [78d5271](https://github.com/zxromxnd/library-modeling/commit/78d52716068ca86ab6121a09a07dd59ba1064d33) Первинні повідомлення та власні відповіді до A9, A13, A14.
- [1a3ab65](https://github.com/zxromxnd/library-modeling/commit/1a3ab653b6a39c9ba07b25fb86d185bdb0fca9d8) A9. Підстави для компонентів і залежностей, трасування пошуку та перевірки стану.
- [93026a3](https://github.com/zxromxnd/library-modeling/commit/93026a39cc7f0125e667861dfd9097920e4ae23f) A13. Порти на межах HTTP і SQL, оновлений SVG.
- [e7c329e](https://github.com/zxromxnd/library-modeling/commit/e7c329e872071384096ff068be92b7ee77146430) A14. Службова таблиця поза предметною ER, збереження стану й ручний повтор.
- [47fc993](https://github.com/zxromxnd/library-modeling/commit/47fc9936223e5ec38a92bdc4528500b1d85778a9) A10. Окремі рядки історії та стану запиту.

Для S10 звірено виклики getLoanHistory → findLoans і getLoanStatus → findRequest. У таблиці операцій кожен рядок має чотири стовпці. У процесі перехід Status → Retry дозволено лише для rolledBack. Стани processing, notFound і тайм-аут ведуть у Pending.

## Перевірка 13 грудня


[Діалог](dialog.md) · [Критерії](../spec.md)

| Перевірка | Критерій | Зміни |
|---|---|---|
| За рев’ю замінено flowchart на PlantUML із портами, наданими та потрібними інтерфейсами й окремою БД. | A9, A13 | [521824135ee9](https://github.com/zxromxnd/library-modeling/commit/521824135ee9) |
| Історія за читачем та примірником не ідентифікувала конкретний запит. Додано читання стану через чинні шари. | A14 | [25ae7966366d](https://github.com/zxromxnd/library-modeling/commit/25ae7966366d) |
| У трасуванні validateSession згадувалась лише видача. Доступ до всіх операцій перевіряє API. | A5, A9 | [f624782ca658](https://github.com/zxromxnd/library-modeling/commit/f624782ca658) |

## Попередній аудит

# Аудит завдання 5

Джерела перевірки: рев’ю, [письмові рішення](decisions-2026-12-11.md), [специфікація](../spec.md), моделі та сценарії UC-L01.

## Розбіжності та виправлення

| Розбіжність | Уточнення входу | Зміна моделі | Результат |
|---|---|---|---|
| Бракувало явного компонента аутентифікації. | Відповідь 22; A1, A5 | [0cf7ce5](https://github.com/zxromxnd/library-modeling/commit/0cf7ce5) | Додано аутентифікацію. Вхід обмежує доступ працівниками, автора видачі не зберігаємо. |
| findCopy був у контрактах, але його не було у sequence. | e5f2f3a03adf | [4093469116c2](https://github.com/zxromxnd/library-modeling/commit/4093469116c2) | Додано окрему взаємодію пошуку перед видачею; пошук не резервує примірник. |
| Номер примірника був позначений по-різному. | 2cb05fd685eb | [33e753df5ac0](https://github.com/zxromxnd/library-modeling/commit/33e753df5ac0) | У контрактах і sequence використано inventory_number; різні назви операцій рівнів зіставлено в таблиці. |

## Походження перевірок

Поточні спостереження й рішення збережено у відповідях. Пункти, розглянуті за підказками рев’ю, перевіряються разом із моделями. Попередній аудит збережено в [історичному файлі](audit-before-2026-12-11.md).

## Додаткові уточнення

- A11: 4df18ec6366a → 5e73cc93044a. Облікові записи й сесії явно поза обсягом предметної ER; прибрано IAccountStore і твердження про службові дані в предметній БД.
- A12: b03cc9dcdfc8 → 02ff679256b4. IIssueCopy та IDataSession замінено залежностями; кола містять лише назви інтерфейсів, операції перенесено до контрактів.

Трасування всіх компонентів і залежностей наведено в [contracts.md](../contracts.md). Аутентифікація є власною знахідкою з відповіді 22, виправленою в 0cf7ce5; цей коміт збережено в топ-3.

## Відтворення

У корені проєкту з Java та PlantUML 1.2025.10 виконайте

```sh
java -jar plantuml.jar -charset UTF-8 -tsvg task5/model/components.puml
java -Dfile.encoding=UTF-8 -jar plantuml.jar -metadata task5/model/components.svg
```

Зіставте вбудований текст від @startuml до @enduml з [джерелом](../model/components.puml). На [діаграмі](../model/components.svg) перевірте два кінці HTTP та вихід SQL з Data Access, надані й потрібні інтерфейси. Для структурної перевірки попередніх моделей виконайте `python tools/check_models.py`.
