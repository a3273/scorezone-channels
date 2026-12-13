"""Provider Sports4U (sports4u.st).

Fonte dei canali che su ScoreZone mancano: Sky Sport Basket (NBA/LBA),
Tennis, Mix, Legend, piu' riserve per i canali Sky e DAZN 1.
Il worker supera da solo il gate anti-bot (prova di lavoro PBKDF2 +
clearance 30 min in cache), firma il link watch (valido 150 s) e serve i
segmenti via proxy /s4u-seg. La playlist non cambia MAI.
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
