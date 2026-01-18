from .utils import ANIME_DATASET_PATH, read_file


class KeywordSearch: ...


def search_query(query: str) -> list:
    results: list[dict] = []
    query: str = query.lower()
    animes: list[dict] = read_file(ANIME_DATASET_PATH)
    for anime in animes:
        eng_name: str = anime["English name"].lower()
        for name in eng_name.split():
            if query == name:
                results.append(anime)
                break
    return results
