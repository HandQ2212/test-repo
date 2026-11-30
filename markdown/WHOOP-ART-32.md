# Tải tập được tính thế nào? Vì sao thang đo không cộng tuyến tính

Một thắc mắc rất phổ biến là: “Tại sao sáng tập đạt 8 điểm, chiều tập thêm một buổi 8 điểm nữa mà tổng cả ngày lại chỉ quanh 11–12 điểm chứ không phải 16?”. Câu trả lời nằm ở bản chất **phi tuyến (logarit)** của thang đo tải trong các hệ thống tham khảo.

Khi theo dõi trên &lt;Tên App/&gt;, hiểu cách kết hợp thời lượng, vùng nhịp tim và tải cơ sẽ giúp bạn tránh đọc sai ý nghĩa các con số.

## Ba đầu vào cốt lõi của phép tính tải

1. **Thời gian tim hoạt động ở các vùng nhịp tim cao:** Thời gian duy trì ở Zone 3–5 đóng góp trọng số lớn hơn nhiều so với thời gian ở Zone 1–2. [S01](https://www.whoop.com/us/en/thelocker/how-does-whoop-strain-work-101/)
2. **Mức dự trữ nhịp tim cá nhân:** Hệ thống đối chiếu nhịp tim ghi được với nhịp tim nghỉ và nhịp tim tối đa của chính bạn để ước tính mức gắng sức tương đối. [S01](https://www.whoop.com/us/en/thelocker/how-does-whoop-strain-work-101/) [S02](https://developer.whoop.com/docs/whoop-101/)
3. **Ước tính tải cơ (Muscular Load):** Với những bài tập có lực kháng như nâng tạ mà nhịp tim không duy trì cao liên tục, một số hệ thống tính thêm tải cơ dựa trên gia tốc kế hoặc nhật ký bài tập (hiệp, lần lặp, mức tạ). [S40](https://support.whoop.com/s/article/WHOOP-Strain?language=en_US)

## Vì sao thang 0–21 không cộng thẳng?

Trong mô hình tham khảo, mức tải được thiết kế theo đường cong phi tuyến: việc tăng từ mức 5 lên mức 6 đòi hỏi ít công sức tim mạch hơn rất nhiều so với việc tăng từ mức 15 lên mức 16. [S01](https://www.whoop.com/us/en/thelocker/how-does-whoop-strain-work-101/) [S02](https://developer.whoop.com/docs/whoop-101/)

| Hình thức so sánh | Cách tính cộng tuyến tính (như sRPE AU) | Thang thuật toán phi tuyến 0–21 |
|---|---|---|
| Hai buổi bằng nhau | 120 AU + 120 AU = 240 AU [S60](https://pubmed.ncbi.nlm.nih.gov/11708692/) | Buổi 8 + Buổi 8 ≈ 11–12 điểm (không bằng 16) [S01](https://www.whoop.com/us/en/thelocker/how-does-whoop-strain-work-101/) |
| Đặc điểm | Tỷ lệ thuận với phút × RPE [S60](https://pubmed.ncbi.nlm.nih.gov/11708692/) | Càng lên cao càng khó tăng thêm từng điểm [S01](https://www.whoop.com/us/en/thelocker/how-does-whoop-strain-work-101/) |
| Điểm mạnh | Dễ tính thủ công với mọi môn tập | Tóm tắt mức quá tải tim mạch cực đại rõ rệt hơn |

Do khác biệt đơn vị và cấu trúc toán học này, bạn không nên chia tỷ lệ để quy đổi điểm sRPE (AU) sang thang 0–21 hoặc ngược lại. [S60](https://pubmed.ncbi.nlm.nih.gov/11708692/)

## Vì sao nâng tạ nặng đôi khi vẫn ra điểm tim mạch thấp?

Khi tập sức mạnh với thời gian nghỉ giữa các hiệp từ 2–3 phút, nhịp tim có thể vọt lên ngắn rồi hạ nhanh khi bạn nghỉ ngơi. Nếu chỉ dựa vào cảm biến quang học trên cổ tay, phần áp lực lớn lên cơ bắp và hệ thần kinh vận động có thể bị đánh giá thấp hơn thực tế. [S40](https://support.whoop.com/s/article/WHOOP-Strain?language=en_US)

Vì vậy, ghi chú lại số hiệp, số lần lặp và cảm giác gắng sức (RPE) ngay sau buổi tập sức mạnh trên &lt;Tên App/&gt; là cách bù đắp khoảng trống dữ liệu rất hữu ích. [S40](https://support.whoop.com/s/article/WHOOP-Strain?language=en_US) [S60](https://pubmed.ncbi.nlm.nih.gov/11708692/)

## Lưu ý sai số và an toàn

Cử động gập cổ tay mạnh khi chống đẩy, kéo xà hoặc cầm tạ dễ tạo nhiễu lên cảm biến quang học. Đeo dây chắc chắn cao hơn xương cổ tay 1–2 cm giúp cải thiện tín hiệu, nhưng thiết bị đeo vẫn chỉ cung cấp ước tính tham khảo. Nếu có đau ngực, choáng hoặc mệt kiệt bất thường, cần dừng tập và kiểm tra y tế.

## Nguồn tham khảo và phạm vi hỗ trợ

- **S01** —  [Cách tính điểm tải vận động Strain](https://www.whoop.com/us/en/thelocker/how-does-whoop-strain-work-101/). Phạm vi tài liệu: Thang Strain phi tuyến 0–21; Day Strain và Activity Strain; tải tim mạch và cơ bắp.
- **S02** —  [Phân biệt tải trong ngày và tải từng hoạt động](https://developer.whoop.com/docs/whoop-101/). Phạm vi tài liệu: Định nghĩa Sleep, Recovery, Strain và tính phi tuyến của Strain.
- **S40** —  [Các cách ước tính tải tim mạch và tải cơ](https://support.whoop.com/s/article/WHOOP-Strain?language=en_US). Phạm vi tài liệu: Tải cơ tự động theo loại/thời lượng; liên kết bài sau tập; Strength Trainer ghi sets, reps, weights.
- **S60** — Foster C, Florhaug JA, Franklin J, et al. J Strength Cond Res. 2001;15(1):109–115. [Nghiên cứu gốc về theo dõi tải bằng session-RPE](https://pubmed.ncbi.nlm.nih.gov/11708692/). PMID 11708692. Phạm vi tài liệu: Session-RPE để theo dõi tải trong các hình thức tập; điểm cảm nhận và điểm nhịp tim không cùng giá trị tuyệt đối.

> Bài biên soạn độc lập bởi Pulse & Vitality. Nội dung biên soạn ngày 30/11/2026; nguồn đối chiếu 2026-11-30. Liên kết được đặt tên theo chủ đề; tên tài liệu gốc và đơn vị phát hành có trên trang nguồn.
