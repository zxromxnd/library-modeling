# Контракти та трасування

## Інтерфейси

| Інтерфейс | Постачальник | Споживач | Операції | Причина виділення |
|---|---|---|---|---|
| ILoanAPI | API видачі | Робоче місце | createLoan, registerReader, getLoanHistory, getLoanStatus, findCopy | Стабільна межа клієнта; заміна серверного входу зберігає виклики UI |
| ILibraryStore | Data Access | Сервіс видачі | findReaderAndCopy, createLoanIfAvailable, insertReader, findLoans, findRequest, findCopy | Реалізацію збереження можна замінити незалежно від правил видачі |
| IAuthentication | Аутентифікація | Робоче місце, API | login, validateSession | Механізм входу можна замінити без зміни предметних операцій |

API викликає Сервіс видачі всередині застосунку. Data Access звертається до БД через SQL. Обидві залежності прямі. Порти позначають обмін HTTP між робочим місцем і API та вихід Data Access до БД через SQL. Коло позначає наданий інтерфейс, дуга позначає потрібний. IAuthentication має двох споживачів.

## Операції та результати

| API | Сервіс | ILibraryStore | Результат і відповідник sequence |
|---|---|---|---|
| createLoan(request) | issueCopy(request) | findReaderAndCopy(readerId, inventory_number); createLoanIfAvailable(request) | success(loanId, dueOn), rejected(errors), failed(storageError); S01-S11 |
| registerReader(data) | registerReader(data) | insertReader(data) | registered(readerId); S07 |
| getLoanStatus(requestId) | getLoanStatus(requestId) | findRequest(requestId) | processing, completed(loanId, dueOn), rolledBack, notFound; S10, F11, Status |
| getLoanHistory(readerId, inventory_number) | getLoanStatus(requestId) | getLoanStatus(requestId) | findRequest(requestId) | processing, completed(loanId, dueOn), rolledBack, notFound; S10, F11, Status |
| getLoanHistory(readerId, inventory_number) | findLoans(readerId, inventory_number) | history; S10 |
| findCopy(inventory_number) | findCopy(inventory_number) | findCopy(inventory_number) | copy або notFound; [спільний пошук](../task3/model/find-copy.mmd) |

request містить requestId, readerId, inventory_number, issuedOn і dueOn. readerId відповідає reader_id, loanId - loan_id, issuedOn - issued_on, dueOn - due_on. Назва inventory_number збігається з ER. createLoan, issueCopy і createLoanIfAvailable - різні рівні однієї операції, тому їхні назви збережено.

findReaderAndCopy повертає дані та помилки відсутності записів. Дати перевіряє сервіс локально. createLoanIfAvailable атомарно перевіряє доступність і створює Видачу або повертає unavailable чи rolledBack після підтвердженого відкату. Одночасні запити серіалізуються для того самого inventory_number. Пошук findCopy повертає примірник із поточною доступністю, обчисленою за активними видачами. Похідна доступність не зберігається в ER. Пошук не резервує примірник. insertReader зберігає читача незалежно від подальшого результату видачі.

Після втрати відповіді результат для UI невідомий. Порожня історія або тайм-аут її читання зберігають заборону повтору createLoan. Закриття вікна не скасовує збережену видачу.

## Стан запиту S10

UI зберігає унікальний requestId до відправлення. API передає його через issueCopy у createLoanIfAvailable. Data Access реєструє processing у службовій таблиці тієї самої БД поза предметною ER. Запис видачі та зміна стану на completed із loanId і dueOn відбуваються в одній транзакції під блокуванням запису запиту. Повторний виклик з тим самим ключем повертає наявний стан без другої видачі.

Після підтвердженого відкату окрема транзакція фіксує rolledBack. Після перезапуску сервіс звіряє незавершені записи під тим самим блокуванням. Лише після завершення попередньої транзакції та виключення пізнього запису дозволено зафіксувати відкат. Перед записом виконавець перевіряє, що стан досі processing.

findLoans збагачує історію ідентифікатором запиту через loanId. За відсутності збігу бібліотекар перевіряє статус у межах тієї самої ручної дії. Лише rolledBack після перевірки історії дозволяє новий запит з іншим ключем. Тайм-аут, processing і notFound залишають повтор заблокованим. Читання статусу не створює видачі.

## Аутентифікація та межа даних

login надає доступ працівнику, validateSession перевіряє чинність сесії. За відсутньої або простроченої сесії API відхиляє запит до виклику сервісу. Вхід у task3 є передумовою сценаріїв. Автора видачі не зберігаємо.

Внутрішня модель облікових записів і сесій поза обсягом предметної ER, оскільки вона описує бібліотечний облік. Місце та спосіб їхнього зберігання цією архітектурою не задаються. БД бібліотеки містить предметні сутності ER; залежності аутентифікації від цієї БД немає.

## Трасування компонентів

| Компонент | Вимоги | Взаємодія | Процес | Дані |
|---|---|---|---|---|
| Робоче місце | F06, F08, F11, F12; N01, N02 | UI у S01-S11, find-copy | RegistrationChoice, Delivery, Unknown, History, Status, Pending, Retry | Введення readerId, inventory_number, дат і даних читача |
| API видачі | F01, F06, F08, F11, F12; N04 | API у S01-S11, find-copy | Received, Delivery, History, Status | Параметри та результати предметних операцій |
| Сервіс видачі | F01-F12 | S у S01-S11, find-copy | Validation, Decision, AtomicIssue, History, Status | Читач, Примірник, Видача |
| Data Access | F01, F03-F05, F07, F08, F10-F12; N05 | R у S01-S11, find-copy | FindRecords, AtomicIssue, Register, History, Status | Читач, Примірник, Видача, стан запиту |
| БД бібліотеки | F04, F05, F07, F10, F11; N05 | Внутрішнє збереження за R | AtomicIssue, Register, History, Status | Автор, Видання, Примірник, Читач, Видача з ER та службова таблиця станів поза ER |
| Аутентифікація | N04 | Передумова входу S01-S11 | Передумова створення запиту | Внутрішня схема облікових записів і сесій поза обсягом ER |

## Трасування залежностей

| Залежність | Вимоги | Sequence і процес | Зміст |
|---|---|---|---|
| Бібліотекар → UI | F06, F08, F11, F12 | B → UI; RegistrationChoice, History | Дії працівника |
| UI requires ILoanAPI; API provides ILoanAPI | F01, F06, F08, F11, F12 | UI → API у S01-S11, find-copy; Received, Delivery, History, Status | Передати запит та отримати результат |
| API → Сервіс | F01-F12 | API → S, find-copy; Validation, AtomicIssue, History, Status | Виконати предметні правила |
| Сервіс requires ILibraryStore; Data Access provides ILibraryStore | F01, F03-F05, F08, F10-F12 | S → R; FindRecords, AtomicIssue, Register, History, Status | Читання й атомарне збереження |
| Data Access → БД | F04, F05, F07, F10, F11; N05 | Усередині R; AtomicIssue, Register, History, Status | Транзакції видачі та збереження стану за requestId |
| UI requires IAuthentication; Auth provides IAuthentication | N04 | Передумова входу | login |
| API requires IAuthentication; Auth provides IAuthentication | N04 | Передумова доступу до createLoan, registerReader, findCopy, getLoanHistory, getLoanStatus | validateSession |

## Поза обсягом

- Структура службової таблиці станів запитів у БД бібліотеки винесена за межі предметної ER.

- Облікові записи та сесії: внутрішня схема механізму доступу, а не предметний облік книг.
- Облік працівника у Видачі: потрібне лише обмеження доступу.
- Деталізація повернення й ведення каталогу: окремі UC; тут поглиблено видачу.
- Закупівлі та списання: не входять до погодженого домену.
- SMS і платежі: відсутні у вибраних сценаріях, зовнішні інтеграції не потрібні.
