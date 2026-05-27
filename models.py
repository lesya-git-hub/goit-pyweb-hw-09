from mongoengine import Document, StringField, ListField, ReferenceField, connect
from dotenv import load_dotenv
import os


load_dotenv()

connect(
    host=os.getenv("MONGODB_URI")
)


class Author(Document):
    fullname = StringField(required=True)
    born_date = StringField()
    born_location = StringField()
    description = StringField()


class Quote(Document):
    tags = ListField(StringField())
    author = ReferenceField(Author)
    quote = StringField(required=True)