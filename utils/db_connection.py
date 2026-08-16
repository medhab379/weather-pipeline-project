import os
from sqlalchemy import create_engine

_engine = None   # module-level singleton

def get_engine():
    global _engine
    if _engine is None:
        url = (
            f"postgresql://{os.environ.get('DB_USER','postgres')}"
            f":{os.environ.get('DB_PASSWORD','system')}"
            f"@{os.environ.get('DB_HOST','localhost')}"
            f":{os.environ.get('DB_PORT','5432')}"
            f"/{os.environ.get('DB_NAME','postgres')}"
        )
        _engine = create_engine(url, pool_pre_ping=True)   # pool_pre_ping handles stale connections
    return _engine
