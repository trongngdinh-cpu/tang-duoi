import sqlite3

def chuyen_tk(db, a, b, tien):
    if tien <= 0:
        return False
    try:
        with db:
            for chu, them in ((a, -tien), (b, tien)):
                if db.execute("UPDATE tk SET so_du = so_du + ? WHERE chu = ?", (them, chu)).rowcount == 0:
                    raise LookupError(chu)
    except (sqlite3.IntegrityError, LookupError):
        return False
    return True
