def thu_lai(ham, lan, loai):
    for i in range(lan):
        try:
            return ham()
        except loai:
            if i == lan - 1:
                raise
