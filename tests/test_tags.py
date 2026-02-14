from scriblet.tags import parse_tags


def test_parse_tags_space():
    assert parse_tags("work urgent  draft") == ["work", "urgent", "draft"]


def test_parse_tags_comma():
    assert parse_tags("work, urgent, draft") == ["work", "urgent", "draft"]


def test_parse_tags_lowercase():
    assert parse_tags("Work URGENT") == ["work", "urgent"]


def test_parse_tags_empty():
    assert parse_tags("") == []
    assert parse_tags(None) == []


def test_parse_tags_dedup():
    from scriblet.tags import parse_tags
    assert parse_tags("work work urgent") == ["work", "urgent"]
