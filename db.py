from sqlalchemy import create_engine
from models import metadata

DATABASE_URL = "postgresql://postgres:123456@localhost:5432/travel"

engine = create_engine(DATABASE_URL)
metadata.create_all(engine)