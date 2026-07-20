from src.reader import chunk

def test_chunk_small():
    assert chunk("hello") == ["hello"]
