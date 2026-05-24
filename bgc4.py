import pandas as pd

# 1. 读取数据
df = pd.read_excel('/Users/xiaoyutongxue/Pycharm/graduate/bgc3.xlsx')

# 2. 增加新颖性 (Novelty) 判定列
# 既然你的 Similarity 已经是小数，直接进行逻辑判断
def get_novelty(sim):
    if pd.isna(sim) or sim < 0.3:
        return 'Low-similarity'
    elif 0.3 <= sim <= 0.8:
        return 'Medium-similarity'
    else:
        return 'High-similarity'

df['Novelty'] = df['Similarity'].apply(get_novelty)

# 3. 统计 A：菌株 (Strain) x 大类 (Class) 的数量矩阵
# 这是你原有的逻辑
summary_class = pd.crosstab(df['Strain'], df['Class'])
summary_class['Total'] = summary_class.sum(axis=1)
summary_class = summary_class.sort_values(by='Total', ascending=False)

# 4. 统计 B：菌株 (Strain) x 新颖性 (Novelty) 的数量矩阵
# 这样你可以一眼看出哪个菌的新产物潜力最大
summary_novelty = pd.crosstab(df['Strain'], df['Novelty'])

# 5. 统计 C：大类 (Class) x 新颖性 (Novelty) 的交叉矩阵
# 用于分析哪类 BGC（如 RiPPs）普遍具有较高新颖性
class_novelty_dist = pd.crosstab(df['Class'], df['Novelty'])

# 6. 导出结果到不同的 Sheet 中，方便在一个 Excel 里查看
with pd.ExcelWriter('/Users/xiaoyutongxue/Pycharm/graduate/bgc_final_statistics.xlsx') as writer:
    summary_class.to_excel(writer, sheet_name='Strain_Class_Matrix')
    summary_novelty.to_excel(writer, sheet_name='Strain_Novelty_Matrix')
    class_novelty_dist.to_excel(writer, sheet_name='Class_Novelty_Distribution')
    # 同时也把带有 Novelty 标签的原始明细表导出一份
    df.to_excel(writer, sheet_name='Full_Data_With_Labels', index=False)

print("统计完成！已生成多维度统计表：bgc5.xlsx")