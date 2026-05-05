from abc import ABC, abstractmethod
from typing import BinaryIO

class StorageService(ABC):
    @abstractmethod
    async def save(self, file_path: str, content: BinaryIO) -> str:
        """Save a file and return its storage URI/path."""
        pass
        
    @abstractmethod
    async def read(self, file_path: str) -> bytes:
        """Read a file's content."""
        pass
        
    @abstractmethod
    async def delete(self, file_path: str) -> bool:
        """Delete a file."""
        pass
        
    @abstractmethod
    def get_url(self, file_path: str) -> str:
        """Get a publicly accessible URL for the file."""
        pass
