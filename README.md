# scorezone-channels

Playlist M3U dei canali sportivi premium italiani con **due fonti**, entrambe risolte al volo dal [worker resolvers](https://github.com/a3273/resolvers) (TVNOW-CF **v12.1**):

| Gruppo | Canali | Fonte |
| --- | --- | --- |
| Sky Sport IT | Sky Sport 24, Uno, Arena, Calcio, Football, Max, Golf, F1, MotoGP (PPV), Bar (PrimeVideo) | ScoreZone (`/scz`) |
| Sky Sport IT | Sky Sport Tennis, Basket, Mix, Legend | Sports4U (`/s4u`) |
| Eurosport IT | Eurosport 1, Eurosport 2 | ScoreZone (`/scz`) |
| DAZN IT | Zona DAZN, DAZN 1 | ScoreZone (`/scz`) |

Da Sports4U arrivano **solo i canali Sky Sport non presenti su scorezonetv** (Basket, Tennis, Mix, Legend): tutto il resto è risolto via ScoreZone.

Gli URL HLS scadono dopo pochi minuti, quindi la playlist contiene solo **URL stabili del worker** (`/scz?ch=...` e `/s4u?ch=...`): il worker rinnova i token a ogni richiesta e serve i segmenti via proxy. La playlist non cambia mai.

## Uso

```
https://raw.githubusercontent.com/a3273/scorezone-channels/main/playlist.m3u
```

- Ogni canale ha una sola voce con la sua fonte: i 14 premium via ScoreZone con rotazione automatica FHD → HD (variante `sczb`: se la variante primaria non parte, il worker prova la secondaria senza cambiare URL); i 4 canali Sky Sport assenti su ScoreZone via Sports4U.
- DAZN 1 e Zona DAZN si accendono solo quando c'è un evento live: se danno errore quando non c'è programmazione, è normale.
- "Zona DAZN Serie A" non è un canale separato: è la variante HD di Zona DAZN, il worker ruota automaticamente quando la variante primaria fallisce.
- Aggiornamento automatico via GitHub Actions ogni 6 ore.

## Requisito worker v12.1

La playlist richiede il worker **v12.1** (o successiva) deployato su `resolvers.simone-scorrano-2011.workers.dev`: le rotte `/scz` e `/s4u` sono cablate nel router solo da questa versione (sulla v12.0 `/scz` cadeva nella cascade ntv, e i canali senza fallback ntv/vavoo/daddy — Football, Bar, DAZN, Eurosport, Tennis, Basket, Mix, Legend… — rispondevano 404). Verifica dopo il deploy:

```
https://resolvers.simone-scorrano-2011.workers.dev/sczfeeds?ch=sky-sport-24
https://resolvers.simone-scorrano-2011.workers.dev/s4ufeeds?ch=sky-sport-basket
```

## Struttura

- `channels.json` — definizione canali (slug della mappa worker v12.1)
- `providers/scorezone.py` — resolver ScoreZone (URL del worker, rotta `/scz`)
- `providers/sports4u.py` — resolver Sports4U (URL del worker, rotta `/s4u`)
- `generate_m3u.py` — genera `playlist.m3u`, `status.json`, `version.txt`
- `base.json` — note tecniche sulle fonti
- `.github/workflows/generate-m3u.yml` — rigenera la playlist a ogni push su `main` (o a mano)
- `.github/workflows/update.yml` — refresh programmato ogni 6 ore con commit automatico `[skip ci]`
