from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

SQLITE_DB_PATH = "///home/santiago/repos/ddd/repository/expenshare/expenshare-sqlite.db"


engine = create_engine(f"sqlite:///{SQLITE_DB_PATH}", echo=True, future=True)
SessionFactory = sessionmaker(engine)
