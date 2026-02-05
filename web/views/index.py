import flask
from ..fund import fund
from ..db import DBUtil

init = flask.Blueprint('init', __name__)

@init.route('/index', methods=['GET', 'POST'])
def index():
    fund_info = None
    net_data_list = []
    db = DBUtil.DBUtil(db_config=DBUtil.DB_CONFIG)
    if flask.request.method == 'POST':
        fund_code = flask.request.form.get('fund_code')
        if not fund_code or len(fund_code) != 6:
            return flask.render_template('index.html')

        # 抓取数据
        basic_info, net_data = fund.get_fund_history_data(fund_code)
        if not basic_info:
            return flask.render_template('index.html')

        # 处理基金基础信息入库（存在则更新，不存在则新增）
        try:
            check_sql = "SELECT fund_code FROM fund_info WHERE fund_code = %s"
            res = db.fetch_one(check_sql, [fund_code,])
            if not res:
                # 插入基金基础信息
                insert_sql = """
                             INSERT INTO `fund_info` (fund_code, fund_name, establish_date, fund_type)
                             VALUES (%s, %s, %s, %s)
                             """
                db.insert(insert_sql, [basic_info['fund_code'],
                        basic_info['fund_name'],
                        basic_info['establish_date'],
                        basic_info['fund_type']])
            else:
                # 更新基金基础信息
                update_sql = """
                             UPDATE fund_info \
                             SET fund_name=%s, \
                                 fund_type=%s, \
                                 update_time=CURRENT_TIMESTAMP
                             WHERE fund_code = %s \
                             """
                db.update(update_sql, [basic_info['fund_name'],
                    basic_info['fund_type'],
                    fund_code])

            # 批量插入净值数据，跳过重复数据
            success_count = 0
            insert_net_sql = """
                             INSERT INTO fund_net_value (fund_code, net_date, unit_nav, accumulated_nav, daily_growth_rate)
                             VALUES (%s, %s, %s, %s, %s) \
                             """
            for item in net_data:
                db.insert(insert_net_sql, [fund_code,
                            item['net_date'],
                            item['unit_nav'],
                            item['accumulated_nav'],
                            item['daily_growth_rate']])

            # 查询已入库数据，用于前端展示
            fund_info = basic_info
            query_net_sql = """
                            SELECT * \
                            FROM fund_net_value \
                            WHERE fund_code = %s \
                            ORDER BY net_date ASC \
                            """
            net_data_list = db.fetch_all(query_net_sql, [fund_code, ])
        except Exception as e:
            print(f"数据库异常类型：{type(e).__name__}")
            print(f"异常详情：{str(e)}")
        finally:
            pass

    return flask.render_template('index.html', fund_info=fund_info, net_data_list=net_data_list)