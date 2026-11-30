from dataclasses import dataclass
from pathlib import Path
import json, os

@dataclass
class Settings:
    data_dir: Path
    database: Path
    auth_file: Path
    gateway_url: str
    gateway_tokens_file: Path
    session_secure: bool = True
    mode: str = 'live'
    retrieval: str = 'fixture-lexical'
    def __post_init__(self):
        if self.mode not in {'live', 'test'}: raise ValueError('Unknown evidence mode')
        if self.retrieval != 'fixture-lexical': raise ValueError('This release supports fixture-lexical retrieval only; Oracle vector integration is a future lab')

    @classmethod
    def env(cls):
        root=Path(__file__).resolve().parents[1]
        return cls(Path(os.getenv('RETAIL_DATA_DIR',root.parent/'files/scenario')),
            Path(os.getenv('RETAIL_DB','private/retail.sqlite')),
            Path(os.getenv('RETAIL_AUTH_FILE','private/users.json')),
            os.getenv('RETAIL_GATEWAY_URL','http://127.0.0.1:4000'),
            Path(os.getenv('RETAIL_GATEWAY_KEYS','private/gateway-keys.json')),
            os.getenv('RETAIL_SECURE_COOKIE','1')=='1',os.getenv('RETAIL_MODE','live'),
            os.getenv('RETAIL_RETRIEVAL','fixture-lexical'))

def read_secret(path):
    value=Path(path).read_text(encoding='utf-8').strip()
    if not value: raise ValueError('Empty secret file')
    return value
