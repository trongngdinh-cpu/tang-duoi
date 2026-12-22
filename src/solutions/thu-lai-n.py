from functools import wraps


def thu_lai(lan, loai=Exception):
    def bao(f):
        @wraps(f)
        def boc(*args, **kwargs):
            for i in range(lan):
                try:
                    return f(*args, **kwargs)
                except loai:
                    if i == lan - 1:
                        raise
        return boc
    return bao
