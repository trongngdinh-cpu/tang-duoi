import re
from html.parser import HTMLParser

BO = {"script", "style", "nav", "header", "footer", "aside"}
KHOI = {"p", "div", "h1", "h2", "h3", "li", "tr", "br", "ul", "ol", "table"}
DAU = {"h1": "# ", "h2": "## ", "h3": "### ", "li": "- "}


class Doc(HTMLParser):
    def __init__(self):
        super().__init__()
        self.manh, self.sau = [], 0

    def handle_starttag(self, the, _):
        if the in BO:
            self.sau += 1
        elif not self.sau:
            if the in KHOI:
                self.manh.append("\n" + DAU.get(the, ""))
            elif the in ("td", "th"):
                self.manh.append(" | ")

    def handle_endtag(self, the):
        if the in BO:
            self.sau = max(0, self.sau - 1)
        elif not self.sau and the in KHOI:
            self.manh.append("\n")

    def handle_data(self, chu):
        if not self.sau:
            self.manh.append(re.sub(r"\s+", " ", chu))


def chu(html):
    d = Doc()
    d.feed(html)
    d.close()
    dong = (" ".join(x.split()).removeprefix("| ") for x in "".join(d.manh).split("\n"))
    return "\n".join(x for x in dong if x)
