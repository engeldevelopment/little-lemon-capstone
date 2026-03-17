# Capstone - Little Lemon API :rocket:

## Tecnologies

### Requirements
- Python
- uv
- Django Rest Framework
- MySqlClient


## Usage

1. Clone this project

```bash
git clone https://github.com/engeldevelopment/little-lemon-capstone.git
```
2. Install dependencies

```bash
uv sync
```
3. Configure .env file

```bash
cp .env.example .env

# Open file .env
# Change value if it´s necessary
DB_NAME=capstone
DB_USER=root
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3306
```
4. Run migrations

```bash
uv run manage.py migrate
```
5. Create a superuser
```bash
uv run manage.py createsuperuser
```
## Requests

1. Obtain Token

**Request**
```bash

curl --location 'http://127.0.0.1:8000/api-token-auth/' \
--header 'Content-Type: application/json' \
--data '{
    "username": "your",
    "password": "your"
}'
```
**Response**

It's similar that

```json
{
    "token": "c9b0b9a2fc1b700ce71a12c241523b2f93157507"
}
```

3. Create menu items

**Request**
```bash
curl --location 'http://127.0.0.1:8000/restaurant/menu/items' \
--header 'Authorization: Token <yourtoken>' \
--header 'Content-Type: application/json' \
--data '{
    "title": "New element",
    "price": "1.00",
    "inventory": 100
}'
```

**Response**

```json
{
    "id": 3,
    "title": "New element",
    "price": "1.00",
    "inventory": 100
}
```


4. Get menu items

All items.  

**Request**

```bash
curl --location 'http://127.0.0.1:8000/restaurant/menu/items' \
--header 'Authorization: Token <yourtoken>'
```

**Response*

```json
[
    {
        "id": 1,
        "title": "Menu 1",
        "price": "12.00",
        "inventory": 100
    },
    {
        "id": 2,
        "title": "Menu 2",
        "price": "1.70",
        "inventory": 50
    }
]

```

Single item.  

**Request**

```bash
curl --location 'http://127.0.0.1:8000/restaurant/menu/items/1' \
--header 'Authorization: Token <yourtoken>'
```

**Response*

```json
    {
        "id": 1,
        "title": "Menu 1",
        "price": "12.00",
        "inventory": 100
    }

```

2. Create a Reservation

**Request**

```bash

curl --location 'http://127.0.0.1:8000/restaurant/booking/tables/' \
--header 'Authorization: Token <yourtoken>' \
--header 'Content-Type: application/json' \
--data '{
    "name": "Engel Pinto",
    "no_of_guests": 2,
    "booking_date": "2026-03-17 16:00:00"
}'

```

**Response**

```json

{
    "id": 2,
    "name": "Engel Pinto",
    "no_of_guests": 2,
    "booking_date": "2026-03-17T16:00:00Z"
}

```


3. Get reservation

All reservations.  

**Request**
```bash
curl --location 'http://127.0.0.1:8000/restaurant/booking/tables' \
--header 'Authorization: Token <yourtoken>'
```

**Response**

```json
[
    {
        "id": 1,
        "name": "Angel",
        "no_of_guests": 3,
        "booking_date": "2026-03-10T20:30:00Z"
    }
]
```

Single reservation.  

**Request**
```bash
curl --location 'http://127.0.0.1:8000/restaurant/booking/tables/1' \
--header 'Authorization: Token <yourtoken>'
```

**Response**

```json
    {
        "id": 1,
        "name": "Angel",
        "no_of_guests": 3,
        "booking_date": "2026-03-10T20:30:00Z"
    }
```