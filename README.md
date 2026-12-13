# scorezone-channels

Playlist M3U di canali sportivi italiani (Sky Sport, DAZN, Eurosport + FTA) con **due provider mixati**, entrambi risolti al volo dal [worker resolvers](https://github.com/a3273/resolvers):

| Provider | Fonte | Canali |
| --- | --- | --- |
| `scorezone` | scorezonetv.cv (feed CNCverse via testscore.pxxl.pro) | Sky Sport 24/Uno/Arena/Calcio/F1/Football/Golf/Max/MotoGP PPV, DAZN 1-11, Zona DAZN, Eurosport 1/2, Rai, Mediaset, FTA — qualità FHD e HD |
| `sports4u` | sports4u.st | Sky Sport **Basket (NBA/LBA)**, Tennis, Mix, Legend + riserve per i canali Sky e DAZN 1 |

Gli URL HLS scadono dopo pochi minuti, quindi la playlist contiene solo **URL stabili del worker** (`/sz?ch=...` e `/s4u?ch=...`): il worker rinnova i token a ogni richiesta e serve i segmenti via proxy. La playlist non cambia mai.

## Uso

```
https://raw.githubusercontent.com/a3273/scorezone-channels/main/playlist.m3u
```

- Ogni canale ha una voce per provider, in ordine di priorità (ScoreZone FHD/HD primo, Sports4U come riserva): nei player tipo VLC/iPTVappa le vedi come alternative dello stesso canale.
- I canali DAZN (1-11) e alcuni PPV si accendono solo quando c'è un evento live: se danno errore quando non c'è programmazione, è normale.
- Aggiornamento automatico via GitHub Actions ogni 6 ore.

## Struttura

- `channels.json` — definizione canali e priorità per provider
- `providers/scorezone.py`, `providers/sports4u.py` — resolver (URL del worker)
- `generate_m3u.py` — genera `playlist.m3u`, `status.json`, `version.txt`
- `base.json` — note tecniche sulle fonti
