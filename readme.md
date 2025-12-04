# Phân loại tấn công DoS bằng Random Forest và lựa chọn thuộc tính với Gini Importance

## 📌 Giới thiệu dự án

Dự án này nghiên cứu và triển khai **phương pháp lựa chọn thuộc tính đặc trưng** cho bài toán phát hiện **tấn công DoS (Denial of Service)** trên tập dữ liệu **UNSW-NB15** sử dụng thuật toán **Random Forest** kết hợp chỉ số **Gini Importance (Mean Decrease in Impurity - MDI)**.

Mục tiêu của dự án:

- Giảm số chiều dữ liệu từ 47 xuống còn **11 thuộc tính quan trọng nhất**
- Tăng hiệu suất mô hình phát hiện tấn công DoS với độ chính xác cao (>99%)
- Giảm thời gian huấn luyện và tài nguyên tính toán
- Cung cấp công cụ tự động hóa lựa chọn thuộc tính cho các hệ thống IDS

---

## 🛠️ Công nghệ sử dụng

| Công nghệ            | Phiên bản | Mục đích                                     |
| -------------------- | --------- | -------------------------------------------- |
| **Python**           | 3.8+      | Ngôn ngữ lập trình chính                     |
| **Scikit-learn**     | 1.0+      | Thuật toán Random Forest, tiền xử lý dữ liệu |
| **Pandas**           | 1.3+      | Xử lý và phân tích dữ liệu                   |
| **NumPy**            | 1.21+     | Tính toán ma trận, số học                    |
| **imbalanced-learn** | 0.9+      | Cân bằng dữ liệu với SMOTE                   |

---

## 📂 Cấu trúc thư mục

```
PTVTQHDL/
│
├── 1.Data_PreProcessing_ver2.py      # Tiền xử lý dữ liệu UNSW-NB15
├── 2.Main_Model_ver2.py               # Huấn luyện Random Forest và lựa chọn thuộc tính
├── UNSWNB15.csv                       # Dữ liệu đã tiền xử lý
├── selected_features_data.csv         # Dữ liệu với 11 thuộc tính đã chọn
├── feature_selection_results.txt      # Báo cáo chi tiết quá trình lựa chọn
├── statistics.txt                     # Thống kê tiền xử lý
└── readme.md                          # Tài liệu hướng dẫn (file này)
```

---

## ⚙️ Yêu cầu môi trường

### Phần mềm cần thiết:

- Python 3.8 trở lên
- pip (Python package manager)

### Cài đặt thư viện:

```bash
pip install pandas numpy scikit-learn imbalanced-learn
```

---

## 🚀 Hướng dẫn chạy chương trình

### Bước 1: Tải và chuẩn bị dữ liệu

1. Tải tập dữ liệu **UNSW-NB15** từ [trang chính thức](https://research.unsw.edu.au/projects/unsw-nb15-dataset)
2. Đặt 4 file CSV (`UNSW-NB15_1.csv`, `UNSW-NB15_2.csv`, `UNSW-NB15_3.csv`, `UNSW-NB15_4.csv`) vào thư mục gốc của dự án

### Bước 2: Tiền xử lý dữ liệu

Chạy script tiền xử lý để:

- Gộp 4 file CSV thành một
- Loại bỏ bản ghi trùng lặp
- Xử lý giá trị thiếu và mã hóa dữ liệu phân loại
- Tạo nhãn nhị phân (DoS = 1, Non-DoS = 0)

```bash
python 1.Data_PreProcessing_ver2.py
```

**Output:**

- `UNSWNB15.csv` - Dữ liệu đã tiền xử lý
- `statistics.txt` - Thống kê chi tiết

### Bước 3: Huấn luyện mô hình và lựa chọn thuộc tính

Chạy script chính để:

- Cân bằng dữ liệu bằng SMOTE
- Huấn luyện Random Forest với 47 thuộc tính
- Tính Gini Importance và lựa chọn thuộc tính tự động
- So sánh hiệu suất (F1-Score, Accuracy, Precision, Recall)

```bash
python 2.Main_Model_ver2.py
```

**Output:**

- `selected_features_data.csv` - Dữ liệu với 11 thuộc tính đã chọn
- `feature_selection_results.txt` - Báo cáo quá trình lựa chọn chi tiết

---

## 📊 Kết quả

### So sánh hiệu suất

| Chỉ số        | 47 thuộc tính | 11 thuộc tính |
| ------------- | ------------- | ------------- |
| **F1-Score**  | 0.9936        | **0.9981**    |
| **Accuracy**  | 0.9935        | **0.9963**    |
| **Precision** | 0.9873        | **0.9964**    |
| **Recall**    | 1.0000        | **1.0000**    |

### 11 thuộc tính được lựa chọn:

1. `ct_state_ttl` - Số trạng thái theo TTL
2. `sttl` - Giá trị TTL từ nguồn
3. `srcip` - Địa chỉ IP nguồn
4. `dload` - Tốc độ bit từ đích
5. `dstip` - Địa chỉ IP đích
6. `ackdat` - Thời gian giữa SYN_ACK và ACK
7. `dttl` - Giá trị TTL từ đích
8. `dsport` - Cổng đích
9. `smeansz` - Kích thước trung bình gói tin từ nguồn
10. `dmeansz` - Kích thước trung bình gói tin từ đích
11. `ct_ftp_cmd` - Số lượng lệnh trong phiên FTP

---

## 🎯 Thách thức và giải pháp

| Thách thức                                                 | Giải pháp                                            |
| ---------------------------------------------------------- | ---------------------------------------------------- |
| **Mất cân bằng dữ liệu** (DoS: 5,665 / Non-DoS: 2,053,754) | Sử dụng SMOTE để tăng cường mẫu DoS                  |
| **Overfitting với 47 thuộc tính**                          | Giảm độ sâu cây (max_depth=10) + Lựa chọn thuộc tính |
| **Thời gian xử lý lâu**                                    | Giảm số cây (n_estimators=50) và song song hóa       |
| **Tương quan cao giữa thuộc tính**                         | Lọc lặp dựa trên Gini Importance                     |

---

## 🔬 Vai trò và công việc thực hiện

**Xử lý và làm sạch dữ liệu:**

- Gộp và loại bỏ bản ghi trùng lặp từ 4 file CSV (2,540,044 → 2,059,419 bản ghi)
- Xử lý missing values (điền giá trị trung bình cho số, mode cho categorical)
- Mã hóa thuộc tính phân loại (LabelEncoding) và chuẩn hóa 49 thuộc tính

**Trích chọn feature quan trọng:**

- Sử dụng Gini Importance từ Random Forest để đánh giá 47 thuộc tính
- Áp dụng thuật toán lựa chọn lặp (iterative feature elimination)
- Giảm từ 47 xuống 11 thuộc tính đặc trưng quan trọng nhất

**Xây dựng mô hình Random Forest:**

- Phát triển mô hình phân loại nhị phân (DoS vs Non-DoS)
- Xử lý mất cân bằng dữ liệu bằng SMOTE (DoS: 5,665 / Non-DoS: 2,053,754)
- Tối ưu hyperparameter (số cây = 100, độ sâu = 10, số feature tại mỗi node)

**Thách thức & Kết quả:**

- Khắc phục overfitting bằng giảm độ sâu cây (max_depth=10) và áp dụng SMOTE
- Giảm thời gian huấn luyện 76.5% (từ 47 xuống 11 thuộc tính)
- Mô hình đạt **99.81% F1-Score** và **99.63% Accuracy** trên tập test
- Cải thiện +0.45% F1-Score và +0.28% Accuracy so với sử dụng 47 thuộc tính ban đầu
- Đạt 100% Recall - phát hiện được tất cả các cuộc tấn công DoS

---

## 📈 Hướng phát triển

1. **Kết hợp nhiều phương pháp lựa chọn thuộc tính:**

   - Mutual Information
   - SelectKBest
   - Recursive Feature Elimination (RFE)

2. **Áp dụng trên tập dữ liệu khác:**

   - CIC IoT Dataset 2023 (môi trường IoT)
   - KDD Cup 99, NSL-KDD

3. **Tích hợp Deep Learning:**
   - LSTM, CNN cho phát hiện tấn công theo chuỗi thời gian

---

## 📖 Tài liệu tham khảo

1. Moustafa, N., & Slay, J. (2015). UNSW-NB15: A comprehensive data set for network intrusion detection systems. _MilCIS 2015_.
2. Breiman, L. (2001). Random Forests. _Machine Learning, 45_(1), 5-32.
3. Kasongo, S. M., & Sun, Y. (2020). A deep learning method with filter based feature engineering for wireless intrusion detection system. _IEEE Access, 8_, 38597-38607.
4. Louppe, G. (2014). Understanding Random Forests: From Theory to Practice. _PhD Thesis, University of Liège_.

---

## 👤 Thông tin liên hệ

**Sinh viên thực hiện:** [Tên của bạn]  
**Thời gian:** 05/2024 – 06/2024  
**Email:** [Email của bạn]  
**GitHub:** [Link repository]

---

## 📄 License

Dự án này được phát triển cho mục đích học tập và nghiên cứu.
