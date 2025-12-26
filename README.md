# Survey UIT - Tool Khảo Sát Tự Động

Tool hỗ trợ khảo sát môn học tự động dành cho sinh viên Đại học Công nghệ Thông tin - ĐHQG TP.HCM (UIT)

> **⚠️ LƯU Ý QUAN TRỌNG:** 
> - Tool này chỉ nên được sử dụng như một công cụ hỗ trợ
> - **Khuyến khích sinh viên tự đánh giá thực tế** về hoạt động giảng dạy để kết quả khảo sát có ý nghĩa hơn
> - Phản hồi chân thực của sinh viên giúp cải thiện chất lượng giảng dạy và học tập

## 🌟 Tính Năng

- ✅ Hỗ trợ đa nền tảng: **Windows**, **Linux**
- ✅ Tự động điền thông tin cá nhân
- ✅ Tùy chọn thang điểm đánh giá (1-4) cho giảng viên
- ✅ Có thể thêm ý kiến cá nhân
- ✅ Xử lý nhiều khảo sát cùng lúc từ file danh sách

## 📋 Yêu Cầu Hệ Thống

- **Python**: 3.x hoặc 2.x
- **Hệ điều hành**: Windows, Linux, macOS
- **Kết nối Internet**: Cần thiết để truy cập survey.uit.edu.vn

## 🚀 Cài Đặt

### 1. Clone hoặc tải về repository

```bash
git clone <repository-url>
cd surveyUIT
```

### 2. Cài đặt các thư viện cần thiết

**Cách 1: Sử dụng file requirements.txt (Khuyến nghị)**

```bash
pip install -r requirements.txt
```

**Cách 2: Cài đặt thủ công từng thư viện**

```bash
pip install requests
pip install colored
```

## 📖 Hướng Dẫn Sử Dụng

### Bước 1: Chuẩn bị file danh sách khảo sát

Tạo file `survey_lists.txt` chứa danh sách các link khảo sát (mỗi link trên một dòng):

```
http://survey.uit.edu.vn/index.php/survey/index/sid/XXXXX/token/YYYYY/lang/vi
http://survey.uit.edu.vn/index.php/survey/index/sid/XXXXX/token/ZZZZZ/lang/vi
```

> **Lưu ý:** Mỗi token chỉ có thể sử dụng **một lần duy nhất**. Nếu đã khảo sát rồi, token sẽ không còn hiệu lực.

### Bước 2: Chạy tool

**Trên Windows (PowerShell hoặc CMD):**

```powershell
python surveyUIT.py survey_lists.txt
```

**Trên Linux/macOS:**

```bash
python3 surveyUIT.py survey_lists.txt
```

### Bước 3: Nhập thông tin

Tool sẽ yêu cầu bạn nhập các thông tin sau:

#### **PHẦN 2: THÔNG TIN CÁ NHÂN**

1. **Tỷ lệ thời gian lên lớp:**
   - `[0]` Ngẫu nhiên
   - `[1]` <50%
   - `[2]` 50-80%
   - `[3]` >80%

2. **Tự đánh giá % đạt chuẩn đầu ra:**
   - `[0]` Ngẫu nhiên
   - `[1]` Không biết chuẩn đầu ra là gì
   - `[2]` Dưới 50%
   - `[3]` Từ 50 đến dưới 70%
   - `[4]` Từ 70 đến dưới 90%
   - `[5]` Trên 90%

#### **PHẦN 3: NHẬN XÉT VỀ GIẢNG VIÊN**

Chọn thang điểm đánh giá (1-4):
- `[0]` Tất cả câu hỏi cho thang điểm ngẫu nhiên
- `[1]` Tất cả câu hỏi cho thang điểm 1
- `[2]` Tất cả câu hỏi cho thang điểm 2
- `[3]` Tất cả câu hỏi cho thang điểm 3
- `[4]` Tất cả câu hỏi cho thang điểm 4
- `[5]` Thang điểm ngẫu nhiên (1-4) cho từng câu
- `[6]` Tự thiết lập khoảng ngẫu nhiên

#### **PHẦN 4: Ý KIẾN KHÁC**

Nhập ý kiến cá nhân (có thể bỏ qua bằng cách nhấn Enter):
- Điều hài lòng nhất về giảng viên
- Điều không hài lòng nhất
- Đề xuất cải thiện

> **💡 Khuyến nghị:** Hãy dành thời gian suy nghĩ và đưa ra đánh giá chân thực về giảng viên. Những phản hồi có ý nghĩa sẽ giúp cải thiện chất lượng giảng dạy!

## 📝 Cấu Trúc Project

```
surveyUIT/
├── surveyUIT.py          # File code chính
├── survey_lists.txt      # File chứa danh sách link khảo sát
├── requirements.txt      # Danh sách thư viện cần thiết
└── README.md            # File hướng dẫn này
```

## 📚 Nguồn Tham Khảo

Code này được tham khảo và cải tiến từ:
- **Repository gốc:** [https://github.com/truocphan/surveyUIT](https://github.com/truocphan/surveyUIT)
- **Tác giả gốc:** Truoc Phan

## ⚠️ Tuyên Bố Miễn Trừ Trách Nhiệm

- Tool này chỉ mang tính chất **hỗ trợ và học tập**
- Người dùng tự chịu trách nhiệm về việc sử dụng tool
- **Khuyến khích mạnh mẽ việc tự đánh giá chân thực** để nâng cao chất lượng giảng dạy
- Không khuyến khích lạm dụng để điền thông tin không chính xác

## 📞 Liên Hệ

- **Repository gốc:** [https://github.com/truocphan/surveyUIT](https://github.com/truocphan/surveyUIT)
- **Tác giả gốc:** Truoc Phan
  - Facebook: [https://www.facebook.com/TruocPT](https://www.facebook.com/TruocPT)
  - Twitter: [https://twitter.com/TruocPhan](https://twitter.com/TruocPhan)
  - Gmail: truocphan112017@gmail.com
---

**Made with ❤️ for UIT Students**

*Hãy sử dụng tool có trách nhiệm và đóng góp phản hồi chân thực để cải thiện chất lượng giảng dạy tại UIT!*

