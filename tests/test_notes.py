def test_index_empty(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"no notes yet" in r.data


def test_create_and_show(client):
    r = client.post("/new", data={"title": "hello", "body": "world"}, follow_redirects=True)
    assert r.status_code == 200
    assert b"hello" in r.data
    assert b"world" in r.data


def test_missing_title(client):
    r = client.post("/new", data={"title": "", "body": "x"})
    assert b"title required" in r.data


def test_edit_updates(client):
    client.post("/new", data={"title": "t1", "body": "b1"})
    r = client.post("/n/t1/edit", data={"title": "t2", "body": "b2"}, follow_redirects=True)
    assert b"t2" in r.data
    assert b"b2" in r.data
