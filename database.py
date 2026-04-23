from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 👉 修改成你的数据库信息
DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/fastapi_demo"

engine = create_engine(
    DATABASE_URL,
    echo=True  # 打印SQL，方便调试
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()