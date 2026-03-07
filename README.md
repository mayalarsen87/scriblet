# scriblet

small self-hosted markdown notes. flask + sqlite. runs on a raspberry pi fine.

![screenshot](docs/screenshot.png)

## install

```
git clone https://github.com/mayalarsen/scriblet
cd scriblet
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
flask --app scriblet run
```

Open http://localhost:5000 and start scribbling.

## features

- create / edit / delete markdown notes
- tags (space or comma separated, deduped)
- filter by tag, full-text-ish search (title + body)
- live markdown preview in editor
- export any note as a `.md` file
- dark mode that follows the os preference
- sqlite file in `instance/scriblet.sqlite` — back it up and you're done

## config

env vars:

| var | default | meaning |
| --- | --- | --- |
| `SCRIBLET_SECRET` | `dev-secret-change-me` | flask secret key, **change in prod** |
| `FLASK_RUN_PORT` | 5000 | port |

## api

There's no public api yet, but routes are simple enough to curl:

```
curl -X POST -F title=hello -F body='# hi' -F tags='work' http://localhost:5000/new
curl http://localhost:5000/n/hello/export
```

## dev

```
make install
make test
make dev
```

MIT.
