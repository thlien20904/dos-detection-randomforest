import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import io

# Define column names for the UNSW-NB15 dataset
columns = [
    'srcip', 'sport', 'dstip', 'dsport', 'proto', 'state', 'dur', 'sbytes', 'dbytes','sttl', 
    'dttl', 'sloss', 'dloss', 'service', 'sload', 'dload', 'spkts', 'dpkts',
    'swin', 'dwin', 'stcpb', 'dtcpb', 'smeansz', 'dmeansz', 'trans_depth', 'res_bdy_len',
    'sjit', 'djit', 'stime', 'ltime', 'sintpkt', 'dintpkt', 'tcprtt', 'synack', 'ackdat',
    'is_sm_ips_ports', 'ct_state_ttl', 'ct_flw_http_mthd', 'is_ftp_login', 'ct_ftp_cmd',
    'ct_srv_src'      , 'ct_srv_dst'    ,'ct_dst_ltm'      ,
    'ct_src_ltm'      , 'ct_src_dport_ltm',
    'ct_dst_sport_ltm', 'ct_dst_src_ltm',
    'attack_cat'      , 'label'
]

file_list = [
    'UNSW-NB15_1.csv',
    'UNSW-NB15_2.csv',
    'UNSW-NB15_3.csv',
    'UNSW-NB15_4.csv'
]
data_frames = []
line_counts = {}
for file in file_list:
    df = pd.read_csv(file, low_memory=False, names=columns, header=None)
    line_counts[file] = len(df)
    data_frames.append(df)

# Merge the four CSV files
data = pd.concat(data_frames, ignore_index=True)
total_rows = len(data)

# Remove duplicate rows
data = data.drop_duplicates()
num_rows_after_duplicates = len(data)

# Handle 'service' column: replace '-' with 'unknown'
data['service'] = data['service'].replace('-', 'unknown')

#--- Handle missing values
# Fill missing values in 'attack_cat' with 'Normal' 
data['attack_cat'] = data['attack_cat'].fillna('Normal')

# Fill missing values in numeric columns with 0
numeric_cols = data.select_dtypes(include=[np.number]).columns
data[numeric_cols] = data[numeric_cols].fillna(0)

# Fill missing values in categorical columns (excluding 'attack_cat' and 'service')
categorical_cols = ['proto', 'state', 'srcip', 'dstip', 'sport', 'dsport']
for col in categorical_cols:
    data[col] = data[col].fillna(data[col].mode()[0])

# TEST: Keep only rows where attack_cat is 'Normal' or 'DoS'
# data = data[data['attack_cat'].isin(['Normal', 'DoS'])]
# num_rows_after_filter = len(data)

# Create binary label: 1 for DoS, 0 for Normal
data['is_dos'] = data['attack_cat'].apply(lambda x: 1 if x == 'DoS' else 0)

# Encode all categorical columns, including 'attack_cat'
le_dict = {}
categorical_cols = ['proto', 'state', 'service', 'srcip', 'dstip', 'sport', 'dsport', 'attack_cat','ct_ftp_cmd']
for col in categorical_cols:
    le = LabelEncoder()
    data[col] = le.fit_transform(data[col].astype(str))
    le_dict[col] = le

# Identify string columns (object dtype)
string_columns = data.select_dtypes(include=['object']).columns.tolist()

# Save preprocessed data to CSV
data.to_csv('UNSWNB15.csv', index=False)

# Export statistics to statistics.txt
with open('statistics.txt', 'w') as f:
    f.write("Data Preprocessing Statistics\n")
    f.write("============================\n\n")
    f.write("Number of rows in each CSV file:\n")
    for file, count in line_counts.items():
        f.write(f"{file}: {count} rows\n")
    f.write(f"\nTotal number of rows after merging: {total_rows}\n")
    f.write(f"Number of rows after removing duplicates: {num_rows_after_duplicates}\n")
    f.write(f"Number of rows after filtering for Normal and DoS: {num_rows_after_filter}\n\n")
    
    f.write("String columns (object dtype) in the preprocessed data:\n")
    if string_columns:
        for col in string_columns:
            f.write(f"- {col}\n")
    else:
        f.write("No string columns (object dtype) found.\n")
    f.write("\n")
    
    f.write("Data information after preprocessing:\n")
    buffer = io.StringIO()
    data.info(buf=buffer)
    info_str = buffer.getvalue()
    f.write(info_str + "\n")
    
    f.write("Distribution of DoS labels:\n")
    f.write(str(data['is_dos'].value_counts()) + "\n")

print("Preprocessed data saved to 'UNSWNB15.csv'")
print("Statistics exported to 'statistics.txt'")
