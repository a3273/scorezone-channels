"""Provider Sports4U (canali Sky Sport Tennis e Basket).

Usa il worker con p=s4u: il worker risolve il canale dal fornitore Sports4U
e serve playlist e segmenti. La playlist non cambia MAI.
URL: /live?ch=<slug>&p=s4u -> il worker usa SEMPRE il provider s4u.
"""

from urllib.parse import quote

WORKER_BASE = "https://resolvers.simone-scorrano-2011.workers.dev"


def resolve(channel, stream):
    slug = str(stream.get("slug") or channel.get("slug") or "").strip()
    if not slug:
        raise ValueError("serve lo slug del canale")
    return {
        "url": WORKER_BASE + "/live?ch=" + quote(slug) + "&p=s4u",
        "provider": "sports4u",
        "quality": "HD",
        "headers": {},
        "extra_vlcopts": ["network-caching=10000"],
    }
