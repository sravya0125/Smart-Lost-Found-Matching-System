from fastapi import APIRouter, HTTPException
from models import Item, ItemResponse
from storage import found_items, found_ids
from utils import log_action

router = APIRouter(prefix='/found-items', tags=['Found Items'])


@router.post('/', response_model=ItemResponse, status_code=201)
@log_action
def register_found_item(item: Item):
    item_id = next(found_ids)
    record = ItemResponse(id=item_id, **item.model_dump())
    found_items[item_id] = record
    return record


@router.get('/', response_model=list[ItemResponse])
def view_found_items():
    return list(found_items.values())


@router.get('/{item_id}', response_model=ItemResponse)
def view_found_item(item_id: int):
    if item_id not in found_items:
        raise HTTPException(status_code=404, detail='Found item not found')
    return found_items[item_id]


@router.put('/{item_id}', response_model=ItemResponse)
@log_action
def update_found_item(item_id: int, item: Item):
    view_found_item(item_id)
    record = ItemResponse(id=item_id, **item.model_dump())
    found_items[item_id] = record
    return record


@router.delete('/{item_id}')
@log_action
def delete_found_item(item_id: int):
    view_found_item(item_id)
    del found_items[item_id]
    return {'message': 'Found item deleted successfully'}
