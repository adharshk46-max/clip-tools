"""Word-by-word caption helpers: chunking, timing, and wrapping."""
import textwrap

def chunk_words(text, words_per_chunk=3):
    """Split caption text into short on-screen chunks.

    >>> chunk_words("she called him master right there", 3)
    ['she called him', 'master right there']
    """
    if words_per_chunk<1: raise ValueError("words_per_chunk must be >= 1")
    words=text.split()
    return [" ".join(words[i:i+words_per_chunk]) for i in range(0,len(words),words_per_chunk)]

def caption_timing(text, start, end, words_per_chunk=3):
    """Distribute caption chunks evenly across [start, end] seconds.

    Returns a list of (chunk_start, chunk_end, chunk_text) tuples.
    Even distribution is a fallback when word-level timestamps from a
    transcriber (e.g. Whisper) are unavailable.
    """
    if end<=start: raise ValueError("end must be after start")
    chunks=chunk_words(text,words_per_chunk)
    if not chunks: return []
    step=(end-start)/len(chunks)
    return [(round(start+i*step,3),round(start+(i+1)*step,3),c) for i,c in enumerate(chunks)]

def wrap_caption(text, max_chars=18):
    """Wrap a caption to lines that fit the safe-zone width."""
    if max_chars<1: raise ValueError("max_chars must be >= 1")
    return textwrap.fill(text,width=max_chars)
