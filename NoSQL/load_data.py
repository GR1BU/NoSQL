import json
from models import Author, Quote

# Завантаження авторів
with open("authors.json", "r", encoding="utf-8") as f:
    authors_data = json.load(f)

for a in authors_data:
    author = Author(**a).save()

# Завантаження цитат
with open("quotes.json", "r", encoding="utf-8") as f:
    quotes_data = json.load(f)

for q in quotes_data:
    author = Author.objects(fullname=q["author"]).first()
    if author:
        Quote(tags=q["tags"], author=author, quote=q["quote"]).save()

print("✅ Дані успішно імпортовано в MongoDB!")
