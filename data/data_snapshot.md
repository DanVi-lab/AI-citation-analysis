# Bản chụp dữ liệu OpenAlex

- **Tệp đầu vào** · `data/raw/openalex_ai_papers.csv`.
- **Nguồn** · OpenAlex Works API, endpoint `https://api.openalex.org/works`.
- **Đơn vị lấy mẫu** · Bài báo. Thiết kế lấy 1.000 bài mỗi năm xuất bản từ 2020 đến 2024.
- **Bộ lọc** · Năm xuất bản, `primary_topic.subfield.id:1702`, `type:article`, `has_doi:true`, `has_abstract:true` và `language:en`.
- **Lấy mẫu và loại trùng** · Notebook thu thập lấy mẫu theo năm và theo batch. Seed gốc là 42, seed từng batch tính theo `42 + year * 10000 + batch`. Dùng `paper_id` để loại trùng.
- **Ngày thu thập** · Chưa xác minh được ngày chụp từ CSV. `cited_by_count` và `paper_age` được giữ theo bản dữ liệu có sẵn.
- **Phạm vi sử dụng** · So sánh các nhóm bài báo trong mẫu. Số bài mỗi năm phản ánh thiết kế lấy mẫu. Bộ lọc `article`, ngôn ngữ, DOI và abstract giới hạn tập ấn phẩm được quan sát.

Notebook `00_Data_Understanding.ipynb` kiểm tra dữ liệu thực tế và xuất bảng profiling, số bài theo năm và biểu đồ phân phối.
