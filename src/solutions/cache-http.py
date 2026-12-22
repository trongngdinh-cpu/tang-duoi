class Cache:
    def __init__(self, lay):
        self.lay, self.d = lay, {}

    def doc(self, url, gio):
        if url in self.d and gio < self.d[url][2]:
            return self.d[url][0]
        cu = self.d.get(url)
        ma, nd, etag, han = self.lay(url, cu[1] if cu else None)
        if ma == 304:
            nd = cu[0]
        self.d[url] = (nd, etag, gio + han)
        return nd
