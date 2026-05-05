from app.storage.base import StorageService
from app.storage.local import storage_service

def get_storage_service() -> StorageService:
    return storage_service
