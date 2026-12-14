from fastapi import APIRouter, HTTPException
from models import Item, Match
from storage import lost_items, found_items
from utils import log_action

router = APIRouter(prefix='/matches', tags=['Matching'])

weights = {
    'category': 25,
    'brand': 20,
    'color': 15,
    'location': 25,
    'date': 15
}


def normalize(value):
    return str(value).strip().casefold()


def calculate_score(lost: Item, found: Item):
    return sum(
        weight for field, weight in weights.items()
        if normalize(getattr(lost, field)) == normalize(getattr(found, field))
    )


@router.get('/{lost_item_id}', response_model=list[Match])
@log_action
def find_matches(lost_item_id: int):
    if lost_item_id not in lost_items:
        raise HTTPException(status_code=404, detail='Lost item not found')

    lost = lost_items[lost_item_id]
    matches = []

    for found in found_items.values():
        score = calculate_score(lost, found)
        if score >= 60:
            status = 'Strong potential match' if score >= 80 else 'Possible match'
            matches.append(Match(found_item=found, score=score, status=status))

    return sorted(matches, key=lambda match: match.score, reverse=True)
