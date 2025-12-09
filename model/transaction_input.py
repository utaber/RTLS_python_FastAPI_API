from pydantic import BaseModel as bm
from enums.enum_item_desc import Method, Type


class InputTransaction(bm):
    type:Type
    amount:int
    price:int
#    method:Optional[str] not working anymore :<
    method:Method #| None = None
    notes:str | None = None