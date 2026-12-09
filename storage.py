import json
import os
from account import Account

DATA_FILE = "bank_data.json"


def save_accounts(accounts, filename=DATA_FILE):
    data = []
    for acc in accounts:
        data.append({
            "name": acc.name,
            "account_number": acc.account_number,
            "balance": acc.balance,
        })

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def load_accounts(filename=DATA_FILE):
    if not os.path.exists(filename):
        return []

    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            raw_data = json.loads(content)
    except (OSError, json.JSONDecodeError):
        return []

    accounts = []
    for item in raw_data:
        acc = Account(
            name=item["name"],
            account_number=item["account_number"],
            balance=item["balance"],
        )
        accounts.append(acc)

    return accounts