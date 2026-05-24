import pandas as pd

# 1. 读取你上一步生成的已经分类好的文件
# 如果是 csv 请用 pd.read_csv
df = pd.read_excel('/Users/xiaoyutongxue/Pycharm/graduate/bgc3.xlsx')

# 2. 核心统计逻辑：使用 crosstab (交叉表)
# 假设你的第一列 ID 是菌株名称，最后一列是 Class
# 这行代码会统计每个 ID 下，每个 Class 出现的频次
summary_table = pd.crosstab(df['Strain'], df['Class'])

# 3. 计算每个菌株的 BGC 总数 (添加一个 Total 列)
summary_table['Total'] = summary_table.sum(axis=1)

# 4. 按总数降序排列（可选，方便观察谁是“代谢大户”）
summary_table = summary_table.sort_values(by='Total', ascending=False)

# 5. 导出为 Excel 统计表
summary_table.to_excel('/Users/xiaoyutongxue/Pycharm/graduate/bgc4.xlsx')
