"""Simple REST API — FastAPI with in-memory storage."""

from __future__ import annotations

from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Simple API", version="1.0.0")


class ItemCreate(BaseModel):
    name: str
    price: float
    quantity: int = 1


class Item(ItemCreate):
    id: UUID


_store: dict[UUID, Item] = {}


@app.get("/items", response_model=list[Item])
async def list_items() -> list[Item]:
    return list(_store.values())


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(body: ItemCreate) -> Item:
    item = Item(id=uuid4(), **body.model_dump())
    _store[item.id] = item
    return item


@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: UUID) -> Item:
    if item_id not in _store:
        raise HTTPException(status_code=404, detail="Item not found")
    return _store[item_id]


@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: UUID, body: ItemCreate) -> Item:
    if item_id not in _store:
        raise HTTPException(status_code=404, detail="Item not found")
    item = Item(id=item_id, **body.model_dump())
    _store[item_id] = item
    return item


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: UUID) -> None:
    if item_id not in _store:
        raise HTTPException(status_code=404, detail="Item not found")
    del _store[item_id]


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
