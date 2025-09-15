import uuid

# 全局对象存储
_object_store = {}

def save_object(obj) -> str:
    """保存对象并返回唯一 ID"""
    obj_id = str(uuid.uuid4())
    _object_store[obj_id] = obj
    return obj_id

def get_object(obj_id: str):
    """通过 ID 获取对象"""
    return _object_store.get(obj_id)

def remove_object(obj_id: str):
    """删除对象"""
    if obj_id in _object_store:
        del _object_store[obj_id]
