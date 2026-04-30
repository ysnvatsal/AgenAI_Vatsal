from app.rag import RetailRAG

def test_chunk_text():
    rag = RetailRAG()
    chunks = rag.chunk_text("hello world " * 100, chunk_size=20)
    assert len(chunks) > 1