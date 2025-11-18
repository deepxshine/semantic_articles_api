from yaml import safe_load
from dataclasses import dataclass

with open("./configs/saa.yml") as f:
    config = safe_load(f.read())


@dataclass
class Config:
    redis_url = config['redis']['url']
    qdrant_url = config['qdrant']['url']
    qdrant_collection = config['qdrant']['collection']
    vector_size = config['qdrant']['vector_size']
    host = config['app']['host']
    port = config['app']['port']
