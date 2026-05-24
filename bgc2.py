import pandas as pd

# 1. 映射字典：定义归类逻辑
ripps_types = ['lassopeptide', 'RiPP-like', 'RRE-containing', 'thiopeptide', 'lanthipeptide', 'proteusin','LAP','lanthipeptide-class-i','lanthipeptide-class-ii','lanthipeptide-class-iii','ranthipeptide','thioamitides']
pks_types = ['T1PKS', 'T2PKS', 'T3PKS', 'PKS-like', 'transAT-PKS','transAT-PKS-like','hglE-KS','PUFA']
nrps_types = ['NRPS', 'NRPS-like','thioamide-NRP']
terpene_types = ['terpene', 'terpene-precursor']
adaptation = ['ectoine', 'siderophore','arylpolyene','hydrogen-cyanide','tropodithietic-acid']
signaling = ['hserlactone', 'betalactone','butyrolactone','cyclic-lactone-autoinducer','cytokinin']

def categorize_bgc(t):
    t_lower = t.lower()
    if any(x.lower() in t_lower for x in ripps_types):
        return 'RiPPs'
    elif any(x.lower() in t_lower for x in pks_types):
        return 'PKS'
    elif any(x.lower() in t_lower for x in nrps_types):
        return 'NRPS'
    elif any(x.lower() in t_lower for x in terpene_types):
        return 'Terpene'
    elif any(x.lower() in t_lower for x in adaptation):
        return 'Adaptation'
    elif any(x.lower() in t_lower for x in signaling):
        return 'Signaling'
    else:
        return 'Others' # 剩下的归为其他

# 2. 读取并展开数据
df = pd.read_csv('/Users/xiaoyutongxue/Pycharm/graduate/bgc2.csv')
df['Type'] = df['Type'].str.split(',')
df_exploded = df.explode('Type')
df_exploded['Type'] = df_exploded['Type'].str.strip()

# 3. 应用归类函数，生成新的一列 'Class'
df_exploded['Class'] = df_exploded['Type'].apply(categorize_bgc)

# 4. 导出
df_exploded.to_excel('/Users/xiaoyutongxue/Pycharm/graduate/bgc3.xlsx', index=False)