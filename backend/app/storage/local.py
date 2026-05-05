import os
import aiofiles
from typing import BinaryIO
from app.storage.base import StorageService

class LocalStorage(StorageService):
    def __init__(self, base_dir: str = "./storage"):
        self.base_dir = base_dir
        os.makedirs(self.base_dir, exist_ok=True)
        
    def _get_full_path(self, file_path: str) -> str:
        return os.path.join(self.base_dir, file_path)

    async def save(self, file_path: str, content: BinaryIO) -> str:
        full_path = self._get_full_path(file_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        async with aiofiles.open(full_path, 'wb') as out_file:
            # If it's an async SpooledTemporaryFile from FastAPI
            if hasattr(content, "read"):
                # Read all contents. In production, chunk this.
                data = content.read()
                if hasattr(data, "__await__"):
                    data = await data
                await out_file.write(data)
            else:
                await out_file.write(content) # type: ignore
                
        return file_path

    async def read(self, file_path: str) -> bytes:
        full_path = self._get_full_path(file_path)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"File not found: {file_path}")
            
        async with aiofiles.open(full_path, 'rb') as f:
            return await f.read()

    async def delete(self, file_path: str) -> bool:
        full_path = self._get_full_path(file_path)
        if os.path.exists(full_path):
            os.remove(full_path)
            return True
        return False

    def get_url(self, file_path: str) -> str:
        # In a real app this would point to a CDN or a local route that serves static files
        return f"/api/v1/documents/download/{file_path}"

# Global instance for DI
storage_service = LocalStorage()
