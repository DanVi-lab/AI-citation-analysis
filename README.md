# DS111 OpenAlex Citation Analysis

**Citation Analysis of AI Research Articles Using OpenAlex Data**

*Phân tích số lượt trích dẫn bài báo AI trên dữ liệu OpenAlex theo quy trình CRISP-DM.*

| Thông tin | Nội dung |
| --- | --- |
| Học phần / nhóm | DS111 · Phân tích dữ liệu / Nhóm 04 |
| Nhân sự / thời gian | 02 thành viên / 04 tuần |
| Dữ liệu | OpenAlex Works API · 5.000 bài báo AI xuất bản 2020–2024 |
| Phương pháp | EDA, kiểm định, Poisson, Negative Binomial và Random Forest |
| Sản phẩm | Dữ liệu, notebook, dashboard Streamlit, báo cáo và slide |

README triển khai [proposal CRISP-DM](Proposal_DS111_CRISP_DM.pdf) thành kế hoạch làm việc. Xem [lộ trình và checklist](#7-kế-hoạch-thực-hiện--04-tuần) để biết ai làm gì và bàn giao tệp nào. Các tệp trong cây thư mục là vị trí dự kiến, ngoại trừ các tài liệu và dữ liệu hiện có được nêu ở mục 11.

## 1. Bối cảnh và động lực

Số lượt trích dẫn tích lũy là một chỉ báo về mức độ quan tâm khoa học. Bài xuất bản sớm hơn thường có nhiều thời gian tích lũy trích dẫn. Khi phân tích hợp tác, truy cập mở và chủ đề, đồ án xem xét đồng thời năm xuất bản và các đặc điểm bài báo.

## 2. Mục tiêu và câu hỏi phân tích

Mô tả phân phối trích dẫn, kiểm tra khác biệt giữa các nhóm, phân tích mối liên hệ có điều kiện và đánh giá khả năng ước lượng trên dữ liệu giữ lại.

| Câu hỏi | Kịch bản |
| --- | --- |
| G1 · Trích dẫn phân bố ra sao và khác biệt thế nào theo năm xuất bản? | S1 |
| G2 · Quy mô nhóm tác giả và hợp tác nghiên cứu liên hệ thế nào với trích dẫn? | S2 |
| G3 · Các nhóm truy cập mở và chủ đề AI khác biệt thế nào về trích dẫn? | S3 |
| G4 · Mối liên hệ nào còn tồn tại khi kiểm soát đồng thời các yếu tố? | S4 |
| G5 · Negative Binomial và Random Forest có vượt baseline theo năm trên tập test? | S5 |

## 3. Dữ liệu và phạm vi phân tích

Chốt đơn vị phân tích là một bài báo. Mẫu cân bằng theo năm phục vụ so sánh trong mẫu. Mục tiêu mô hình là ước lượng số trích dẫn tích lũy tại thời điểm chụp. Chốt trước thước đo MAE, RMSE, R² và nguyên tắc dùng chung tập test.

Bản dữ liệu thu thập ngày 13/12/2026 có 5.000 bài, 25 cột và đúng 1.000 bài mỗi năm 2020–2024. Trích dẫn trung bình là 30,0058, trung vị 8, phương sai mẫu 26.231,7685, cực đại 8.940; có 589 bài chưa có trích dẫn và 57 chủ đề. Xem [thông tin bản chụp](data/data_snapshot.md) và [data dictionary](data/data_dictionary.md) để đối chiếu chi tiết.

Số liệu trong proposal là mốc tham khảo của mẫu cũ. Hai mẫu khác nhau về thành phần bài báo, nên chênh lệch thống kê giữa hai bản không được diễn giải thành mức tăng trích dẫn của cùng một tập bài.

| Thành phần | Trường tiêu biểu |
| --- | --- |
| Định danh và mục tiêu | `paper_id`, `cited_by_count` |
| Thời gian | `publication_year`, `publication_month` |
| Hợp tác | `authors_count`, `countries_count`, `institutions_count` |
| Công bố và chủ đề | `is_open_access`, `oa_status`, `source_type`, `primary_topic` |
| Nội dung | `reference_count`, `abstract_word_count`, `title_word_count` |

Bộ lọc OpenAlex giới hạn vào bài dạng `article`, tiếng Anh, có DOI và abstract, thuộc phân ngành AI. Việc lấy 1.000 bài mỗi năm cho phép so sánh các năm trong mẫu. Suy luận giới hạn ở mẫu khảo sát và các mối liên hệ quan sát được.

## 4. Phương pháp đề xuất

| Kịch bản | Phương pháp | Kết quả cần diễn giải |
| --- | --- | --- |
| S1 | Thống kê mô tả, Spearman, Kruskal–Wallis | Phân phối trích dẫn và khác biệt theo năm |
| S2 | Phân tích theo nhóm, Spearman, Mann–Whitney U, Kruskal–Wallis | Mối liên hệ với tác giả và hợp tác |
| S3 | ANOVA, Welch ANOVA hoặc Kruskal–Wallis với hậu kiểm tương ứng | Khác biệt về OA và chủ đề |
| S4 | Poisson và Negative Binomial, chẩn đoán phần dư, IRR | Mối liên hệ sau khi kiểm soát đồng thời các biến |
| S5 | Baseline theo năm, Random Forest và đối chiếu với S4 | Khả năng ước lượng ngoài mẫu |

## 5. Thiết kế thực nghiệm và chỉ số đánh giá

- Chia train/test 80/20, phân tầng theo năm xuất bản với seed 42: 4.000 bài train và 1.000 bài test. Notebook `01` đọc thiết lập chia tập từ `src/config.py`. S4 và S5 đọc cùng tệp phân tập đã lưu theo `paper_id`. Cách chia này đánh giá trên các bài khác trong cùng phạm vi năm, chưa đánh giá dự báo cho năm tương lai.
- S1–S3 mô tả toàn mẫu để trả lời G1–G3. Mọi lựa chọn biến dựa trên quan hệ với trích dẫn, điền giá trị thiếu, mã hóa và chọn cấu hình cho S4–S5 chỉ dùng train/validation. Không chọn biến theo p-value trên toàn mẫu. Khi cross-validation, fit các bước học từ dữ liệu trong phần train của từng fold; dùng test sau khi chốt cấu hình.
- Dùng MAE làm tiêu chí chính để chọn cấu hình trên validation; báo cáo thêm RMSE và R². Tính cả ba chỉ số trên cùng các bài báo test, trên thang lượt trích dẫn gốc. Báo cáo cỡ mẫu và điểm chênh lệch so với baseline; phân tích thêm sai số theo năm và nhóm trích dẫn vì RMSE nhạy với cực trị.
- Báo cáo IRR và CI 95% cho hồi quy. Dùng Permutation Importance để phân tích mức độ phụ thuộc của hiệu năng vào đặc trưng. SHAP là phần mở rộng.

## 6. Giả thuyết và kết quả kỳ vọng

- **H1:** Năm xuất bản liên hệ với lượt trích dẫn.
- **H2:** Quy mô tác giả và hợp tác liên hệ với lượt trích dẫn.
- **H3:** Lượt trích dẫn khác biệt giữa các nhóm OA hoặc chủ đề.
- **H4:** Một số mối liên hệ thay đổi sau khi kiểm soát các biến khác.

Các giả thuyết cần được kiểm chứng. G5 được trả lời theo hiệu năng đo trên test, kể cả khi mô hình kém baseline.

## 7. Kế hoạch thực hiện — 04 tuần

### 7.1. Lộ trình tổng quan

| Giai đoạn | Thời gian | Phụ trách | Phụ thuộc |
| --- | --- | --- | --- |
| 1. Hiểu bài toán | Đầu tuần 1 | A và B | Proposal |
| 2. Hiểu dữ liệu | Tuần 1 | A, B đối chiếu | Bản CSV gốc |
| 3. Chuẩn bị dữ liệu | Tuần 1 | B, A kiểm tra | Hồ sơ dữ liệu |
| 4. Phân tích và mô hình hóa | Tuần 1–3 | A làm S1, S2, S4; B làm S3, S5 | Dữ liệu sạch và split |
| 5. Đánh giá | Tuần 3 | B, A đối chiếu | Dự đoán S4 và S5 |
| 6. Bàn giao | Tuần 4 | A làm báo cáo; B làm dashboard và slide | Phân tích và đánh giá |

### 7.2. Các bước thực hiện chi tiết

Các ô bên dưới là việc dự kiến thực hiện.

#### Giai đoạn 1 — Hiểu bài toán

**Mục tiêu**

Thống nhất câu hỏi, phạm vi suy luận và chuẩn đánh giá trước khi phân tích.

A và B cùng thực hiện.

- [ ] Chốt G1–G5 theo mục 2 và thống nhất biến đích.
- [ ] Chốt phạm vi mẫu, ý nghĩa số trích dẫn tích lũy và tiêu chí đánh giá theo mục 5.

**Đầu ra**

- Mục tiêu, phạm vi, bảng G1–G5 và tiêu chí đánh giá được thống nhất trong `README.md`.

**Tiêu chí chuyển bước** · Mỗi câu hỏi có một kịch bản phân tích và nhóm thống nhất cách diễn giải kết quả.

#### Giai đoạn 2 — Hiểu dữ liệu

**Mục tiêu**

Xác minh bản chụp OpenAlex và lập danh sách vấn đề cần xử lý.

**Phụ trách** · A lập hồ sơ dữ liệu, B đối chiếu các vấn đề cần xử lý. Áp dụng CRISP-DM và EDA sơ bộ từ Bài 01 và Bài 04.

- [ ] Kiểm tra bản CSV có 5.000 dòng, 25 thuộc tính gốc và 1.000 bài mỗi năm từ 2020 đến 2024. Kiểm tra `paper_id` và DOI không trùng, kiểu dữ liệu, miền giá trị và giá trị thiếu. Bản mới có 67 bài có 0 tác giả, 469 bài có 0 quốc gia, 577 bài có 0 tổ chức, 18 bài thiếu `source_type` và không thiếu tiêu đề. Cột `international_collaboration` có 469 ô trống, khớp các bài có 0 quốc gia.
- [ ] Ghi lại truy vấn OpenAlex Works API, bộ lọc `primary_topic.subfield.id = 1702`, loại `article`, tiếng Anh, có DOI và abstract. Ghi cách lấy mẫu theo năm và seed thu thập. Metadata xác nhận bắt đầu thu thập lúc 16:55:53 ngày 13/12/2026 (UTC+7), chưa ghi thời điểm kết thúc hoặc thời điểm lấy từng bài.
- [ ] Tính lại thống kê từ CSV đang dùng và đối chiếu với mục 3 cùng `data/data_snapshot.md`. Khi so sánh với proposal, ghi rõ đó là hai mẫu khác nhau; không dùng các mốc của mẫu cũ làm kết quả cho bản mới.
- [ ] Vẽ phân phối và boxplot trích dẫn. Kiểm tra đuôi phải, cực trị hợp lệ, tỷ lệ 0, cỡ mẫu của chủ đề và mức độ thiếu theo năm.
- [ ] Ghi nhóm trường chính gồm thời gian xuất bản, số tác giả/quốc gia/tổ chức, OA và loại nguồn, chủ đề, số tài liệu tham khảo, độ dài tiêu đề và abstract. Phân biệt trường định danh, biến mô tả, biến đích và ứng viên đầu vào.

**Đầu ra**

| Tệp | Nội dung |
| --- | --- |
| `notebooks/00_Data_Understanding.ipynb` | Kiểm tra schema, profiling, EDA sơ bộ và danh sách vấn đề cần xử lý |
| `data/raw/openalex_ai_papers.csv` | Bản chụp đầu vào |
| `data/data_snapshot.md` | Nguồn, truy vấn, lấy mẫu, seed, ngày chụp và giới hạn bản chụp |
| `outputs/tables/data_profile.csv` | Chất lượng dữ liệu, giá trị thiếu và các thống kê xác minh từ CSV |
| `outputs/figures/citation_distribution_raw.png` | Phân phối trích dẫn trước tiền xử lý |

**Tiêu chí chuyển bước** · A và B thống nhất các trường hợp thiếu, giá trị 0 và cực trị cần xử lý, đồng thời xác định bản chụp dùng chung.

#### Giai đoạn 3 — Chuẩn bị dữ liệu

**Mục tiêu**

Tạo dữ liệu sạch, tài liệu mô tả biến và tập train/test dùng chung.

**Phụ trách** · B triển khai, A kiểm tra đầu ra. Áp dụng xử lý dữ liệu thiếu, biến đổi và mã hóa từ Bài 02.

- [ ] Giữ các dòng thiếu metadata, lượt trích dẫn bằng 0 và các cực trị hợp lệ. Giữ số 0 ở các cột đếm gốc, tạo nhóm `Unknown` khi chưa biết thông tin tác giả/quốc gia và tránh chia cho 0. Đọc `international_collaboration` bằng kiểu Boolean có thể thiếu; không điền False cho ô trống và không gọi `.str.strip()` lên cột Boolean.
- [ ] Tạo `authors_group`, `collaboration_type`, `multi_institution`, `missing_country_info`, `institutions_per_author` và `countries_per_author`. Giữ ô thiếu trong CSV sạch; chỉ điền khi tạo đầu vào mô hình theo bảng dưới đây. Rà 18 đặc trưng ứng viên, không mặc định dùng đồng thời tất cả. Với S4, bắt đầu bằng đặc tả gọn từ năm xuất bản, số tác giả, thông tin hợp tác và tổ chức; hai biến tỷ lệ là ứng viên bổ sung. Giữ `publication_year` và bỏ `paper_age` khỏi đầu vào mô hình vì `paper_age = 2026 - publication_year`.
- [ ] Dùng `log1p(cited_by_count)` để thăm dò và kiểm định khi phù hợp. Dùng số đếm gốc cho Negative Binomial. Loại trường định danh, `fwci` và biến dẫn xuất từ mục tiêu khỏi đầu vào mô hình.
- [ ] Mã hóa nhị phân cho biến hai trạng thái, One-Hot cho biến phân loại và chọn nhóm tham chiếu cho hồi quy. Trong một đặc tả S4, chọn `is_open_access` hoặc `oa_status`; khi đã mã hóa `collaboration_type` có nhóm `Unknown`, không thêm `missing_country_info`. Với các biến đếm và nhóm dẫn xuất còn lại, kiểm tra dư thừa trước khi dùng cùng nhau.
- [ ] Chia train/test 80/20, phân tầng theo `publication_year`, seed 42 theo tài liệu phân công. Lưu một dòng cho mỗi `paper_id` với cột `split` là `train` hoặc `test`. Fit các bước học tham số trong train, hoặc trong phần train của từng fold khi cross-validation. Dùng validation trong train cho quyết định mô hình và giữ test đến lần đánh giá cuối.
- [ ] Rà nhóm hiếm trước khi mã hóa mô hình: `source_type` hiện có 14 bài `conference`, 85 bài `repository`, 4.883 bài `journal` và 18 ô thiếu; 10 chủ đề có dưới 20 bài. Nhóm có dưới 20 bài trên train có thể gộp thành `Other`; giữ `Unknown` riêng và xử lý nhãn chưa gặp khi áp dụng lên validation/test.
- [ ] Lặp lại EDA sau làm sạch, kiểm tra thay đổi số dòng, mức độ thiếu, miền giá trị và phân phối. Ghi quy tắc làm sạch, các đặc trưng được chọn và số dòng thực tế dùng cho từng mô hình.

Các quy tắc sau chỉ áp dụng trong pipeline mô hình nếu dùng biến tương ứng; không ghi đè giá trị thiếu trong CSV sạch.

| Biến | Xử lý đầu vào mô hình |
| --- | --- |
| `multi_institution` | Chuyển thành ba nhóm: một tổ chức / nhiều tổ chức / `Unknown` |
| `institutions_per_author` | Điền trung vị trên train, kèm cờ thiếu thông tin tổ chức |
| `countries_per_author` | Điền trung vị trên train, dùng `missing_country_info` để nhận diện thiếu metadata quốc gia |
| `source_type` | Điền nhãn `Unknown` rồi mã hóa phân loại |

Không điền 0 cho hai biến tỷ lệ. Học trung vị và bộ mã hóa từ train, hoặc phần train của từng fold. Nếu cờ thiếu đã được biểu diễn bởi một nhóm `Unknown` trong S4, tránh thêm cột trùng thông tin. Các biến số khác nếu được chọn cũng cần quy tắc xử lý thiếu trước khi fit mô hình.

**Đầu ra**

| Tệp | Nội dung |
| --- | --- |
| `notebooks/01_Data_Preparation.ipynb` và `src/preprocessing.py` | Quy trình làm sạch, tạo biến, chia tập và logic dùng chung |
| `src/config.py` | Đường dẫn dữ liệu và đầu ra, tên cột dùng chung, seed và tỷ lệ chia test |
| `data/processed/openalex_ai_papers_clean.csv` | Dữ liệu sạch theo từng bài báo, dùng cho S1–S5 và dashboard |
| `data/processed/split_assignments.csv` | Phân tập cố định để S4 và S5 ghép bằng `paper_id` |
| `data/data_dictionary.md` | Tên biến, kiểu dữ liệu, ý nghĩa, cách tạo, giá trị thiếu và vai trò |
| `outputs/tables/preparation_summary.csv` | Đối chiếu trước/sau xử lý và số dòng theo năm, theo tập |

**Tiêu chí chuyển bước** · ID duy nhất, toàn bộ ID có phân tập hợp lệ, train và test không giao nhau, dữ liệu sạch khớp data dictionary.

#### Giai đoạn 4 — Phân tích và mô hình hóa

**Mục tiêu**

Hoàn thành EDA, kiểm định và hai hướng mô hình hóa cho G1–G5.

##### S1 — Tổng quan và thời gian · A, tuần 1

- [ ] Chạy `02_S1_Overview.ipynb`. Tính N, mean, median, IQR, tỷ lệ 0 và P95/P99 trên toàn mẫu và theo năm. Dùng histogram, boxplot và biểu đồ đường, đối chiếu thang gốc với `log1p`. Dùng Spearman cho xu hướng theo năm và Kruskal–Wallis để kiểm tra khác biệt phân phối. Kiểm tra các bài trích dẫn cực cao, giữ cực trị hợp lệ và xem độ nhạy của thống kê khi cần. Không giả định trích dẫn giảm đều qua các năm.

**Đầu ra S1**

- `outputs/tables/s1_citations_by_year.csv` và `outputs/tables/s1_tests.csv`.
- `outputs/figures/s1_citation_by_year.png` và phần trả lời G1 trong notebook.

##### S2 — Tác giả và hợp tác · A, tuần 2

- [ ] Chạy `03_S2_Collaboration.ipynb`. Phân nhóm dựa trên phân phối và cỡ mẫu. So sánh hợp tác trong một quốc gia và hợp tác quốc tế, trình bày riêng nhóm `Unknown`. Dùng scatter, boxplot, pivot theo năm, Spearman cho biến đếm, Mann–Whitney U cho hai nhóm và Kruskal–Wallis cho nhiều nhóm khi phù hợp. Báo cáo N, p-value và độ lớn hiệu ứng; phân biệt mối liên hệ quan sát được với tác động nhân quả. Các quyết định chọn biến S4 dựa trên quan hệ với trích dẫn phải được kiểm tra trong train.

**Đầu ra S2**

- `outputs/tables/s2_collaboration_summary.csv` và `outputs/tables/s2_tests.csv`.
- `outputs/figures/s2_collaboration.png` và phần trả lời G2 trong notebook.

##### S3 — Truy cập mở và chủ đề · B, tuần 2

- [ ] Chạy `04_S3_Group_Analysis.ipynb`. So sánh Open Access với Closed Access, rồi xem sáu trạng thái OA hiện có: `bronze`, `closed`, `diamond`, `gold`, `green`, `hybrid`. Chọn lại 5–8 chủ đề theo tần suất của mẫu mới, ghi số bài và tỷ lệ mẫu được bao phủ; kết luận về chủ đề chỉ áp dụng cho các nhóm được chọn. Trình bày boxplot, grouped bar và đối chiếu theo năm. Hai nhóm OA/Closed hiện cùng trung vị 8, nên cần xem cả phân phối và độ lớn hiệu ứng. Ghi giả thuyết, thang đo, tính độc lập, phân phối phần dư và kiểm tra Levene. Chọn ANOVA/Tukey HSD, Welch ANOVA/Games–Howell hoặc Kruskal–Wallis/Dunn có hiệu chỉnh tùy giả định. Với Kruskal–Wallis, diễn giải kết quả theo phân phối hoặc thứ hạng. Báo cáo N, p-value, độ lớn hiệu ứng, khoảng tin cậy phù hợp và hiệu chỉnh nhiều phép so sánh.

**Đầu ra S3**

- `outputs/tables/s3_group_summary.csv`, `outputs/tables/s3_tests.csv` và `outputs/tables/s3_posthoc.csv` nếu thực hiện hậu kiểm.
- `outputs/figures/s3_oa_topics.png` và phần trả lời G3 trong notebook.

##### S4 — Hồi quy đa biến và giải thích · A, tuần 3

- [ ] Chạy `05_S4_Regression.ipynb`. Chọn biến từ kiến thức nghiệp vụ và kiểm tra trong train, theo quy tắc ở mục 5 và giai đoạn 3. Kiểm tra Pearson/Spearman, VIF và nhóm tham chiếu; giữ năm xuất bản để kiểm soát thời gian. Fit Poisson và Negative Binomial trên train, so sánh độ phù hợp và kiểm tra quá phân tán có điều kiện, phần dư, hội tụ cùng các bài có ảnh hưởng lớn. Ghi cách ước lượng tham số phân tán `alpha` của Negative Binomial. Chọn mô hình dựa trên chẩn đoán sau khi fit, không chỉ từ tỷ lệ phương sai/trung bình toàn mẫu. Báo cáo N, hệ số, IRR, CI 95%, p-value và đối chiếu với S1–S3.

**Đầu ra S4**

- `outputs/tables/s4_irr.csv` và `outputs/tables/s4_diagnostics.csv`.
- `outputs/predictions/s4_test_predictions.csv` gồm `paper_id` và `pred_negative_binomial`, một dòng cho mỗi bài test.
- Phần trả lời G4 trong notebook, gồm nhóm tham chiếu và biến kiểm soát.

##### S5 — Huấn luyện mô hình ước lượng · B, tuần 3

- [ ] Bắt đầu `06_S5_Evaluation.ipynb`. Tính baseline bằng trung bình trích dẫn theo năm trên train. Huấn luyện Random Forest Regression với pipeline xử lý thiếu và mã hóa đã nêu ở giai đoạn 3; chọn cấu hình bằng MAE trên validation hoặc cross-validation trong train, rồi sinh dự đoán test trên thang lượt trích dẫn gốc. Ghi tập đặc trưng và cấu hình cuối để tái lập.

**Đầu ra S5**

- Phần huấn luyện và cấu hình cuối trong `notebooks/06_S5_Evaluation.ipynb`.
- `outputs/predictions/s5_test_predictions.csv` gồm `paper_id`, `pred_baseline` và `pred_random_forest`.

**Tiêu chí chuyển bước** · hai tệp dự đoán có đúng tập ID test đã chốt. Kết quả kiểm định và IRR ghi rõ mẫu, nhóm, thang đo và giả định liên quan.

#### Giai đoạn 5 — Đánh giá và tổng hợp

**Mục tiêu**

Đối chiếu ba phương án trên cùng tập test và chốt diễn giải G1–G5.

**Phụ trách** · B tính điểm, A đối chiếu với hồi quy. Hoàn thiện phần đánh giá của `06_S5_Evaluation.ipynb`.

- [ ] Ghép hai tệp dự đoán với số trích dẫn thực theo `paper_id`. Kiểm tra ID duy nhất, đủ dòng, đúng tập test và cùng thang đo.
- [ ] Tính MAE, RMSE, R² cho baseline theo năm, Negative Binomial và Random Forest trên cùng mẫu. Ghi số quan sát và mức chênh lệch so với baseline.
- [ ] Xem sai số theo năm và nhóm trích dẫn. Dùng Permutation Importance và ghi rõ tập dữ liệu dùng để tính. SHAP là phần mở rộng nếu còn thời gian.
- [ ] Trả lời G5 theo số liệu thực tế, kể cả khi mô hình kém baseline. Đối chiếu kết quả S1–S3 với IRR của S4. Hoàn tất điều chỉnh mô hình trên train/validation trước khi đánh giá test; không dùng điểm test để chọn lại cấu hình. Trình bày giới hạn do mẫu cân bằng, phạm vi bộ lọc OpenAlex, metadata thiếu và thời điểm đo.

**Đầu ra**

| Tệp | Nội dung |
| --- | --- |
| `notebooks/06_S5_Evaluation.ipynb` | Huấn luyện, so sánh, giải thích sai số và trả lời G5 |
| `outputs/tables/model_metrics.csv` | MAE, RMSE, R² và N của ba phương án trên cùng test |
| `outputs/tables/error_by_group.csv` | Thống kê sai số và cỡ mẫu theo năm, nhóm trích dẫn |
| `outputs/tables/permutation_importance.csv` | Mức thay đổi hiệu năng khi xáo trộn đặc trưng |
| `outputs/figures/model_comparison.png` | Biểu đồ so sánh dùng trong báo cáo và slide |

**Tiêu chí chuyển bước** · nhóm đối chiếu được điểm số với dự đoán theo ID và chốt diễn giải cho cả G1–G5.

#### Giai đoạn 6 — Dashboard, báo cáo và bàn giao

**Mục tiêu**

Tích hợp kết quả vào các sản phẩm nộp và kiểm tra khả năng chạy lại.

**Phụ trách** · B làm dashboard và slide, A viết báo cáo, cả hai rà soát số liệu. Đây là bước trình bày sau năm giai đoạn CRISP-DM trong proposal.

| Phần dashboard Streamlit | Nội dung và nguồn |
| --- | --- |
| Overview | N, mean, median, tỷ lệ 0, phân phối và khác biệt theo năm từ dữ liệu sạch |
| Group Analysis | N, median theo bộ lọc và bảng kiểm định, p-value, độ lớn hiệu ứng đã xuất từ S2–S3 |
| Model Analysis | MAE, RMSE, R², IRR với CI 95% và đặc trưng nổi bật từ S4–S5 |

Thêm bộ lọc năm, chủ đề và OA. Hiển thị N sau lọc cho mô tả tương tác. Ghi rõ phạm vi mẫu của bảng kiểm định và kết quả mô hình tính sẵn.

Báo cáo dự kiến có 9 trang nội dung gồm giới thiệu 0,5 trang, mô tả dữ liệu 1,5 trang, phương pháp 2 trang, EDA 2 trang, kết quả 2,5 trang và kết luận 0,5 trang. Tính riêng bìa, tài liệu tham khảo và phụ lục. Dùng notebook hoặc phụ lục để trình bày mã nguồn. Báo cáo ghi truy vấn và nguồn OpenAlex, ngày chụp nếu xác minh được, cách lấy mẫu và phạm vi dùng AI hỗ trợ. Rà tài liệu tham khảo trong mục 8 của proposal để trích dẫn các nguồn thực sự sử dụng. Slide đi theo mạch câu hỏi, dữ liệu, phương pháp, kết quả, đánh giá và giới hạn.

**Đầu ra**

- `dashboard/app.py` và dữ liệu đầu vào để mở dashboard.
- `report/report.docx`, `report/report.pdf` và `report/slides.pptx`.
- Bộ bàn giao gồm CSV gốc/sạch, data dictionary, thông tin bản chụp, split, 7 notebook phân tích, notebook thu thập, module Python, bảng, biểu đồ, README và `requirements.txt`.
- Đối chiếu lần cuối N, kết quả kiểm định, IRR và điểm mô hình giữa notebook, dashboard, báo cáo và slide. Kiểm tra dashboard mở được và bộ lọc hoạt động đúng.

**Tiêu chí hoàn thành** · Nhóm chạy lại được luồng chính từ bản CSV đã chốt, mở được dashboard và đối chiếu được số liệu trong các sản phẩm nộp.

## 8. Rủi ro và phương án xử lý

| Rủi ro | Phương án |
| --- | --- |
| Phân phối lệch, nhiều giá trị 0 và cực trị | Dùng median/IQR và biểu đồ trên hai thang đo. Kiểm tra thêm độ nhạy khi cần. |
| Metadata thiếu hoặc nhóm hiếm | Theo dõi nhóm Unknown, rà cỡ mẫu và ghi rõ quy tắc gộp nhóm. |
| Biến giải thích dư thừa | Đối chiếu kiến thức nghiệp vụ, tương quan, VIF và validation. |
| Mô hình kém baseline | Báo cáo điểm thực tế và xác định nhóm có sai số cao. |
| Mẫu cân bằng theo năm | Giới hạn kết luận trong mẫu và ghi phạm vi bộ lọc OpenAlex. |

## 9. Tiêu chí hoàn thành

- [ ] CSV gốc, CSV sạch, data dictionary, thông tin bản chụp và phân tập khớp nhau.
- [ ] Bảy notebook phân tích chạy theo thứ tự với cùng bản chụp. Năm kịch bản đều có đầu ra và trả lời câu hỏi tương ứng.
- [ ] Dự đoán truy được đến `paper_id` và ba phương án được đánh giá trên cùng tập test.
- [ ] Dashboard đọc đúng bảng kết quả và hiển thị phạm vi của số liệu. Báo cáo và slide khớp với notebook.
- [ ] Bàn giao đầy đủ mã nguồn, môi trường, báo cáo Word/PDF và slide.

## 10. Tài liệu tham khảo

- [Đề cương CRISP-DM](Proposal_DS111_CRISP_DM.pdf), gồm danh mục tài liệu phương pháp và nguồn dữ liệu ở mục 8.
- [Tài liệu phân công](DS111-%20Phân%20tích%20dữ%20liệu.pdf), gồm phân công A/B và thiết lập chia tập.
- [Slide DS111](../Slides/) gồm CRISP-DM, xử lý dữ liệu, dashboard, EDA và phân tích dự đoán.

## 11. Tổ chức mã nguồn và kết quả

### 11.1. Cấu trúc thư mục dự kiến

Cây dưới đây là cấu trúc đích, giữ nguyên tên hai PDF tham chiếu. Hiện có [CSV gốc](data/raw/openalex_ai_papers.csv) và [notebook thu thập](notebooks/Data_Collection.ipynb). Toàn bộ code cào nằm trong notebook và lưu các bản thu thập mới riêng trong `data/raw/collections/`; xem mục 11.4 để chạy trên VS Code.

```text
Đồ án/
├── README.md
├── Proposal_DS111_CRISP_DM.pdf
├── DS111- Phân tích dữ liệu.pdf
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/openalex_ai_papers.csv
│   ├── processed/
│   │   ├── openalex_ai_papers_clean.csv
│   │   └── split_assignments.csv
│   ├── data_dictionary.md
│   └── data_snapshot.md
├── notebooks/
│   ├── Data_Collection.ipynb
│   ├── 00_Data_Understanding.ipynb
│   ├── 01_Data_Preparation.ipynb
│   ├── 02_S1_Overview.ipynb
│   ├── 03_S2_Collaboration.ipynb
│   ├── 04_S3_Group_Analysis.ipynb
│   ├── 05_S4_Regression.ipynb
│   └── 06_S5_Evaluation.ipynb
├── src/
│   ├── config.py
│   ├── preprocessing.py
│   └── modeling_data.py
├── outputs/
│   ├── tables/
│   ├── figures/
│   └── predictions/
├── dashboard/
│   └── app.py
└── report/
    ├── report.docx
    ├── report.pdf
    └── slides.pptx
```

Luồng chạy chính là `00 → 01 → 02–04 → 05 → 06 → dashboard và báo cáo`. Các bảng và diễn giải hiện có của `00–04` vẫn thuộc mẫu cũ; cần sửa bước nhận diện cột Boolean ở notebook `01`, tạo lại CSV sạch và split, rồi chạy lại các notebook với dữ liệu mới. Ba notebook `02–04` có thể chạy song song sau khi có dữ liệu sạch. `06` có thể chuẩn bị baseline và Random Forest song song với `05`, rồi ghép dự đoán khi S4 bàn giao.

### 11.2. Quy ước bàn giao

- `src/config.py` khai báo đường dẫn CSV gốc, CSV sạch, `split_assignments.csv` và `outputs/`, cùng tên cột `paper_id`, `cited_by_count` và `publication_year`. Thiết lập chung gồm `RANDOM_STATE = 42` và `TEST_SIZE = 0.20`. Lưu siêu tham số riêng của Random Forest cùng kết quả thực nghiệm trong notebook `06`.

- Giữ CSV gốc theo bản chụp; ghi thông tin truy vấn, thời điểm chụp nếu biết và seed lấy mẫu trong `data/data_snapshot.md`.
- Lưu bảng, biểu đồ và dự đoán ở ba thư mục con của `outputs/`. Tệp dự đoán chứa một dòng trên mỗi `paper_id`; bảng tổng hợp ghi phạm vi, cỡ mẫu và thang đo.
- Ghi seed, đặc trưng, cấu hình và cách chọn mô hình trong notebook tương ứng. Khi đổi dữ liệu đầu vào, chạy lại các bảng, biểu đồ và diễn giải liên quan trước khi đưa vào báo cáo.
- Đặt phần tiền xử lý dùng chung trong `src/`. Dùng notebook để điều phối bước chạy, kiểm tra đầu vào và diễn giải kết quả.
- S4–S5 dùng `load_model_data()` trong `src/modeling_data.py` để đọc, kiểm tra và ghép phân tập đã lưu; dùng `validate_predictions()` để kiểm tra bảng dự đoán theo ID test. `prepare_model_features()` trong `src/preprocessing.py` tạo nhóm tổ chức và chuẩn hóa nhãn thiếu cho các biến phân loại được chọn; các bước điền thiếu số và mã hóa vẫn fit trong từng fold train.

### 11.3. Chạy từ máy cá nhân

Từ thư mục `Đồ án/`, tạo môi trường Python, cài thư viện và chạy các notebook theo thứ tự đã ghi ở mục 1. `requirements.txt` dự kiến gồm Pandas, NumPy, Matplotlib, Seaborn, SciPy, Statsmodels, scikit-learn, Streamlit và các thư viện cần cho hậu kiểm thực tế.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

Dùng kernel từ `.venv` để chạy notebook. Notebook thu thập chỉ cần chạy khi nhóm muốn tái thu thập.

### 11.4. Thu thập trên VS Code

Mở `notebooks/Data_Collection.ipynb`, chọn kernel `.venv` có `requests`, `pandas` và `ipykernel`, rồi chạy các cell theo thứ tự. Toàn bộ code cào nằm ngay trong notebook; không cần `collection.py` hay Colab.

Cell **Nhập API key** dùng `getpass` để nhập ẩn. Không dán key vào code. Cấu hình mặc định lấy 1.000 bài mỗi năm 2020–2024 theo bộ lọc AI/article/tiếng Anh/có DOI và abstract, giữ schema 25 cột.

Mỗi lần chạy với `RESUME_DIR = None` tạo một thư mục mới trong `data/raw/collections/`, gồm `metadata.json`, checkpoint `papers_<nam>.csv` và CSV cuối `openalex_ai_papers.csv`. CSV cũ không bị ghi đè. Nếu bị ngắt, điền đường dẫn thư mục lần cào vào `RESUME_DIR`, giữ nguyên cấu hình và chạy lại các cell từ đầu. Checkpoint JSON của phiên bản trước vẫn có thể được đọc để chạy tiếp. Dữ liệu của một lần chạy tiếp có thể được lấy ở nhiều thời điểm.

Sau khi chọn bản mới để phân tích, cập nhật `RAW_DATA_PATH` trong `src/config.py` tới CSV mới rồi chạy lại các notebook từ `00`.
