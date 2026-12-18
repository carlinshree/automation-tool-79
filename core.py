import os
import shutil
from pathlib import Path
from typing import List, Optional


class AutomationCore:
    """Core automation handler for file and directory management."""

    def __init__(self, base_directory: str) -> None:
        self.base_path = Path(base_directory).resolve()
        if not self.base_path.exists():
            self.base_path.mkdir(parents=True, exist_ok=True)

    def get_target_files(self, extension: Optional[str] = None) -> List[Path]:
        """Retrieve a list of files within the base directory."""
        if extension:
            return list(self.base_path.glob(f"*.{extension.lstrip('.')}"))
        return [p for p in self.base_path.iterdir() if p.is_file()]

     def archive_old_files(self, target_ext: str, archive_folder: str = "archive") -> int:
        """Move files with a specific extension into an archive subfolder."""
        archive_path = self.base_path / archive_folder
        archive_path.mkdir(exist_ok=True)

        moved_count = 0
        files = self.get_target_files(target_ext)

        for file_path in files:
            destination = archive_path / file_path.name
            shutil.move(str(file_path), str(destination))
            moved_count += 1

        return moved_count

    def purge_empty_directories(self) -> List[str]:
        """Remove empty subdirectories and return their paths."""
        removed_dirs = []
        for current_path, dirs, files in os.walk(self.base_path, topdown=False):
            path_obj = Path(current_path)
            if path_obj != self.base_path and not any(path_obj.iterdir()):
                path_obj.rmdir()
                removed_dirs.append(str(path_obj))
        return removed_dirs
