# scriblet

small self-hosted markdown notes. flask + sqlite.

## install

```
git clone https://github.com/mayalarsen/scriblet
cd scriblet
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
flask --app scriblet run
```

open http://localhost:5000

## features

- create / edit / delete notes
- markdown body, rendered on view
- tags (coming soon)
- sqlite file in `instance/scriblet.sqlite`

MIT.
