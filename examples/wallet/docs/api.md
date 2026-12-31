# The wallet's API

- `GET /accounts` answers every account with its balance, in cents.
- `POST /deposit` with an `account` and an `amount` in cents answers the new balance: 400 unless amount is above zero, 404 if there is no such account.
- `POST /withdraw` takes the same and answers the same, and also 409 when the balance is too low.

What was answered with 200 survives a crash.
