def normalize_whitespace(text: str) -> str:
    """Collapse consecutive whitespace characters into single spaces."""
    return " ".join(text.split())


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """Split text into overlapping character chunks for retrieval."""
    cleaned = normalize_whitespace(text)
    if not cleaned:
        return []
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and < chunk_size")

    chunks: list[str] = []
    start = 0
    step = chunk_size - overlap
    while start < len(cleaned):
        chunks.append(cleaned[start : start + chunk_size])
        start += step
    return chunks


def chunk_count(text: str, chunk_size: int = 500, overlap: int = 50) -> int:
    """Return the number of chunks produced for the given text."""
    return len(chunk_text(text, chunk_size=chunk_size, overlap=overlap))
