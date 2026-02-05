import requests
import datetime
import json
import re

def get_fund_history_data(fund_code):
    """
    从天天基金网接口获取基金历史净值数据
    :param fund_code: 基金代码
    :return:
    """
    url = f"http://fund.eastmoney.com/pingzhongdata/{fund_code}.js"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/135.0.0.0 Safari/537.36",
        "Referer": "http://fund.eastmoney.com/",
        "Accept-Language": "zh-CN,zh;q=0.9"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        content = response.text

        # 提取基金名称
        if 'fS_name' not in content:
            return None, "基金代码不存在或接口异常"
        fund_name = content.split('fS_name = "')[1].split('";')[0]
        # 提取基金成立日期
        establish_date = None
        has_establish_date = False
        # 提取基金类型
        fund_type = "未知类型"
        if 'fund_Type' in content:
            try:
                fund_type = content.split('fund_Type="')[1].split('";')[0]
            except:
                pass
        # 解析净值数据
        if 'Data_netWorthTrend = ' not in content:
            return None, "未获取到基金净值数据"
        # 提取历史净值数据 (日期, 单位净值, 累计净值, 日增长率)
        data_split = content.split('Data_netWorthTrend = ')[1].split(';var')[0]
        data_split = data_split.split('];')[0] + ']'                # 截断到标准数组结尾，剔除冗余代码
        data_split = re.sub(r',\s*]', ']', data_split)  # 正则清理JSON末尾非法逗号
        net_data = json.loads(data_split)                           # 解析清洗后的合法JSON

        # 格式化数据
        history_list = []
        date_list = []
        for item in net_data:
            try:
                # 时间戳转换日期
                timestamp = item['x'] // 1000
                net_date = datetime.datetime.fromtimestamp(timestamp).date()
                date_list.append(net_date)
                unit_nav = item['y']
                # 无累计净值字段时用单位净值兜底
                accumulated_nav = item.get('equityReturn', unit_nav)
                daily_growth = item.get('growthRate', None)

                history_list.append({
                    "net_date": net_date,
                    "unit_nav": unit_nav,
                    "accumulated_nav": accumulated_nav,
                    "daily_growth_rate": daily_growth
                })
            except KeyError:
                continue

        # 用最早净值日期作为成立日期兜底
        if not establish_date and date_list:
            establish_date = min(date_list)

        basic_info = {
            "fund_code": fund_code,
            "fund_name": fund_name,
            "establish_date": establish_date,
            "fund_type": fund_type
        }

        return basic_info, history_list

    except json.JSONDecodeError as e:
        return None, f"数据解析失败(JSON格式异常)：{str(e)}"
    except requests.exceptions.RequestException as e:
        return None, f"网络请求失败：{str(e)}"
    except Exception as e:
        return None, f"数据抓取失败：{str(e)}"