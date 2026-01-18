import argparse
from lib.keyword_search import search_query


def main():
    parser = argparse.ArgumentParser(
        prog="Keyword Search",
        description="Return the anime name based on the keyword search results(BM25).",
    )
    subparser = parser.add_subparsers(dest="command", help="Available command")

    search_parser = subparser.add_parser("search", help="Search anime using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            results: list[dict] = search_query(args.query)[:5]
            for i, res in enumerate(results, 1):
                print(f"{i}. {res["English name"]}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
