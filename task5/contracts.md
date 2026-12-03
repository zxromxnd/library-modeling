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
