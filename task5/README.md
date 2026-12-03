# Завдання 5: Архітектура

[DEFENSE](DEFENSE.md), [spec](spec.md), [ADR](adr/0001-design.md), [аудит](ai/audit.md). Джерела діаграм і SVG розташовані в model/.

PR: https://github.com/zxromxnd/library-modeling/pull/6

[Матеріали для власного DEFENSE](DEFENSE-FACTS.md).

## Діаграми

### components

```mermaid
flowchart LR
    user["Бібліотекар"]
    subgraph boundary["Система обліку бібліотеки"]
      UI["«component» Робоче місце"]
      API["«component» API видачі"]
      Service["«component» Сервіс видачі"]
      Data["«component» Data Access"]
      DB[("«component» БД: предметні та службові дані")]
      IApi(("ILoanAPI: createLoan, registerReader, getLoanHistory, findCopy"))
      IService(("IIssueCopy: issueCopy, registerReader, getLoanHistory, findCopy"))
      IStore(("ILibraryStore: findReaderAndCopy, createLoanIfAvailable, insertReader, findLoans, findCopy"))
      IData(("IDataSession"))
      Auth["«component» Аутентифікація"]
      IAuth(("IAuthentication"))
      Auth -- provides --> IAuth
      UI -. requires .-> IAuth
      API -. requires .-> IAuth
      IAccounts(("IAccountStore"))
      DB -- provides --> IAccounts
      Auth -. requires .-> IAccounts
      UI -. requires .-> IApi
      API -- provides --> IApi
      API -. requires .-> IService
      Service -- provides --> IService
      Service -. requires .-> IStore
      Data -- provides --> IStore
      Data -. requires .-> IData
      DB -- provides --> IData
    end
    user --> UI
```
