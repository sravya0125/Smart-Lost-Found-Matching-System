from fastapi import APIRouter, HTTPException
from models import Item, ItemResponse
from storage import lost_items, lost_ids
from utils import log_action

router = APIRouter(prefix='/lost-items', tags=['Lost Items'])


@router.post('/', response_model=ItemResponse, status_code=201)
@log_action
def register_lost_item(item: Item):
    item_id = next(lost_ids)
    record = ItemResponse(id=item_id, **item.model_dump())
    lost_items[item_id] = record
    return record


@router.get('/', response_model=list[ItemResponse])
def view_lost_items():
    return list(lost_items.values())


@router.get('/{item_id}', response_model=ItemResponse)
def view_lost_item(item_id: int):
    if item_id not in lost_items:
        raise HTTPException(status_code=404, detail='Lost item not found')
    return lost_items[item_id]


@router.put('/{item_id}', response_model=ItemResponse)
@log_action
def update_lost_item(item_id: int, item: Item):
    view_lost_item(item_id)
    record = ItemResponse(id=item_id, **item.model_dump())
    lost_items[item_id] = record
    return record


@router.delete('/{item_id}')
@log_action
def delete_lost_item(item_id: int):
    view_lost_item(item_id)
    del lost_items[item_id]
    return {'message': 'Lost item deleted successfully'}
