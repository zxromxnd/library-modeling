# Аудит моделі від 03.12.2026

Технічна перевірка Codex за збереженими відповідями та критеріями. Кожне уточнення spec зафіксовано перед регенерацією, кожне виправлення має окремий коміт.

| Критерій | Виявлена розбіжність | Вхід | Виправлення |
|---|---|---|---|
| Q8 | S07 не розділяв успішне створення і відмову після реєстрації. | [spec 7b1f9ba](https://github.com/zxromxnd/library-modeling/commit/7b1f9ba46e4ad193044843c70e94e2eae6fd90f8) · [запис перевірки](2026-12-03-Q8.md) | [edff380](https://github.com/zxromxnd/library-modeling/commit/edff380533799dd9268572118ee71e96bbc59210) |
| Q9 | S10 показував лише збережену видачу та не описував порожню історію. | [spec 52d2eb5](https://github.com/zxromxnd/library-modeling/commit/52d2eb58cc8d20ca20500d1dab82a3a087c9aa32) · [запис перевірки](2026-12-03-Q9.md) | [4eeb3a0](https://github.com/zxromxnd/library-modeling/commit/4eeb3a07dae4fb36c100e2b03c99bf4833d91d64) |
| Q10 | У частини викликів сховища бракувало activation bars. | [spec 2776ede](https://github.com/zxromxnd/library-modeling/commit/2776edef06fdd9fb912225510286b19f95f786f1) · [запис перевірки](2026-12-03-Q10.md) | [f8fb045](https://github.com/zxromxnd/library-modeling/commit/f8fb0455fd1d196962dbf065f50a716b5ed1db24) |

[Попередня перевірка](audit-before-2026-12-03.md), [запит користувача](request-2026-12-03.md), [попередні відповіді](feedback-2026-12-01.md).
