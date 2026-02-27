# --coding:utf-8--
import pymysql

from aomaker.log import logger


class Mysql:
    def __init__(self, **kwargs):
        self.config = kwargs

    def __enter__(self):
        try:
            self.con = pymysql.connect(charset="utf8", **self.config)
            self.cur = self.con.cursor()
            return self
        except Exception as e:
            logger.error(f'数据库连接失败，连接参数：{self.config}')
            raise e

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            if self.con:
                self.con.commit()
        else:
            if self.con:
                self.con.rollback()
        if self.cur:
            self.cur.close()
        if self.con:
            self.con.close()

    def get_one(self, sql):
        """获取查询到的第一条数据"""
        self.con.commit()
        self.cur.execute(sql)
        return self.cur.fetchone()

    def get_all(self, sql):
        """获取sql语句查询到的所有数据"""
        self.con.commit()
        self.cur.execute(sql)
        return self.cur.fetchall()

    def count(self, sql):
        """获取sql语句查询到的数量"""
        self.con.commit()
        res = self.cur.execute(sql)
        return res

