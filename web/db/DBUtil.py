import configparser
import pymysql
from dbutils.pooled_db import PooledDB
from typing import Optional, Any, Dict

config = configparser.ConfigParser()
config.read('config.ini', encoding='utf-8')

DB_CONFIG = {
    'host': config.get('mysql', 'host'),
    'port': config.getint('mysql', 'port'),
    'user': config.get('mysql', 'user'),
    'passwd': config.get('mysql', 'passwd'),
    'database': config.get('mysql', 'database'),
    'charset': config.get('mysql', 'charset'),
    'cursorclass': pymysql.cursors.DictCursor
}

class DBUtil:
    __pool : Optional[PooledDB] = None
    def __init__(self,
                 db_config: Optional[dict[str, Any]] = None,
                 # 数据库连接池配置
                 maxconnections: int = 10,
                 mincached: int = 2,
                 maxcached: int = 3,
                 blocking: bool = True,
                 ping: int = 0
                 ):
        default_db_config = {
            "host": "localhost",
            "port": 3306,
            "user": "root",
            "passwd": "root",
            "database": "flaskweb",
            "charset": "utf8mb4",
            "cursorclass": pymysql.cursors.DictCursor
        }
        if db_config is not None:
            default_db_config.update(db_config)
        pool_params = {
            "maxconnections": maxconnections,
            "mincached": mincached,
            "maxcached": maxcached,
            "blocking": blocking,
            "ping": 0,
            "setsession": []
        }
        # 单例模式：仅首次初始化连接池
        if not DBUtil.__pool:
            self.__init_pool(default_db_config, pool_params)

    def __init_pool(self, db_config: Dict[str, Any], pool_params: Dict[str, Any]) -> None:
        try:
            DBUtil.__pool = PooledDB(
                creator=pymysql,
                **pool_params,
                **db_config
            )
            print("数据库连接池初始化成功")
        except Exception as e:
            raise RuntimeError(f"数据库连接池初始化失败: {str(e)}") from e

    def __get_connection(self):
        if not DBUtil.__pool:
            raise RuntimeError("数据库连接池未初始化")
        conn = DBUtil.__pool.connection()
        cursor = conn.cursor()
        return conn, cursor

    def fetch_one(self, sql, params):
        conn, cursor = None, None
        try:
            conn, cursor = self.__get_connection()
            cursor.execute(sql, params)
            return cursor.fetchone()
        except Exception as e:
            raise RuntimeError(f"单条查询执行失败: {str(e)}") from e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    def fetch_all(self, sql, params):
        conn, cursor = None, None
        try:
            conn, cursor = self.__get_connection()
            cursor.execute(sql, params)
            return cursor.fetchall()
        except Exception as e:
            raise RuntimeError(f"批量查询执行失败: {str(e)}") from e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    def insert(self, sql, params):
        conn, cursor = None, None
        try:
            conn, cursor = self.__get_connection()
            cursor.execute(sql, params)
            conn.commit()
        except Exception as e:
            if conn:
                conn.rollback()
            raise RuntimeError(f"插入数据失败: {str(e)}") from e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    def update(self, sql, params):
        conn, cursor = None, None
        try:
            conn, cursor = self.__get_connection()
            cursor.execute(sql, params)
            conn.commit()
        except Exception as e:
            if conn:
                conn.rollback()
            raise RuntimeError(f"更新数据失败: {str(e)}") from e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()