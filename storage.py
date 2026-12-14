from itertools import count
from models import ItemResponse

lost_items: dict[int, ItemResponse] = {}
found_items: dict[int, ItemResponse] = {}
lost_ids = count(1)
found_ids = count(1)
