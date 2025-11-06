from mongoengine import Document, StringField, ReferenceField, ListField, connect

# Підключення до MongoDB Atlas
connect(
    db="quotes_db",
    host="mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority"
)

# Модель автора
class Author(Document):
    fullname = StringField(required=True)
    born_date = StringField()
    born_location = StringField()
    description = StringField()

# Модель цитати
class Quote(Document):
    tags = ListField(StringField())
    author = ReferenceField(Author)
    quote = StringField(required=True)
