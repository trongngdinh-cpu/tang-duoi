class Cache2:
    def __init__(self):
        self.d = {}

    def dat(self, k, v, han, gio):
        self.d[k] = (v, gio + han)

    def lay(self, k, gio):
        if k not in self.d:
            return None
        v, het = self.d[k]
        if gio < het:
            return v
        del self.d[k]
        return None

    def __len__(self):
        return len(self.d)
