# Завдання 3: Взаємодія

[DEFENSE](DEFENSE.md), [spec](spec.md), [ADR](adr/0001-design.md), [аудит](ai/audit.md). Джерела діаграм і SVG розташовані в model/.

PR: https://github.com/zxromxnd/library-modeling/pull/4

[Матеріали для власного DEFENSE](DEFENSE-FACTS.md).

## Діаграми

### S01

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API видачі
    participant S as Сервіс видачі
    participant R as Сховище бібліотеки
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par існування записів
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: recordsResult
        deactivate R
    and дати
        S->>S: validateDates(issuedOn, dueOn)
    end
    alt записи існують і дати коректні
        S->>R: createLoanIfAvailable(request)
        activate R
        R-->>S: created(loanId, dueOn)
        deactivate R
        S-->>API: success(loanId, dueOn)
    else передумови не виконано
        S-->>API: rejected(reason)
    end
    deactivate S
    API-->>UI: result
    deactivate API
    UI-->>B: показатиРезультат(result)
```

### S02

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API видачі
    participant S as Сервіс видачі
    participant R as Сховище бібліотеки
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par існування записів
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: recordsResult
        deactivate R
    and дати
        S->>S: validateDates(issuedOn, dueOn)
    end
    opt дати коректні, читача немає
        S-->>API: rejected(readerNotFound)
    end
    deactivate S
    API-->>UI: result
    deactivate API
    UI-->>B: показати помилку та запропонувати реєстрацію або скасування
```

### S03

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API видачі
    participant S as Сервіс видачі
    participant R as Сховище бібліотеки
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par існування записів
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: recordsResult
        deactivate R
    and дати
        S->>S: validateDates(issuedOn, dueOn)
    end
    opt дати коректні, записи існують
        S->>R: createLoanIfAvailable(request)
        activate R
        R-->>S: unavailable
        deactivate R
        S-->>API: rejected(copyUnavailable)
    end
    deactivate S
    API-->>UI: result
    deactivate API
    UI-->>B: показатиРезультат(result)
```

### S04

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API видачі
    participant S as Сервіс видачі
    participant R as Сховище бібліотеки
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par існування записів
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: recordsResult
        deactivate R
    and дати
        S->>S: validateDates(issuedOn, dueOn)
    end
    opt dueOn менше issuedOn
        S-->>API: rejected(invalidDates)
    end
    deactivate S
    API-->>UI: result
    deactivate API
    UI-->>B: показатиРезультат(result)
```

### S05

```mermaid
sequenceDiagram
    actor A as Бібліотекар A
    actor B as Бібліотекар B
    participant UA as Робоче місце A
    participant UB as Робоче місце B
    participant API as API видачі
    participant S as Сервіс видачі
    participant R as Сховище бібліотеки
    par надходження A
        A->>UA: оформитиВидачу(requestA)
        UA->>API: createLoan(requestA)
    and надходження B
        B->>UB: оформитиВидачу(requestB)
        UB->>API: createLoan(requestB)
    end
    Note over API,R: Показано допустимий порядок A, потім B
    activate API
    API->>S: issueCopy(requestA)
    activate S
    par існування записів
        S->>R: findReaderAndCopy(readerA, copy101)
        activate R
        R-->>S: reader, copy
        deactivate R
    and дати
        S->>S: validateDates(requestA)
    end
    opt записи існують і дати коректні
        S->>R: createLoanIfAvailable(requestA)
        activate R
        R-->>S: created(loanId, dueOn)
        deactivate R
        S-->>API: resultA
    end
    deactivate S
    API-->>UA: resultA
    deactivate API
    UA-->>A: показатиРезультат(resultA)
    activate API
    API->>S: issueCopy(requestB)
    activate S
    par існування записів
        S->>R: findReaderAndCopy(readerB, copy101)
        activate R
        R-->>S: reader, copy
        deactivate R
    and дати
        S->>S: validateDates(requestB)
    end
    opt записи існують і дати коректні
        S->>R: createLoanIfAvailable(requestB)
        activate R
        R-->>S: unavailable
        deactivate R
        S-->>API: resultB
    end
    deactivate S
    API-->>UB: resultB
    deactivate API
    UB-->>B: показатиРезультат(resultB)
```

### S06

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API видачі
    participant S as Сервіс видачі
    participant R as Сховище бібліотеки
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par існування записів
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: recordsResult
        deactivate R
    and дати
        S->>S: validateDates(issuedOn, dueOn)
    end
    opt дати коректні, читач існує, примірника немає
        S-->>API: rejected(copyNotFound)
    end
    deactivate S
    API-->>UI: result
    deactivate API
    UI-->>B: показатиРезультат(result)
```

### S07

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API
    participant S as Сервіс бібліотеки
    participant R as Сховище
    B->>UI: зареєструватиЧитача(data)
    UI->>API: registerReader(data)
    activate API
    API->>S: registerReader(data)
    activate S
    S->>R: insertReader(data)
    activate R
    R-->>S: readerId
    deactivate R
    S-->>API: registered(readerId)
    deactivate S
    API-->>UI: registered(readerId)
    deactivate API
    UI->>API: createLoan(readerId, copyId, dates)
    activate API
    API->>S: issueCopy(request)
    activate S
    par перевірка читача та примірника
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: recordsResult
        deactivate R
    and перевірка дат
        S->>S: validateDates(dates)
    end
    alt повторні перевірки успішні
        S->>R: createLoanIfAvailable(request)
        activate R
        alt примірник доступний у момент атомарного запису
            R-->>S: created(loanId, dueOn)
            S-->>API: success(loanId, dueOn)
        else примірник уже зайнятий
            R-->>S: unavailable
            S-->>API: rejected(copyUnavailable)
        end
        deactivate R
    else помилки валідації
        S-->>API: rejected(errors)
    end
    deactivate S
    API-->>UI: result
    deactivate API
    UI-->>B: результат, реєстрацію збережено
```

### S08

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API
    participant S as Сервіс бібліотеки
    participant R as Сховище
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par перевірка записів
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: readerNotFound
        deactivate R
    and перевірка дат
        S->>S: validateDates(dates)
    end
    S->>S: collectErrors()
    alt список помилок непорожній
        S-->>API: rejected(readerNotFound, invalidDates)
    end
    deactivate S
    API-->>UI: errors
    deactivate API
    UI-->>B: показати обидві помилки та запропонувати реєстрацію
```

### S09

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API
    participant S as Сервіс бібліотеки
    participant R as Сховище
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par перевірка читача та примірника
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: recordsFound
        deactivate R
    and перевірка дат
        S->>S: validateDates(dates)
    end
    S->>R: createLoanIfAvailable(request)
    activate R
    alt сховище підтвердило відкат
        R-->>S: rolledBack(storageError)
        S-->>API: failed(storageError)
    end
    deactivate R
    deactivate S
    API-->>UI: failed(storageError)
    deactivate API
    UI-->>B: помилка збереження, видачу не створено
```

### S10

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API
    participant S as Сервіс бібліотеки
    participant R as Сховище
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par перевірка читача та примірника
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: recordsFound
        deactivate R
    and перевірка дат
        S->>S: validateDates(dates)
    end
    S->>R: createLoanIfAvailable(request)
    activate R
    alt запис підтверджено
        R-->>S: created(loanId)
        S-->>API: success(loanId)
    else відкат підтверджено серверу
        R-->>S: rolledBack(storageError)
        S-->>API: failed(storageError)
    end
    deactivate R
    deactivate S
    API--xUI: відповідь втрачено
    deactivate API
    UI->>UI: responseTimeout()
    UI-->>B: результат невідомий, перевірте історію
    B->>UI: відкритиІсторію(readerId, copyId)
    UI->>API: getLoanHistory(readerId, copyId)
    activate API
    API->>S: getLoanHistory(readerId, copyId)
    activate S
    S->>R: findLoans(readerId, copyId)
    activate R
    R-->>S: history
    deactivate R
    S-->>API: history
    deactivate S
    API-->>UI: history
    deactivate API
    UI-->>B: показатиІсторію(history)
    alt видачу знайдено
        B->>UI: завершити без повтору
    else видачу поки не знайдено
        UI-->>B: стан попереднього запиту ще потребує перевірки
    end
    Note over B,R: Відсутність запису сама не доводить завершення попереднього запиту. Автоповтору немає.
```

### S11

```mermaid
sequenceDiagram
    actor B as Бібліотекар
    participant UI as Робоче місце
    participant API as API
    participant S as Сервіс бібліотеки
    participant R as Сховище
    B->>UI: оформитиВидачу(request)
    UI->>API: createLoan(request)
    activate API
    API->>S: issueCopy(request)
    activate S
    par перевірка читача та примірника
        S->>R: findReaderAndCopy(readerId, copyId)
        activate R
        R-->>S: readerNotFound
        deactivate R
    and перевірка дат
        S->>S: validateDates(dates)
        Note right of S: У цьому сценарії дати коректні
    end
    S-->>API: rejected(readerNotFound)
    deactivate S
    API-->>UI: registrationOffered
    deactivate API
    UI-->>B: зареєструвати або скасувати
    alt бібліотекар скасовує
        B->>UI: cancelRegistration()
        UI-->>B: операцію завершено без нових записів
    end
```

## Відтворення

З кореня репозиторію:

```powershell
npm install --no-save @mermaid-js/mermaid-cli@12.0.0
powershell -ExecutionPolicy Bypass -File tools/render-models.ps1
python tools/check_models.py
```

Для встановленого Edge передати скрипту параметр `-BrowserPath "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"`. Перша команда встановлює інструмент рендеру; SQL, база даних або сервер застосунку не потрібні.
