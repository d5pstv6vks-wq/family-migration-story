# Search digitised archives and libraries that offer free, keyless APIs, and print ready-made search
# links for the important archives that have no API (read those with WebFetch or the browser).
#
# usage: python3 -I archives.py "Jamaica Blue Book 1910" ["Gold Coast cocoa 1920" ...] [--n 8] [--only ia,europeana] [--links]
#
#   ia         Internet Archive: digitised books, colonial Blue Books and annual reports, travel accounts, old periodicals
#   europeana  Europeana aggregate of European libraries, archives, museums (public demo key)
#   --links    also print search URLs for archives that block scripts or have no API: Library of Congress,
#              UK National Archives, dLOC, Endangered Archives, SlaveVoyages, HathiTrust, ... (open them with WebFetch
#              or the browser; do not try to get around a site that refuses automated clients)
#
# Query with place + period + topic words. Never include a family member's name.
import json, re, sys, time, urllib.parse, urllib.request

UA = {"User-Agent": "family-history-research/1.0 (personal, non-commercial)"}


def fetch(url, as_json=True):
    for wait in (0, 5, 15):
        time.sleep(wait)
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40)
            return json.load(r) if as_json else r.read()
        except Exception as e:  # noqa: BLE001
            err = e
    print(f"   (request failed: {err})")
    return None


def ia(q, n):
    d = fetch("https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
        {"q": q, "fl[]": ["identifier", "title", "date", "mediatype", "language", "creator"], "rows": n, "output": "json"}, doseq=True))
    for doc in ((d or {}).get("response") or {}).get("docs", []):
        yield (str(doc.get("date", ""))[:4], doc.get("title"), doc.get("mediatype"), doc.get("language"),
               "https://archive.org/details/" + doc["identifier"])



def europeana(q, n):
    d = fetch("https://api.europeana.eu/record/v2/search.json?" + urllib.parse.urlencode(
        {"wskey": "api2demo", "query": q, "rows": n, "profile": "minimal"}))
    for it in (d or {}).get("items", []):
        yield ((it.get("year") or [""])[0], (it.get("title") or [""])[0], it.get("type"), ",".join(it.get("language", [])[:2]),
               it.get("guid", "").split("?")[0])


LINKS = {
    "UK National Archives, Discovery (Colonial Office files: CO 137 Jamaica, CO 96 Gold Coast, CO 583 Nigeria ...)": "https://discovery.nationalarchives.gov.uk/results/r?_q={q}",
    "Digital Library of the Caribbean (dLOC: newspapers, gazettes, maps)": "https://dloc.com/",
    "National Library of Jamaica Digital Collection": "https://nljdigital.nlj.gov.jm/",
    "Legacies of British Slavery, UCL (estates and slave compensation, by place)": "https://www.ucl.ac.uk/lbs/",
    "SlaveVoyages (trans-Atlantic and intra-American voyages)": "https://www.slavevoyages.org/",
    "British Library Endangered Archives Programme (digitised African and Caribbean records)": "https://eap.bl.uk/",
    "Caribbean and African Studies in JSTOR (open content filter)": "https://www.jstor.org/action/doBasicSearch?Query={q}",
    "Google Books": "https://www.google.com/search?tbm=bks&q={q}",
    "HathiTrust full-text search": "https://babel.hathitrust.org/cgi/ls?q1={q};anyall1=phrase;lmt=ft",
    "Library of Congress (photos, maps)": "https://www.loc.gov/photos/?q={q}",
    "Chronicling America (US press 1770-1963)": "https://www.loc.gov/collections/chronicling-america/?q={q}",
    "Gallica, BnF (French Caribbean and West Africa)": "https://gallica.bnf.fr/services/engine/search/sru?operation=searchRetrieve&query=gallica%20all%20%22{q}%22",
    "Delpher (Dutch Caribbean and Suriname press)": "https://www.delpher.nl/nl/kranten/results?query={q}",
    "Wikimedia Commons": "https://commons.wikimedia.org/w/index.php?search={q}&title=Special:MediaSearch&type=image",
}


def main():
    a = sys.argv[1:]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    n = int(opt("--n", "8"))
    only = (opt("--only") or "ia,europeana").split(",")
    skip = {opt("--n"), opt("--only")}
    qs = [x for x in a if not x.startswith("--") and x not in skip]
    srcs = {"ia": ia, "europeana": europeana}
    for q in qs:
        print(f"=== {q}")
        for name in only:
            print(f" [{name}]")
            for date_, title, kind, lang, url in srcs[name](q, n) or []:
                title = re.sub(r"\s+", " ", str(title or ""))[:110]
                print(f"  - {date_ or '????'} | {title} | {kind or ''} | {lang or ''} | {url}")
            time.sleep(1)
        if "--links" in a:
            print(" [no-API archives: open with WebFetch or the browser]")
            for k, v in LINKS.items():
                print(f"  - {k}: {v.format(q=urllib.parse.quote(q))}")


if __name__ == "__main__":
    main()
