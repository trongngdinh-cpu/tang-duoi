def tim(db, chu):
    return [i for (i,) in db.execute("SELECT id FROM don WHERE instr(khach, ?) > 0 ORDER BY id", (chu,))]
