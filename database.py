
import databases
import sqlalchemy
from config import config

# Stores the metadata of all database tables
metadata = sqlalchemy.MetaData()

# Creates the SQLAlchemy database engine
engine = sqlalchemy.create_engine(config.DATABASE_URL)

# Creates an asynchronous database connection
database = databases.Database(
    config.DATABASE_URL,
    force_rollback=config.DB_FORCE_ROLL_BACK
)

# Articles table
article_table = sqlalchemy.Table(
    "articles",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("body", sqlalchemy.String)
)

# Comments table
comment_table = sqlalchemy.Table(
    "comments",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("body", sqlalchemy.String),
    sqlalchemy.Column(
        "article_id",
        sqlalchemy.ForeignKey("articles.id"),
        nullable=False
    )
)

# Users table
user_table = sqlalchemy.Table(
    "users",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("email", sqlalchemy.String, unique=True, nullable=False),
    sqlalchemy.Column("password", sqlalchemy.String, nullable=False)
)

# Creates tables if they don't already exist
metadata.create_all(engine)
