from .base import Source


class Scopus(Source):
    def search(self, query):
        params = {"query": f'TITLE-ABS-KEY("{query}") AND PUBYEAR > {self.start.year-1} AND PUBYEAR < {self.end.year+1}',
                  "count": min(self.limit, 25)}
        response = self.get(params, {"X-ELS-APIKey": self.token, "Accept": "application/json"})
        for x in response.json()["search-results"]["entry"]:
            yield self.article(x.get("dc:title"), x.get("prism:coverDate"), x.get("dc:creator"),
                               x.get("dc:description"), x.get("prism:doi"), url=x.get("prism:url"))
