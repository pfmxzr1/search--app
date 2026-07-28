from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import os
DATABASE_URL = os.getenv("DATABASE_URL")
async_engine = create_async_engine(
    DATABASE_URL,
    pool_size=10,                # 核心连接数
    max_overflow=20,             # 峰值爆发数
    pool_recycle=3600,           # 1小时回收（PG 默认 timeout 较大，但建议保留）
    pool_pre_ping=True,          # 发送前先 ping（防连接失效）
    pool_timeout=5,              # 获取连接超时
    echo=False                   # 生产关闭日志
)
AsyncSessionLocal = sessionmaker(
    async_engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)