from logtools import parse_line

GOOD = ('203.0.113.7 - - [10/Mar/2026:09:00:07 +0000] '
        '"GET /menu HTTP/1.1" 200 2048')
REDIRECT = ('192.0.2.10 - - [10/Mar/2026:10:15:30 +0000] '
            '"GET /old-menu HTTP/1.1" 301 -')


def test_good_line():
    entry = parse_line(GOOD)
    assert entry["ip"] == "203.0.113.7"
    assert entry["status"] == 200
    assert entry["size"] == 2048


def test_redirect_has_no_size():
    entry = parse_line(REDIRECT)
    assert entry["size"] == 0


def test_garbage_gives_none():
    assert parse_line("hello") is None
