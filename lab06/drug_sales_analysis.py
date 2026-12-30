# -*- coding: utf-8 -*-
"""实验6 数据处理：药品销售数据清洗与统计分析（pandas）"""
import pandas as pd


# 【要求1】读取"药品销售数据.csv"文件，去除包含空值的记录，并打印第一笔记录
data = pd.read_csv("药品销售数据.csv", encoding="utf-8")
data = data.dropna()
print(data.iloc[0])

# 【要求2】统计"实收金额"的最大值、最小值、均值、和、方差
print("实收金额最大值：", data["实收金额"].max())
print("实收金额最小值：", data["实收金额"].min())
print("实收金额均值：", data["实收金额"].mean())
print("实收金额和：", data["实收金额"].sum())
print("实收金额方差：", data["实收金额"].var())

# 【要求3】分别计算商品单价（应收金额/销售数量）和折扣（实收金额/应收金额）
data["单价"] = data.apply(lambda x: x["应收金额"] / x["销售数量"], axis=1)
data["折扣"] = data.apply(lambda x: x["实收金额"] / x["应收金额"], axis=1)

# 【要求4】根据商品名称进行分组，统计各商品名称的总销量并按降序排序
sales_by_name = data.groupby("商品名称")["销售数量"].sum()
sales_sorted = sales_by_name.sort_values(ascending=False)
print(sales_sorted)
