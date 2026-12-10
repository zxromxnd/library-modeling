# Контракти та трасування

| Інтерфейс | Постачальник | Споживач | Операції / джерело |
|---|---|---|---|
| ILoanAPI | API | UI | createLoan, registerReader, getLoanHistory, findCopy; S01-S11, F12 |
| IIssueCopy | Сервіс | API | issueCopy, registerReader, getLoanHistory, findCopy; F01-F12 |
| ILibraryStore | Data Access | Сервіс | findReaderAndCopy, createLoanIfAvailable, insertReader, findLoans, findCopy; ER, S01-S11, F12 |
| IDataSession | БД | Data Access | транзакції предметних даних, commit/rollback; F04-F05, F10 |
| IAccountStore | БД | Аутентифікація | читання службового облікового запису та сесії; N04 |
| IAuthentication | Аутентифікація | UI, API | login, validateSession; N04 |

Сховище повертає created, unavailable або підтверджений rolledBack. Відсутня відповідь не означає rolledBack. Особистий вхід не додає зв'язку працівника до предметної Видачі. UI відображає всі незалежні помилки та пропонує перевірити історію за невідомого результату.

Службові облікові записи відокремлені логічно в тій самій БД. IAccountStore не відкриває доступ до Видачі; IDataSession не відповідає за login. Новий сервер або зовнішній провайдер не вводиться.

## Трасування компонентів і залежностей

| Компонент / залежність | Джерело і відповідальність |
|---|---|
| Бібліотекар -> UI | Єдиний актор UC-L01, показ результатів F06, усіх помилок F09 та історії F11 |
| UI requires ILoanAPI; API provides ILoanAPI | createLoan, registerReader, getLoanHistory у S01-S11; findCopy за F12 |
| API requires IIssueCopy; Сервіс provides IIssueCopy | issueCopy у всіх sequence; локальна validateDates за F02, збір помилок за F09 |
| Сервіс requires ILibraryStore; Data Access provides ILibraryStore | Читач, Примірник, Видача з ER; atomic createLoanIfAvailable за F03-F05; S07 insertReader; S10 findLoans |
| Data Access requires IDataSession; БД provides IDataSession | атомарність та підтверджений відкат S05/S09, стани AtomicIssue/Failure процесу |
| UI та API require IAuthentication; Аутентифікація provides IAuthentication | login та validateSession за N04; чинна сесія є передумовою S01-S11 |
| Аутентифікація requires IAccountStore; БД provides IAccountStore | особистий вхід N04; службові записи окремі від предметної ER, без issuedBy |

Для кожного required-інтерфейсу показаний один provider. N01-N02 стосуються UI, N03 усього шляху UI/API/Сервіс/Data Access/БД, N05 атомарного контракту сховища. Навантажувальні вимірювання належать майбутній реалізації; ця робота перевіряє узгодженість моделі.


## Відповідність операцій рівням

| UI → API | API → сервіс | Сервіс → ILibraryStore | Sequence |
|---|---|---|---|
| createLoan(request) | issueCopy(request) | findReaderAndCopy(readerId, inventory_number), createLoanIfAvailable(request) | S01-S11 |
| registerReader(data) | registerReader(data) | insertReader(data) | S07 |
| getLoanHistory(readerId, inventory_number) | getLoanHistory(readerId, inventory_number) | findLoans(readerId, inventory_number) | S10 |
| findCopy(inventory_number) | findCopy(inventory_number) | findCopy(inventory_number) | [Пошук](../task3/model/find-copy.mmd) перед видачею |

inventory_number відповідає Примірник.inventory_number; readerId - Читач.reader_id; loanId - Видача.loan_id; issuedOn і dueOn - issued_on і due_on. Різні назви createLoan, issueCopy та createLoanIfAvailable збережено як назви різних рівнів.
