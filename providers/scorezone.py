"""Provider ScoreZone (scorezonetv.cv -> testscore.pxxl.pro, feed CNCverse).

Gli URL HLS sono firmati e scadono dopo ~7-10 minuti: la playlist non puo'
contenere link diretti. Restituisce URL STABILI del worker (rotta /scz), che
risolve al volo su testscore.pxxl.pro/api/tv/channels/<id>/playback (con gli
header Origin/Referer scorezonetv.cv) e serve i segmenti via proxy /seg.

Lo slug e' quello della mappa canali del worker (v12.1): il worker prova da
solo la variante FHD (scz) e poi la HD (sczb). La playlist non cambia MAI.
URL: /live?ch=<slug>&p=scz -> il worker usa SEMPRE il provider scz.

Tutti gli ID mappati verificati con POST playback HTTP 200 il 13/12/2026.
"""

from urllib.parse import quote

WORKER_BASE = "https://resolvers.simone-scorrano-2011.workers.dev"


def resolve(channel, stream):
    slug = str(stream.get("slug") or channel.get("slug") or "").strip()
    if not slug:
        raise ValueError("serve lo slug del canale (mappa worker v12.1)")
    return {
        "url": WORKER_BASE + "/live?ch=" + quote(slug) + "&p=scz",
        "provider": "scorezone",
        "quality": "FHD/HD",
        "headers": {},
        "extra_vlcopts": ["network-caching=10000"],
    }
