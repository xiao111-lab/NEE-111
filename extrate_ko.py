import pandas as pd
import re
from collections import defaultdict, Counter

# 1. 读取菌株名列表
strain_list_file = '/Users/xiaoyutongxue/Pycharm/graduate/genome_list.txt'  # 每行一个菌株名
with open(strain_list_file, 'r') as f:
    strain_names = [line.strip() for line in f if line.strip()]
print(f"读取到 {len(strain_names)} 个菌株名: {strain_names[:5]}...")

# 2. 读取注释结果文件
file_path = '/Users/xiaoyutongxue/Pycharm/graduate/extract_egg_anno.txt'
data = pd.read_csv(file_path, sep='\t', comment='#', header=None,
                   names=['query', 'Description', 'EC', 'KEGG_ko'])
print(f"读取到 {len(data)} 行注释数据")


# 3. 处理 KEGG_ko 列
def extract_kos(ko_str):
    """提取 KO 编号，处理多个 KO 的情况"""
    if pd.isna(ko_str) or ko_str == '-':
        return []
    # 分割逗号分隔的 KO
    kos = [k.strip() for k in str(ko_str).split(',') if k.strip()]
    # 去除 'ko:' 前缀
    kos = [k.replace('ko:', '') for k in kos]
    return kos


data['ko_list'] = data['KEGG_ko'].apply(extract_kos)

# 4. 为每个菌株统计KO
strain_ko_stats = {}  # 菌株名 -> {ko1: count, ko2: count, ...}
all_kos_counter = Counter()  # 所有 KO 的全局计数
all_unique_kos = set()  # 所有不重复的 KO

# 用于存储每个query属于哪个菌株
query_to_strain = {}

for strain in strain_names:
    # 查找以菌株名开头的query
    strain_pattern = f"^{strain}_"  # 匹配以"菌株名_"开头的query
    strain_queries = data[data['query'].astype(str).str.match(strain_pattern)]

    if strain_queries.empty:
        print(f"警告: 未找到以 '{strain}_' 开头的query")
        strain_ko_stats[strain] = {}
        continue

    print(f"菌株 {strain}: 找到 {len(strain_queries)} 个基因")

    # 标记这些query属于这个菌株
    for query in strain_queries['query']:
        query_to_strain[query] = strain

    # 统计该菌株的KO
    strain_counter = Counter()
    for ko_list in strain_queries['ko_list']:
        strain_counter.update(ko_list)

    # 存储结果
    strain_ko_stats[strain] = dict(strain_counter)

    # 更新全局统计
    all_kos_counter.update(strain_counter)
    all_unique_kos.update(strain_counter.keys())

# 5. 统计所有细菌的所有ko表的基因数目
total_ko_gene_count = 0
for strain, ko_dict in strain_ko_stats.items():
    total_ko_gene_count += sum(ko_dict.values())

# 6. 检查是否有未分配的query
unassigned_queries = set(data['query']) - set(query_to_strain.keys())
if unassigned_queries:
    print(f"\n警告: 有 {len(unassigned_queries)} 个query未匹配到任何菌株")
    print(f"前5个未匹配的query: {list(unassigned_queries)[:5]}")

# 7. 生成最终输出文件
output_lines = []

# 7.1 输出标题
output_lines.append("=== KO 统计结果 ===")
output_lines.append(f"总菌株数: {len(strain_names)}")
output_lines.append(f"成功找到数据的菌株数: {len([s for s in strain_ko_stats.values() if s])}")
output_lines.append(f"所有细菌的所有ko表的基因总数: {total_ko_gene_count}")
output_lines.append(f"所有细菌的不重复KO数: {len(all_unique_kos)}")
output_lines.append("")

# 7.2 按菌株输出每个菌株的KO统计
for strain in strain_names:
    output_lines.append(f"\n--- 菌株: {strain} ---")
    ko_dict = strain_ko_stats.get(strain, {})

    if not ko_dict:
        output_lines.append("  无KO注释数据 或 未找到匹配的query")
        continue

    # 该菌株的不重复KO数
    output_lines.append(f"  基因数: {len([q for q, s in query_to_strain.items() if s == strain])}")
    output_lines.append(f"  不重复KO数: {len(ko_dict)}")
    output_lines.append(f"  KO总命中数: {sum(ko_dict.values())}")

    # 该菌株的每个KO及其数量
    output_lines.append("  KO详情:")
    for ko, count in sorted(ko_dict.items()):
        output_lines.append(f"    {ko}: {count}")

# 7.3 输出全局KO统计
output_lines.append(f"\n=== 全局KO统计（按数量降序）===")
for ko, count in all_kos_counter.most_common():
    output_lines.append(f"{ko}: {count}")

# 7.4 输出所有不重复的KO列表
output_lines.append(f"\n=== 所有不重复的KO列表（按字母顺序）===")
for ko in sorted(all_unique_kos):
    output_lines.append(ko)

# 8. 保存到单个文件
output_file = 'ko_statistics_summary.txt'
with open(output_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(output_lines))

print(f"\n结果已保存到: {output_file}")
print(f"总KO基因数: {total_ko_gene_count}")
print(f"不重复KO数: {len(all_unique_kos)}")
print(f"前5个最频繁的KO: {all_kos_counter.most_common(5)}")

# 9. 额外输出：生成菌株-KO矩阵CSV
if all_unique_kos:
    # 创建菌株×KO矩阵
    matrix_data = []
    for strain in strain_names:
        row = {'strain': strain}
        ko_dict = strain_ko_stats.get(strain, {})
        for ko in sorted(all_unique_kos):
            row[ko] = ko_dict.get(ko, 0)
        matrix_data.append(row)

    matrix_df = pd.DataFrame(matrix_data)
    matrix_df.to_csv('strain_ko_matrix.csv', index=False)
    print(f"已生成菌株-KO矩阵: strain_ko_matrix.csv")