from sqlmodel import create_engine, SQLModel, Session

# 使用url创建engine
DATABASE_URL = "sqlite:///db.sqlite"
engine = create_engine(DATABASE_URL, echo=True)

# 使用engine创建SQLModel
def init_db():
    SQLModel.metadata.create_all(engine)

# 使用engine创建session
def get_session():
    with Session(engine) as session:
        yield session