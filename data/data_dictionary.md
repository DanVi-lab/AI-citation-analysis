# Từ điển dữ liệu OpenAlex

CSV sạch có một dòng cho mỗi `paper_id`. Ô trống biểu thị giá trị thiếu. Các cột gốc gồm 25 trường, với bảy trường bổ sung từ notebook 01. Tệp `split_assignments.csv` có hai cột `paper_id` và `split`, trong đó `split` là `train` hoặc `test`.

## Đặc trưng ứng viên cho S4 và S5

Danh sách khởi đầu gồm 12 đặc trưng gốc và 6 đặc trưng dẫn xuất. Chọn tập biến cuối trên train/validation.

| Cột | Kiểu | Ý nghĩa và quy tắc |
| --- | --- | --- |
| `publication_year` | Số nguyên | Năm xuất bản, dùng phân tầng và xem xét thời gian tích lũy trích dẫn |
| `publication_month` | Số nguyên | Tháng xuất bản |
| `authors_count` | Số đếm | Số tác giả theo OpenAlex. Giá trị 0 được giữ để nhận diện trường hợp thiếu thông tin tác giả |
| `countries_count` | Số đếm | Số quốc gia ghi nhận. Giá trị 0 được xem là thiếu thông tin khi phân nhóm hợp tác |
| `institutions_count` | Số đếm | Số tổ chức ghi nhận. Giá trị 0 được giữ ở cột gốc |
| `is_open_access` | Boolean | Cờ truy cập mở. Rà trùng thông tin khi dùng cùng `oa_status` |
| `oa_status` | Phân loại | Trạng thái truy cập mở theo OpenAlex |
| `source_type` | Phân loại | Loại nguồn xuất bản. Ô thiếu được giữ trống |
| `primary_topic` | Phân loại | Chủ đề chính từ OpenAlex |
| `reference_count` | Số đếm | Số tài liệu tham khảo ghi nhận. Giá trị 0 được giữ |
| `abstract_word_count` | Số đếm | Số từ trong tóm tắt |
| `title_word_count` | Số đếm | Số từ trong tiêu đề. Khi tiêu đề thiếu, số 0 ở bản gốc cần được xem cùng trường tiêu đề |
| `authors_group` | Phân loại | Nhóm 1, 2–3, 4–5, 6+ hoặc `Unknown` khi số tác giả thiếu hoặc bằng 0 |
| `collaboration_type` | Phân loại | `Single country` với một quốc gia, `International` với từ hai quốc gia, `Unknown` khi thiếu hoặc bằng 0 |
| `multi_institution` | Boolean có thể thiếu | True khi có từ hai tổ chức, False khi có một, để trống khi chưa biết |
| `missing_country_info` | Boolean | True khi số quốc gia thiếu hoặc bằng 0 |
| `institutions_per_author` | Số thực có thể thiếu | Số tổ chức chia số tác giả, chỉ tính khi cả hai số dương |
| `countries_per_author` | Số thực có thể thiếu | Số quốc gia chia số tác giả, chỉ tính khi cả hai số dương |

## Biến đích, biến mô tả và trường định danh

| Cột | Kiểu | Vai trò |
| --- | --- | --- |
| `cited_by_count` | Số nguyên không âm | Biến đích, lượt trích dẫn tích lũy tại thời điểm chụp |
| `log_citations` | Số thực | `log1p(cited_by_count)` cho EDA hoặc kiểm định. Loại khỏi đầu vào dự đoán |
| `paper_id`, `doi` | Văn bản | ID dùng đối chiếu. Ghép các tệp bằng `paper_id` |
| `title` | Văn bản | Tiêu đề. Ô thiếu để trống |
| `paper_age` | Số nguyên | Giá trị tuổi bài báo đã có trong bản nguồn. Xác minh ngày tham chiếu trước khi cân nhắc dùng |
| `language`, `paper_type` | Phân loại | Ngôn ngữ, loại ấn phẩm trong bộ lọc |
| `subfield`, `field` | Phân loại | Phân ngành và lĩnh vực của chủ đề |
| `international_collaboration` | Boolean | Cờ hợp tác gốc. Với S2 dùng `collaboration_type` để nhận diện trường hợp chưa biết |
| `journal_or_conference` | Văn bản | Tên nguồn xuất bản theo metadata. Ô thiếu để trống |
| `has_abstract` | Boolean | Cho biết OpenAlex có thông tin tóm tắt |
| `fwci` | Số thực | Chỉ số tác động trích dẫn tương đối. Dùng mô tả, loại khỏi đầu vào dự đoán lượt trích dẫn |
