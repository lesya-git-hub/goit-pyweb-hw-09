import json

from models import Author, Quote


# ===== LOAD AUTHORS =====

with open("authors.json", "r", encoding="utf-8") as file:
    authors = json.load(file)

    for author in authors:
        Author(
            fullname=author["fullname"],
            born_date=author["born_date"],
            born_location=author["born_location"],
            description=author["description"]
        ).save()


# ===== LOAD QUOTES =====

with open("qoutes.json", "r", encoding="utf-8") as file:
    quotes = json.load(file)

    for quote in quotes:
        author = Author.objects(fullname=quote["author"]).first()

        Quote(
            tags=quote["tags"],
            author=author,
            quote=quote["quote"]
        ).save()


print("Data successfully loaded!")