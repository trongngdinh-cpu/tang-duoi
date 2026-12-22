class MotNong:
    def fit(self, ds):
        self.cot = sorted({x for x in ds if x is not None})
        return self

    def transform(self, ds):
        return [[int(x == c) for c in self.cot] for x in ds]
