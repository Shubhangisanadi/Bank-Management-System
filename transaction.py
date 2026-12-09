from datetime import datetime


class Transaction:

    def __init__(self, txn_type, amount, details=""):
        self.txn_type = txn_type
        self.amount = amount
        self.details = details
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "txn_type": self.txn_type,
            "amount": self.amount,
            "details": self.details,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data):
        txn = cls(
            txn_type=data["txn_type"],
            amount=data["amount"],
            details=data.get("details", ""),
        )
        txn.timestamp = data.get("timestamp", "")
        return txn

    def __str__(self):
        detail_part = f" ({self.details})" if self.details else ""
        return f"[{self.timestamp}] {self.txn_type}: {self.amount}{detail_part}"