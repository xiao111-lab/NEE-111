import pandas as pd

# 1. 读取数据 (如果是Excel，请使用 pd.read_excel('file.xlsx'))
df = pd.read_excel('/Users/xiaoyutongxue/Pycharm/graduate/bgc1.xlsx')

# 2. 对 'Type' 列进行处理
# 首先确保 Type 列是字符串，然后按逗号拆分成列表
df['Type'] = df['Type'].str.split(',')

# 3. 使用 explode 函数将列表中的每个元素拆分为独立的一行
# 这会自动复制该行中的其他所有列（ID, Region, From, To 等）
df_exploded = df.explode('Type')

# 4. 去除可能存在的空格（防止 "NRPS, T1PKS" 拆分后变成 " T1PKS"）
df_exploded['Type'] = df_exploded['Type'].str.strip()

# 5. 保存结果
df_exploded.to_csv('/Users/xiaoyutongxue/Pycharm/graduate/bgc2.csv', index=False)

# 打印前几行预览结果
print("拆分后的数据预览：")
print(df_exploded.head(10))