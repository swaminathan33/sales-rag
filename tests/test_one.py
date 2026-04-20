import pytest
from rag.loader import Loader
from rag.chunking import Chunking

l = Loader()
c = Chunking()

# unit testing 
def test_loader():
    assert len(l.pdfloader('C:/Users/admin/Desktop/Newfolder/Python/Agentic-Ai/projects/sales-rag/tests/test_file.pdf')) == 1

def test_chunking():
    docs = l.pdfloader('C:/Users/admin/Desktop/Newfolder/Python/Agentic-Ai/projects/sales-rag/tests/test_file.pdf')
    chunks = c.chunker(docs)
    assert len(chunks) >= 5

# integration testing
