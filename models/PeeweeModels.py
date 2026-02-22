from peewee import (
    Model, PostgresqlDatabase,
    CharField, TextField, IntegerField, DateField, BooleanField, ForeignKeyField, AutoField
)
from config_data.config import DB_PASS


db = PostgresqlDatabase(
    database='tasks_db',
    user='user',
    password=DB_PASS,
    host='192.168.99.100',
    port=5432
)


class BaseModel(Model):
    database: PostgresqlDatabase = db

    class Meta:
        database = db


class User(BaseModel):
    user_id = IntegerField(primary_key=True)
    username = CharField()
    first_name = CharField()
    last_name = CharField(null=True)


class Task(BaseModel):
    task_id = AutoField()
    user = ForeignKeyField(User, backref="tasks")
    title = CharField()
    description = TextField(null=True)
    due_date = DateField()
    is_completed = BooleanField(default=False)

    class Meta:
        table_name = 'tasks'

class Subscription(BaseModel):
    sub_id = AutoField()
    user = ForeignKeyField(User, backref="subscriptions")
    title = CharField()
    description = TextField(null=True)
    date_of_payment = DateField()


db.connect()
db.create_tables([User, Task])
