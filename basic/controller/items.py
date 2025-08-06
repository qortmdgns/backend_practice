# controller/items.py
# main 파일에서 api들을 한 번에 관리할 수 없으니 분리
# router = controller
from typing import Union
from fastapi import APIRouter

router = APIRouter(
    prefix="/items",
    tags = ["items"],
    responses = {404: {"description": "Not found"}},
)

@router.get("/{item_id}")
def read_item(item_id: int, q: Union[str,None] = None):
    return {"item_id": item_id, "q": q}