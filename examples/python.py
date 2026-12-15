import os

from crawlora_opensea import OpenSeaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with OpenSeaClient(api_key=api_key) as client:
    collection = client.collection(slug='cryptopunks')
    print('collection', collection)
    rankings = client.rankings(limit=3)
    print('rankings', rankings)
