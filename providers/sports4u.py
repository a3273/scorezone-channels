"""Provider Sports4U (canali Sky Sport Tennis e Basket).

Usa la rotta dedicata /s4u del worker: il worker risolve il canale dal
fornitore Sports4U e serve playlist e segmenti. La playlist non cambia MAI.
"""

from urllib.parse import quote

WORKER_BASE = "https://resolvers.simone-scorrano-2011.workers.dev"


def resolve(channel, stream):
    slug = str(stream.get("slug") or channel.get("slug") or "").strip()
    if not slug:
        raise ValueError("serve lo slug del canale")
    return {
        "url": WORKER_BASE + "/s4u?ch=" + quote(slug),
        "provider": "sports4u",
        "quality": "HD",
        "headers": {},
        "extra_vlcopts": ["network-caching=10000"],
    }
