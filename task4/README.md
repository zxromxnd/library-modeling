# Завдання 4: Процес видачі

[DEFENSE](DEFENSE.md), [spec](spec.md), [ADR](adr/0001-design.md), [аудит](ai/audit.md). Джерела діаграм і SVG розташовані в model/.

PR: https://github.com/zxromxnd/library-modeling/pull/5

[Матеріали для власного DEFENSE](DEFENSE-FACTS.md).

## Діаграми

### process

```mermaid
stateDiagram-v2
    state "Запит отримано" as Received
    state "Паралельна перевірка" as Validation
    state "Атомарно перевірити доступність і створити" as AtomicIssue
    state "Успіх" as Success
    state "Відмова без нової видачі" as Failure
    state "Результат передано бібліотекарю" as Displayed
    state Decision <<choice>>
    [*] --> Received: бібліотекар надсилає createLoan
    Received --> Validation
    state Validation {
        state Records {
            state "Знайти читача і примірник" as FindRecords
            [*] --> FindRecords
            FindRecords --> RecordsResult: зберегти found або notFound
            RecordsResult --> [*]
        }
        --
        state Dates {
            state "Порівняти дати" as CheckDates
            [*] --> CheckDates
            CheckDates --> DatesResult: зберегти valid або invalid
            DatesResult --> [*]
        }
    }
    Validation --> Decision: обидві перевірки завершено
    Decision --> Failure: [є помилки] зібрати всі незалежні помилки
    Decision --> AtomicIssue: [дати коректні і записи існують]
    AtomicIssue --> Success: створено одну видачу
    AtomicIssue --> Failure: примірник уже виданий
    AtomicIssue --> Failure: підтверджено відкат після збою
    state "Результат невідомий" as Unknown
    state "Ручна перевірка історії" as History
    state "Запропонувати реєстрацію" as RegistrationChoice
    state "Реєстрація читача" as Register
    Failure --> RegistrationChoice: [читач відсутній] система показує всі помилки та пропонує реєстрацію
    RegistrationChoice --> Register: бібліотекар обрав реєстрацію
    RegistrationChoice --> Delivery: бібліотекар надсилає cancel, UI показує скасування без записів
    Register --> Received: читача збережено, повторити перевірки
    Register --> Delivery: API надсилає registrationFailed після підтвердженого відкату
    note right of Register
        Читач зберігається окремо від видачі.
        Відмова повторної видачі не видаляє читача.
    end note
    AtomicIssue --> Unknown: відповідь втрачено або тайм-аут
    Unknown --> History: система просить бібліотекаря перевірити історію
    state "Історія отримана" as HistoryDecision
    state "Невизначеність збережено, повтор заблоковано" as Pending
    History --> HistoryDecision: API передає history до UI
    HistoryDecision --> Displayed: [видачу знайдено] UI показує номер і строк
    HistoryDecision --> Pending: [видачу не знайдено] UI повідомляє про невизначеність
    History --> Pending: responseTimeout під час читання історії
    Pending --> [*]: завершити перегляд без повторного createLoan
    state "Передати результат через UI" as Delivery
    Success --> Delivery: API надсилає success(loanId, dueOn) до UI
    Delivery --> Displayed: UI показує результат бібліотекарю
    Delivery --> Unknown: UI отримує responseTimeout, відповідь втрачено
    Failure --> Delivery: [читач існує] API надсилає rejected(errors) до UI
    Displayed --> [*]: завершити без очікування підтвердження
```

## Відтворення

З кореня репозиторію:

```powershell
npm install --no-save @mermaid-js/mermaid-cli@12.0.0
powershell -ExecutionPolicy Bypass -File tools/render-models.ps1
python tools/check_models.py
```

Для встановленого Edge передати скрипту параметр `-BrowserPath "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"`. Перша команда встановлює інструмент рендеру; SQL, база даних або сервер застосунку не потрібні.
