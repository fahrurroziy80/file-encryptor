import os

def file_exists(path):
    return os.path.isfile(path)

def ensure_extension(path, ext):
    if not path.endswith(ext):
        return path + ext
    return path
