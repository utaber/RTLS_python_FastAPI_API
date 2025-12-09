from enum import Enum as enum


class Type(str, enum):
    def __str__(self):
        return str(self.value)
    Computer = "komputer"
    HandSanitize = "hand sanitizer"
    onePiece = "one piece"


class Method(str, enum):
    def __str__(self):
        return str(self.value)
    Cash = "tunai"
    Transfer = "Transfer"
    Installments = "nyicil"