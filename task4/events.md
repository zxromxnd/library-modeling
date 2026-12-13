| Стан | Подія, умова та дія | Наступний стан |
|---|---|---|
| [*] | Завершення або вхід | Received |
| Received | / перевірити записи та дати | Validation |
| [*] | Завершення або вхід | FindRecords |
| FindRecords | recordsResult | RecordsResult |
| RecordsResult | Завершення або вхід | [*] |
| [*] | Завершення або вхід | CheckDates |
| CheckDates | datesValidated | DatesResult |
| DatesResult | Завершення або вхід | [*] |
| Validation | Завершення або вхід | Decision |
| Decision | [є помилки] / зібрати всі незалежні помилки | Failure |
| Decision | [помилок немає] / createLoanIfAvailable | AtomicIssue |
| AtomicIssue | created(loanId, dueOn) | Success |
| AtomicIssue | unavailable | Failure |
| AtomicIssue | rolledBack(storageError) | Failure |
| Success | / надіслати success(loanId, dueOn) | Delivery |
| Failure | / надіслати rejected(errors) або failed(storageError) | Delivery |
| Delivery | resultReceived | DeliveryDecision |
| DeliveryDecision | [readerNotFound у помилках] / показати помилки та запропонувати реєстрацію | RegistrationChoice |
| DeliveryDecision | [readerNotFound відсутній] / показати результат | Displayed |
| Delivery | responseTimeout / показати невідомий результат | Unknown |
| RegistrationChoice | cancelRegistration / показати скасування | Cancelled |
| Cancelled | Завершення або вхід | [*] |
| RegistrationChoice | вибір бібліотекаря / UI надсилає registerReader(data) до API | Register |
| Register | API повертає registered(readerId) до UI / повторити запит видачі | Received |
| Unknown | getLoanHistory(readerId, inventory_number) | History |
| History | history | HistoryDecision |
| HistoryDecision | [збіг requestId] / показати loanId та dueOn | Displayed |
| HistoryDecision | [немає збігу] / getLoanStatus(requestId) | Status |
| History | responseTimeout / залишити повтор заблокованим | Pending |
| Status | completed / показати loanId та dueOn | Displayed |
| Status | rolledBack | Retry |
| Status | processing | Pending |
| Status | notFound | Pending |
| Status | responseTimeout | Pending |
| Pending | бібліотекар перевіряє результат / getLoanHistory | History |
| Retry | ручний повтор / новий requestId | Received |
| Retry | відмова від повтору | [*] |
| Displayed | Завершення або вхід | [*] |
