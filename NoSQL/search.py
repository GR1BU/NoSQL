from models import Author, Quote
import redis
import json
import re

# Підключення Redis
cache = redis.Redis(host='localhost', port=6379, db=0)

def cache_get(key):
    value = cache.get(key)
    if value:
        return json.loads(value)
    return None

def cache_set(key, value):
    cache.set(key, json.dumps(value), ex=300)  # 5 хвилин кеш

def find_by_author(name):
    regex = re.compile(name, re.IGNORECASE)
    authors = Author.objects(fullname__icontains=name)
    if not authors:
        return []
    quotes = []
    for author in authors:
        for q in Quote.objects(author=author):
            quotes.append(q.quote)
    return quotes

def find_by_tag(tag):
    regex = re.compile(tag, re.IGNORECASE)
    quotes = Quote.objects(tags__icontains=tag)
    return [q.quote for q in quotes]

def find_by_tags(tags):
    tags_list = tags.split(',')
    quotes = Quote.objects(tags__in=tags_list)
    return [q.quote for q in quotes]

def main():
    while True:
        command = input("Введіть команду (name:, tag:, tags:, exit): ").strip()
        if command == "exit":
            print("👋 Вихід")
            break

        if ':' not in command:
            print("❌ Невірний формат. Використовуйте name: або tag:")
            continue

        key, value = command.split(':', 1)
        value = value.strip()

        # Перевіряємо кеш
        cache_result = cache_get(command)
        if cache_result:
            print("⚡ Результат із кешу:")
            for q in cache_result:
                print(q)
            continue

        if key == "name":
            result = find_by_author(value)
        elif key == "tag":
            result = find_by_tag(value)
        elif key == "tags":
            result = find_by_tags(value)
        else:
            print("❌ Невідома команда")
            continue

        if result:
            for q in result:
                print(q)
            cache_set(command, result)
        else:
            print("Нічого не знайдено.")

if __name__ == "__main__":
    main()
