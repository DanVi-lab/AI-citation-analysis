# Bản chụp dữ liệu OpenAlex

- **Tệp đầu vào** · [data/raw/openalex_ai_papers.csv](raw/openalex_ai_papers.csv), được đối chiếu ngày 13/12/2026.
- **Lần thu thập** · `20261213T095553Z_0d123873`. Cấu hình và thời điểm bắt đầu được lưu trong [metadata.json](raw/collections/20261213T095553Z_0d123873/metadata.json). CSV đầu vào khớp dữ liệu ghép lần lượt từ năm tệp `papers_2020.csv` đến `papers_2024.csv` trong thư mục này.
- **Nguồn** · OpenAlex Works API, endpoint `https://api.openalex.org/works`.
- **Đơn vị lấy mẫu** · Bài báo. Thiết kế lấy 1.000 bài mỗi năm xuất bản từ 2020 đến 2024; CSV thực tế có đúng 5.000 dòng và 25 cột gốc.
- **Bộ lọc** · Năm xuất bản, `primary_topic.subfield.id:1702`, `type:article`, `has_doi:true`, `has_abstract:true` và `language:en`.
- **Lấy mẫu và loại trùng** · [Notebook thu thập](../notebooks/Data_Collection.ipynb) lấy mẫu theo năm, mỗi batch yêu cầu `sample = 100` và `per_page = 100`. Seed gốc là 42, seed từng batch tính theo `42 + year * 10000 + batch`, với `batch` bắt đầu từ 0. Loại trùng theo `paper_id`, giữ 1.000 bài duy nhất đầu tiên mỗi năm. Trước khi xuất, notebook kiểm tra trùng ID và DOI không phân biệt chữ hoa/thường; CSV hiện tại không có trường hợp trùng nào.
- **Thời điểm thu thập** · Metadata ghi thời điểm bắt đầu là `2026-12-13T09:55:53.550378+00:00`, tương ứng 16:55:53 ngày 13/12/2026, giờ Việt Nam (UTC+7). Metadata của lần này chưa lưu thời điểm kết thúc hoặc thời điểm lấy từng bài; không dùng thời điểm bắt đầu làm thời điểm đo chính xác cho toàn bộ mẫu. `cited_by_count` là số trích dẫn tích lũy tại lúc API trả dữ liệu từng bài.
- **Tuổi bài báo** · Năm tham chiếu là `reference_year = 2026` trong metadata. Toàn bộ CSV khớp công thức `paper_age = 2026 - publication_year`, nhận giá trị 2–6 theo năm lịch.
- **Phạm vi sử dụng** · So sánh các nhóm bài báo trong mẫu. Số bài mỗi năm phản ánh thiết kế lấy mẫu. Bộ lọc `article`, ngôn ngữ, DOI và abstract giới hạn tập ấn phẩm được quan sát.

SHA-256 của tệp đầu vào tại thời điểm đối chiếu:

```text
c09a70b27e9b7858f54f8c70fe66c3db579d4b98d582d1f0f5b57dbc1cbcb360
```

## Thống kê xác minh từ CSV

| Chỉ số | Giá trị |
| --- | ---: |
| Số bài / số cột gốc | 5.000 / 25 |
| Số bài mỗi năm 2020, 2021, 2022, 2023, 2024 | 1.000 |
| `paper_id` thiếu / trùng | 0 / 0 |
| DOI thiếu / trùng không phân biệt chữ hoa/thường | 0 / 0 |
| Trích dẫn trung bình | 30,0058 |
| Trung vị trích dẫn | 8 |
| Phương sai mẫu của trích dẫn | 26.231,7685 |
| Trích dẫn lớn nhất | 8.940 |
| Bài có 0 trích dẫn | 589 (11,78%) |
| Chủ đề chính phân biệt | 57 |
| Bài có `authors_count = 0` | 67 |
| Bài có `countries_count = 0` | 469 |
| Bài có `institutions_count = 0` | 577 |
| Ô thiếu ở `international_collaboration` | 469 |
| Ô thiếu ở `journal_or_conference` | 18 |
| Ô thiếu ở `source_type` | 18 |
| Tiêu đề thiếu | 0 |

Ba cột `international_collaboration`, `journal_or_conference` và `source_type` là các cột duy nhất có ô thiếu trong CSV gốc. Cờ hợp tác để trống đúng tại các bài có `countries_count = 0`; xem [data dictionary](data_dictionary.md) để phân biệt thiếu metadata với giá trị False.

## Trạng thái đầu ra phân tích

Notebook `00_Data_Understanding.ipynb` kiểm tra dữ liệu thực tế và xuất bảng profiling, số bài theo năm và biểu đồ phân phối. Tại thời điểm đối chiếu, `outputs/tables/data_profile.csv` và `outputs/tables/preparation_summary.csv` vẫn chứa số liệu của bản dữ liệu cũ; chưa có hai tệp `data/processed/openalex_ai_papers_clean.csv` và `data/processed/split_assignments.csv` cho bản mới.

Cần chạy lại notebook `00`, `01` rồi các notebook phân tích trên cùng CSV đầu vào. Trước khi chạy `01`, cần điều chỉnh bước chọn cột văn bản: `international_collaboration` có thể được pandas đọc thành `object` do chứa Boolean và ô trống, nên việc gọi `.str.strip()` lên cột này hiện gây `AttributeError`. Các số liệu trong bảng trên được tính trực tiếp từ CSV gốc, chưa qua bước làm sạch.
