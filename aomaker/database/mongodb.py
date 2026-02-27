from urllib.parse import quote_plus

import pymongo
from pymongo.errors import ConnectionFailure

from aomaker.log import logger


class MongoDB:
    def __init__(self, host, port, username, password, db, collection):
        self.uri = f"mongodb://{quote_plus(username)}:{quote_plus(password)}@{host}:{port}"
        self.db = db
        self.collection = collection

    def __enter__(self):
        try:
            self.client = pymongo.MongoClient(self.uri, serverSelectionTimeoutMS=1000, tlsAllowInvalidCertificates=True)
            self.collection = self.client.get_database(self.db).get_collection(self.collection)
            return self
        except ConnectionFailure as e:
            logger.error("❌ 连接失败，请检查数据库参数配置")
            raise e
        except Exception as e:
            raise e

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.client:
            self.client.close()
            logger.info("✅ MongoDB 连接已自动关闭")
        return False