# The shop

| Call | Answer |
|---|---|
| `POST /orders` with `{"item": "tea", "quantity": 2}` | 201 and the number of the order. 400 when the quantity is below one |
| `GET /orders` | every order, with its number, item and quantity |
| `GET /orders/7` | the order 7. 404 when there is none |

After a crash of the database the shop answers again. An order that was answered with 201 survives the crash.
