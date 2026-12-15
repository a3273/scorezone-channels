"""Provider Live (rotta /live del worker).

Usato per i canali che nel worker hanno un provider fisso diverso da
ScoreZone (Sky Sport Max, Eurosport 2, DAZN 1, Zona DAZN). /live e' la stessa
rotta usata dal player nel browser: il worker sceglie da solo il fornitore
del canale, senza cascata. La playlist non cambia MAI.
"""

from urllib.parse import quote

WORKER_BASE = "https://resolvers.simone-scorrano-2011.workers.dev"


def resolve(channel, stream):
    slug = str(stream.get("slug") or channel.get("slug") or "").strip()
    if not slug:
        raise ValueError("serve lo slug del canale")
    return {
        "url": WORKER_BASE + "/live?ch=" + quote(slug),
        "provider": "live",
        "quality": "HD",
        "headers": {},
        "extra_vlcopts": ["network-caching=10000"],
    }
