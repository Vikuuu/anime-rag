import string

from .utils import ANIME_DATASET_PATH, read_file


class KeywordSearch: ...


def search_query(query: str) -> list:
    results: list[dict] = []
    query = _preprocess_text(query)
    queries: list[str] = [x for x in query.split() if "" != x.strip()]
    animes: list[dict] = read_file(ANIME_DATASET_PATH)
    for anime in animes:
        eng_name: str = _preprocess_text(anime["English name"])
        for name in eng_name.split():
            if name in queries:
                results.append(anime)
                break
    return results


def _preprocess_text(text: str) -> str:
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text
