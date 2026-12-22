class BocA:
    def __init__(self, sdk):
        self.sdk = sdk

    def hoi(self, tin):
        r = self.sdk.chat(tin, model="a-1")
        return r["choices"][0]["message"]["content"], r["usage"]["total"]


class BocB:
    def __init__(self, sdk):
        self.sdk = sdk

    def hoi(self, tin):
        he_thong = "\n".join(t["content"] for t in tin if t["role"] == "system")
        r = self.sdk.create(system=he_thong, turns=[(t["role"], t["content"]) for t in tin if t["role"] != "system"])
        return r.text, r.tokens_in + r.tokens_out


def tro_ly(llm, he_thong, cau):
    chu, _ = llm.hoi([{"role": "system", "content": he_thong}, {"role": "user", "content": cau}])
    return chu
