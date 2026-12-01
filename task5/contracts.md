# Контракти та трасування

| Інтерфейс | Постачальник | Споживач | Операції / джерело |
|---|---|---|---|
| ILoanAPI | API | UI | createLoan, registerReader, getLoanHistory; S01-S11 |
| IIssueCopy | Сервіс | API | issueCopy, registerReader, getLoanHistory; F01-F11 |
| ILibraryStore | Data Access | Сервіс | findReaderAndCopy, createLoanIfAvailable, insertReader, findLoans; ER та S01-S11 |
| IDataSession | БД | Data Access, Аутентифікація | атомарні операції, читання службових облікових записів; P2, N04 |
| IAuthentication | Аутентифікація | UI, API | login, validateSession; N04 |

Сховище повертає created, unavailable або підтверджений rolledBack. Відсутня відповідь не означає rolledBack. Особистий вхід не додає зв'язку працівника до предметної Видачі. UI відображає всі незалежні помилки та пропонує перевірити історію за невідомого результату.
