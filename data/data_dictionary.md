# Từ điển dữ liệu OpenAlex

Tài liệu áp dụng cho [CSV gốc hiện tại](raw/openalex_ai_papers.csv), được đối chiếu ngày 13/12/2026: 5.000 dòng, 25 cột, mỗi dòng là một bài báo có `paper_id` duy nhất. Xem [thông tin bản chụp](data_snapshot.md) để truy vết lần thu thập và các thống kê kiểm tra.

Ô trống biểu thị giá trị thiếu. Kiểu dữ liệu trong các bảng dưới đây là kiểu logic; CSV không lưu kiểu dữ liệu. Đặc biệt, `international_collaboration` chứa Boolean và ô trống nên pandas có thể đọc thành `object`; khi xử lý nên chuyển sang kiểu `boolean` có thể thiếu và chỉ áp dụng thao tác chuỗi cho các cột văn bản.

Đầu ra dự kiến của notebook `01_Data_Preparation.ipynb` là `data/processed/openalex_ai_papers_clean.csv`, giữ 25 cột gốc và thêm bảy cột: sáu đặc trưng dẫn xuất cùng `log_citations`, tổng cộng 32 cột. Tệp `data/processed/split_assignments.csv` dự kiến có hai cột `paper_id` và `split`, trong đó `split` là `train` hoặc `test`. Tại thời điểm đối chiếu, hai tệp đầu ra này chưa được tạo lại cho bản dữ liệu mới.

## Đặc trưng ứng viên cho S4 và S5

Danh sách khởi đầu gồm 12 đặc trưng gốc và 6 đặc trưng dẫn xuất. Chọn tập biến cuối trên train/validation.

| Cột | Kiểu | Ý nghĩa và quy tắc |
| --- | --- | --- |
| `publication_year` | Số nguyên | Năm xuất bản, dùng phân tầng và xem xét thời gian tích lũy trích dẫn |
| `publication_month` | Số nguyên | Tháng trong `publication_date` do OpenAlex trả về, từ 1 đến 12 |
| `authors_count` | Số đếm | Số phần tử `authorships`; notebook gọi chi tiết bài báo khi danh sách tác giả bị cắt hoặc có ít nhất 100 phần tử. Giá trị 0 được giữ để nhận diện trường hợp thiếu thông tin tác giả |
| `countries_count` | Số đếm | Số quốc gia ghi nhận. Giá trị 0 được xem là thiếu thông tin khi phân nhóm hợp tác |
| `institutions_count` | Số đếm | Số tổ chức ghi nhận. Giá trị 0 được giữ ở cột gốc |
| `is_open_access` | Boolean | Cờ truy cập mở. Rà trùng thông tin khi dùng cùng `oa_status` |
| `oa_status` | Phân loại | Trạng thái truy cập mở theo OpenAlex. Bản hiện tại có `bronze`, `closed`, `diamond`, `gold`, `green`, `hybrid` |
| `source_type` | Phân loại có thể thiếu | Loại nguồn từ `primary_location.source.type`. Bản hiện tại có `journal`, `repository`, `conference`; ô thiếu được giữ trống |
| `primary_topic` | Phân loại | Chủ đề chính từ OpenAlex |
| `reference_count` | Số đếm | Số tài liệu tham khảo ghi nhận. Giá trị 0 được giữ |
| `abstract_word_count` | Số đếm | Tổng số vị trí từ trong `abstract_inverted_index`, có tính các lần xuất hiện lặp lại |
| `title_word_count` | Số đếm | Số phần tử sau khi tách tiêu đề bằng khoảng trắng (`len(title.split())`). Khi tiêu đề thiếu, notebook thu thập ghi 0; bản hiện tại không có tiêu đề thiếu |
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
| `paper_id`, `doi` | Văn bản | ID dùng đối chiếu. `paper_id` là mã OpenAlex dạng `W...`; `doi` đã bỏ tiền tố `https://doi.org/`. Ghép các tệp bằng `paper_id` |
| `title` | Văn bản | Tiêu đề. Ô thiếu để trống |
| `paper_age` | Số nguyên | `2026 - publication_year`, theo `reference_year = 2026` trong metadata; nhận giá trị 2–6. Đây là chênh lệch năm lịch, không phải số năm tính theo ngày xuất bản. Phụ thuộc tuyến tính vào `publication_year`, cần tránh đưa đồng thời cả hai vào hồi quy có hệ số chặn |
| `language`, `paper_type` | Phân loại | Ngôn ngữ, loại ấn phẩm trong bộ lọc; toàn bộ bản hiện tại lần lượt là `en` và `article` |
| `subfield`, `field` | Phân loại | Phân ngành và lĩnh vực của chủ đề; toàn bộ bản hiện tại lần lượt là `Artificial Intelligence` và `Computer Science` |
| `international_collaboration` | Boolean có thể thiếu | True khi có từ hai quốc gia, False khi có đúng một quốc gia, để trống khi số quốc gia thiếu hoặc bằng 0. Bản hiện tại có 469 ô trống, khớp 469 bài có `countries_count = 0`. Với S2 dùng `collaboration_type` để nhận diện nhóm `Unknown` |
| `journal_or_conference` | Văn bản | Tên nguồn xuất bản theo metadata. Ô thiếu để trống |
| `has_abstract` | Boolean | Notebook thu thập chỉ nhận bài có `abstract_inverted_index` không rỗng và ghi True; toàn bộ bản hiện tại là True |
| `fwci` | Số thực | Chỉ số tác động trích dẫn tương đối. Dùng mô tả, loại khỏi đầu vào dự đoán lượt trích dẫn |
