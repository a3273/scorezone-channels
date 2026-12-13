"""Provider ScoreZone (scorezonetv.cv -> testscore.pxxl.pro, feed CNCverse).

Gli URL HLS sono firmati e scadono: la playlist non puo' contenere link
diretti. Restituisce URL STABILI del worker, che fa il resolve al volo su
testscore.pxxl.pro/api/tv/channels/<id>/playback (con gli header giusti)
e serve i segmenti via proxy /sz-seg. Il worker prova da solo la variante
FHD e poi la HD. La playlist non cambia MAI.
"""

from urllib.parse import quote

WORKER_BASE = "https://resolvers.simone-scorrano-2011.workers.dev"


def resolve(channel, stream):
    name = str(stream.get("query") or channel.get("query") or "").strip()
    if not name:
        raise ValueError("serve il nome del canale (query)")
    return {
        "url": WORKER_BASE + "/sz?ch=" + quote(name),
        "provider": "scorezone",
        "quality": "FHD/HD",
        "headers": {},
        "extra_vlcopts": ["network-caching=10000"],
    }
