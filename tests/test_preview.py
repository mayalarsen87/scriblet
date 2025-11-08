def test_preview_empty(client):
    r = client.post("/preview", data={"body": ""})
    assert r.status_code == 200


def test_preview_simple(client):
    r = client.post("/preview", data={"body": "**bold**"})
    assert b"<strong>bold</strong>" in r.data


def test_preview_code_fence(client):
    r = client.post("/preview", data={"body": "```\nx = 1\n```"})
    assert b"<code" in r.data
