def record_purchase(db, item, amount, month):
    return db.execute(
        "INSERT INTO purchase (item, amount, month) VALUES (?, ?, ?)", (item, amount, month)
    ).lastrowid
