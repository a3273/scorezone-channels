"""Provider Sports4U (canali Sky Sport Tennis e Basket).

Fino alla v13.8 il worker li serviva dalla rotta /s4u (sports4u.st), che pero'
rifiuta il worker a raffica (playlist 503, segmenti 404/403): nel browser si
vedevano lo stesso perche' il player del worker usa /live, nell'app IPTV no.

Dalla v13.9 del worker i due canali hanno un provider fisso diverso (ntv), e
la rotta giusta e' /live?ch=<slug>: il worker sceglie da solo il provider del
canale (un canale = un provider, nessuna cascata). La playlist non cambia MAI.
"""

from urllib.parse import quote

WORKER_BASE = "https://resolvers.simone-scorrano-2011.workers.dev"


def resolve(channel, stream):
    slug = str(stream.get("slug") or channel.get("slug") or "").strip()
    if not slug:
        raise ValueError("serve lo slug del canale")
    return {
        "url": WORKER_BASE + "/live?ch=" + quote(slug),
        "provider": "sports4u",
        "quality": "HD",
        "headers": {},
        "extra_vlcopts": ["network-caching=10000"],
    }
