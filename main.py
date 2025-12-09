#from typing import Optional
# import firebase_admin as firebase
# from firebase_admin import credentials, firestore
from fastapi import FastAPI as fapi
# from pydantic import BaseModel as bm
from enum import Enum as enum
from config.config import db_connect
from enums.enum_item_desc import Method, Type
from model.transaction_input import InputTransaction

db = db_connect()

application = fapi()

#post method
@application.post("/transaction/")
def insert_transaction(input_transaction:InputTransaction):

    """    
    #dictionary?
    data_transaction = {
        "tipe": type,
        "jumlah":amount,
        "harga":price,
        "metode":method,
        "catatan":notes
    }
    """
    transaction_list = db.collection("transaction").document(input_transaction.type.value)
    transaction_list.set(input_transaction.model_dump())
    return input_transaction

#get endpoint filter
@application.get("/transaction")
def get_transaction_list(type: Type | None = None):
    docs = db.collection("transaction").stream()
    result_filter = []

    for doc in docs:
        trans = InputTransaction.model_validate(doc.to_dict())
        if type is None or trans.type == type:
            result_filter.append(trans)

    return result_filter
 




# just a sketch


#endpoint get = biasa digunakan untuk mengambil suatu data dari server
# @application.get("/test")
# def get_tests():
#     return "hello world"

#query parameter
#@application.get("/transaction")
#def get_transaction(item:str, amount:int, price:int):
#    return f"membeli {item} dengan harga Rp{price} sebanyak {amount} buah"

#path parameter
#@application.get("/transaction/{type}")
#def get_transaction(type:str):
#    return f"sedang berada di /transaction/{type}"
