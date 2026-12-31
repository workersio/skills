# The wallet's API

- `GET /accounts` answers every account with its balance, in cents.
- `POST /deposit` with an `account` and an `amount` in cents answers the new balance: 400 unless amount is above zero, 404 if there is no such account.
