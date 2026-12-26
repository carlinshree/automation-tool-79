import os
import shutil
from pathlib import Path
from typing import List, Union

def clear_temporary_directories(target_paths: List[Union[str, Path]]) -> int:
    """Removes contents of temporary paths to maintain clean state."""
    count = 0
    for path_str in target_paths:
        path = Path(path_str)
        if path.exists() and path.is_dir():
            for item in path.iterdir():
                try:
                    if item.is_file() or item.is_symlink():
                        item.unlink()
                    elif item.is_dir():
                        shutil.rmtree(item)
                    count += 1
                except OSError:
                    continue
    return count

def validate_path_structure(base_path: str, required_folders: List[str]) -> bool:
    """Verifies directory hierarchy for automation-tool-79."""
    root = Path(base_path)
    if not root.exists():
        return False
    return all((root / folder).is_dir() for folder in required_folders)

def archive_log_files(log_dir: str, archive_dir: str, extension: str = '.log') -> None:
    """Moves stale logs to archive directory for cleanup."""
    log_path = Path(log_dir)
    arch_path = Path(archive_dir)
    arch_path.mkdir(parents=True, exist_ok=True)
    
    for log_file in log_path.glob(f'*{extension}'):
        shutil.move(str(log_file), str(arch_path / log_file.name))