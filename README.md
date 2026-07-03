# Django Unchained

## Frontier Chosen

Bounty Board

## Description

A REST API built using Django REST Framework for managing Wild West bounty records. Users can register, log in using JWT authentication, and perform CRUD operations on their own bounties.

## Features

- User Registration
- JWT Authentication
- Create, Read, Update and Delete Bounties
- Ownership Protection
- Reward Validation

## Bonus Features

### Rate Limiting

Implemented using Django REST Framework throttling.

- Anonymous users: 10 requests/minute
- Authenticated users: 20 requests/minute

### Caching

Implemented using Django Local Memory Cache.

The bounty list endpoint is cached and the cache is automatically invalidated whenever a bounty is created, updated, or deleted.

## Installation

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## API Endpoints

- POST `/api/auth/register/`
- POST `/api/auth/login/`
- POST `/api/auth/refresh/`
- GET `/api/bounties/`
- POST `/api/bounties/`
- GET `/api/bounties/<id>/`
- PUT `/api/bounties/<id>/`
- PATCH `/api/bounties/<id>/`
- DELETE `/api/bounties/<id>/`