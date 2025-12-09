

from fastapi import APIRouter
from config.config import db_connect
from enums.enum_item_desc import Type
from model.transaction_input import InputTransaction


router = APIRouter(
    prefix="/transaction",
    tags=["Transaction"]
)

db = db_connect()

@router.post("/")
def insert_transaction(input_transaction: InputTransaction):
    doc_ref = db.collection("transaction").document(input_transaction.type.value)
    doc_ref.set(input_transaction.model_dump())
    return input_transaction

@router.get("/")
def get_transaction_list(type: Type | None = None):
    docs = db.collection("transaction").stream()
    result_filter = []

    for doc in docs:
        trans = InputTransaction.model_validate(doc.to_dict())
        if type is None or trans.type == type:
            result_filter.append(trans)

    return result_filter
