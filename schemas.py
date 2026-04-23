# 创建数据结构
from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    username: str
    password: str
    role: Optional[str] = "user"  # user, admin

class UserResponse(BaseModel):
    id: int
    username: str
    role: str

# // 创建 Ticket 数据结构
class TicketCreate(BaseModel):
    title: str
    content: str
    # user_id: int

# // 创建 Message 数据结构
class MessageCreate(BaseModel):
    content: str
    ticket_id: int

# 用户更新数据结构（管理员用）
class UserUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None  # user, admin

# 工单更新数据结构（管理员用）
class TicketUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None