# Brezelbote

Brezelbote is the order board of a small neighbourhood bakery: today's bakes, what is still in the basket, and pre-orders for tomorrow morning.

It is also Warden's off-lane test tenant. Walks here run on purpose with mixed fuel (personal subscription and API key) and different models per leaf, so nothing here touches the production Walk 1 lane.

## Layout

- `backend/` Django app with the bakery API (`/api/bakes/`, `/api/preorders/`)
- `frontend/` plain browser page that shows the board

## Checks

```
pip install -r backend/requirements.txt
python ./backend/manage.py test ./backend
npm --prefix ./frontend test
```
