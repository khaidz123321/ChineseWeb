# Web học tiếng Trung cho người Việt – Yêu cầu nghiệp vụ & Prompt xây dựng

> Tài liệu chuyển hoá ghi chú yêu cầu của khách thành yêu cầu nghiệp vụ có thể nghiệm thu, kèm prompt chi tiết để giao cho đội phát triển hoặc công cụ AI sinh mã. Phiên bản 1.0 – 15/12/2026.

## 1. Khách nói gì – và ý thật sự là gì

| Ghi chú gốc của khách | Diễn giải nghiệp vụ |
|---|---|
| "Không nhạy tiếng → load lâu" | Nghe xong phải mất vài giây mới hiểu; người học chưa có phản xạ nghe – hiểu trực tiếp. |
| "Ngược tiếng khi biên dịch" | Trật tự từ tiếng Trung khác tiếng Việt ở nhiều chỗ (định ngữ đứng trước danh từ, thời gian/nơi chốn đứng trước động từ). Người học nghe đến đâu phải "đảo lại" trong đầu đến đó nên chậm. |
| "Việt dịch Anh dễ word by word, tiếng Trung thì không" | Cách học dịch từng từ không dùng được với tiếng Trung. Cần dạy theo **cụm** và **khung câu**, tập hiểu theo đúng trật tự tiếng Trung thay vì dịch ngược. |
| "Một số từ theo hoàn cảnh, chưa hiểu ý nghĩa, mặc dù là trợ từ" | Hư từ/trợ từ (了, 的, 得, 地, 过, 着, 吗, 呢, 吧, 啊, 把, 被, 就, 才…) không có nghĩa từ điển rõ ràng, nghĩa thay đổi theo ngữ cảnh. Cần một cách dạy riêng: chức năng + vị trí + so sánh có/không có trợ từ. |
| "Basic, dễ nhìn, không nhiều khối phức tạp, dễ thao tác" | Giao diện tối giản: mỗi màn hình một việc, ít menu, nút lớn, thao tác được bằng bàn phím. |
| "Cần cái liên tưởng để dễ học (hình ảnh / câu vần…)" | Mỗi từ/chữ có ít nhất một "móc nhớ": âm Hán Việt, hình ảnh, câu chuyện bộ thủ, câu vần. |
| "Cần nguồn tài liệu, chia bài như nào, luồng hoạt động" | Cần thống nhất nguồn nội dung hợp pháp, cấu trúc khoá học và luồng người dùng. |
| "Kiểm tra nói qua micro thu tiếng" | Ghi âm giọng người học, chấm phát âm/thanh điệu và chỉ ra chỗ sai. |

## 2. Gốc vấn đề và hướng giải quyết sư phạm

### 2.1 Vì sao người Việt "ngược tiếng" khi nghe tiếng Trung

Tiếng Việt và tiếng Trung giống nhau ở khung Chủ – Động – Tân và lượng từ (三本书 = ba quyển sách). Khác biệt nằm ở các thành phần bổ sung:

| Hiện tượng | Tiếng Trung (trật tự gốc) | Dịch từng từ theo trật tự Trung | Tiếng Việt tự nhiên |
|---|---|---|---|
| Định ngữ trước danh từ | 漂亮的衣服 | đẹp / (của) / áo | áo đẹp |
| Thời gian, nơi chốn trước động từ | 我昨天在家吃饭 | tôi / hôm qua / ở nhà / ăn cơm | hôm qua tôi ăn cơm ở nhà |
| Bổ ngữ trình độ | 他跑得很快 | anh ấy / chạy / (đến mức) / rất nhanh | anh ấy chạy rất nhanh |
| Câu chữ 把 | 我把书放在桌子上 | tôi / (đem) sách / đặt / trên bàn | tôi đặt sách lên bàn |
| So sánh | 我比你高 | tôi / so với bạn / cao | tôi cao hơn bạn |

Điểm mấu chốt: tiếng Việt mở rộng **về sau** danh từ/động từ, tiếng Trung mở rộng **về trước**. Khi người học chờ nghe hết câu rồi mới đảo sang tiếng Việt, não phải giữ nhiều thông tin cùng lúc nên "load lâu".

### 2.2 Năm giải pháp đưa vào sản phẩm

1. **Hiểu xuôi theo trật tự Trung (gloss xuôi).** Mỗi câu hiển thị 3 tầng: chữ Hán + pinyin → nghĩa từng cụm *theo đúng trật tự tiếng Trung* → câu tiếng Việt tự nhiên. Người học tập hiểu "tôi / hôm qua / ở nhà / ăn cơm" mà không cần đảo.
2. **Khung câu tô màu.** Mỗi vị trí trong câu có một màu cố định trên toàn web (Chủ ngữ – Thời gian – Nơi chốn – Phó từ – Động từ – Bổ ngữ – Tân ngữ). Sau vài tuần, người học nhận ra "khối màu" trước khi hiểu từng chữ.
3. **Nghe theo cụm, không theo chữ.** Âm thanh được cắt theo cụm, cụm đang phát được tô sáng. Bài luyện "nghe cụm → chọn hình" giới hạn thời gian (3–5 giây) để ép phản xạ, không cho kịp dịch.
4. **Thang tốc độ và nói đuổi (shadowing).** Mỗi hội thoại nghe ở 0.75x → 1.0x → 1.25x; sau đó người học nói đuổi theo, có micro chấm điểm.
5. **Dạy trợ từ bằng cặp đối chiếu.** Mỗi trợ từ có thẻ riêng: chức năng, vị trí trong câu, cặp câu "có/không có trợ từ" khác nhau thế nào, từ gần nghĩa trong tiếng Việt (了 ≈ "rồi", 吧 ≈ "nhé/chứ", 呢 ≈ "thì sao/nhỉ") và cảnh báo chỗ không tương đương.

### 2.3 Hệ thống liên tưởng (móc nhớ)

- **Âm Hán Việt:** lợi thế riêng của người Việt. 学生 = học sinh, 图书馆 = đồ thư quán, 经济 = kinh tế. Mỗi chữ hiển thị âm Hán Việt; từ ghép có nghĩa gần với từ Hán Việt được gắn nhãn "Đoán được".
- **Bộ thủ kể chuyện:** 好 = 女 (nữ) + 子 (tử) → "có mẹ có con là tốt"; 休 = 亻(người) + 木 (cây) → "người dựa gốc cây là nghỉ ngơi".
- **Hình ảnh:** mỗi từ cụ thể (danh từ, động từ hành động) có một hình minh hoạ đơn giản, cùng một phong cách.
- **Câu vần:** câu ngắn có vần cho thanh điệu, trợ từ, cấu trúc dễ nhầm. Ví dụ tự soạn: *"Một ngang cao, hai vút lên, ba võng xuống, bốn rơi liền"*; *"的 đứng trước danh, 地 đứng trước hành, 得 theo sau động từ mà thành mức độ"*.
- **Màu thanh điệu:** thanh 1 – 4 và thanh nhẹ có màu cố định, dùng thống nhất ở pinyin, chữ Hán và biểu đồ chấm phát âm.

> Lưu ý nội dung: so sánh thanh điệu tiếng Trung với dấu tiếng Việt chỉ là gần đúng (thanh 2 ≈ dấu sắc, thanh 3 ≈ dấu hỏi, thanh 4 rơi từ cao xuống dứt khoát). Phải ghi rõ "gần đúng" và luôn kèm âm thanh chuẩn.

## 3. Đối tượng và phạm vi

- **Người dùng chính:** người Việt mới bắt đầu đến trung cấp (tương đương HSK 1–4), học trên máy tính, 15–30 phút/ngày.
- **Người dùng phụ:** quản trị viên nội dung (soạn/duyệt bài), giáo viên (xem tiến độ học viên – giai đoạn sau).
- **Nền tảng:** web chạy trên trình duyệt, ưu tiên desktop (Chrome, Edge, Safari, Firefox bản mới), co giãn được trên tablet/điện thoại nhưng không làm app di động.
- **Ngôn ngữ giao diện:** tiếng Việt.
- **Ngoài phạm vi giai đoạn 1:** lớp học trực tuyến, chat với người thật, thanh toán, app di động.

## 4. Yêu cầu nghiệp vụ

Mức ưu tiên: **M** = bắt buộc cho bản đầu tiên (MVP), **S** = nên có, **C** = có thể làm sau.

### 4.1 Tài khoản và đầu vào

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu |
|---|---|---|---|
| BR-01 | Đăng ký/đăng nhập bằng email + mật khẩu và Google. | M | Đăng ký xong vào thẳng màn hình chào; quên mật khẩu nhận email đặt lại. |
| BR-02 | Bài kiểm tra xếp lớp 5 phút (nghe, nhận mặt chữ, sắp xếp câu) hoặc chọn "Tôi mới bắt đầu". | M | Kết thúc bài, hệ thống gợi ý cấp độ và bài bắt đầu; người dùng có thể đổi. |
| BR-03 | Đặt mục tiêu học mỗi ngày (5 / 15 / 30 phút) và giờ nhắc. | S | Mục tiêu hiển thị trên trang chủ dưới dạng vòng tiến độ. |

### 4.2 Nội dung và cấu trúc khoá học

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu |
|---|---|---|---|
| BR-10 | Khoá học chia Cấp độ → Chủ đề → Bài học (xem mục 6). | M | Mỗi bài có đúng cấu trúc 6 bước; bài sau mở khi bài trước đạt ≥ 70%. Có nút "Học vượt" qua bài kiểm tra. |
| BR-11 | Mỗi từ vựng có: chữ Hán (giản thể, tuỳ chọn phồn thể), pinyin có dấu, âm Hán Việt, nghĩa Việt, loại từ, âm thanh, ít nhất 1 móc nhớ, 2 câu ví dụ. | M | Trình quản trị không cho xuất bản từ thiếu trường bắt buộc. |
| BR-12 | Mỗi câu ví dụ/hội thoại có 3 tầng: chữ Hán + pinyin, gloss xuôi theo cụm, câu Việt tự nhiên. Người học bật/tắt từng tầng. | M | Bật/tắt bằng phím tắt Alt+1/2/3; trạng thái được nhớ giữa các phiên. |
| BR-13 | Khung câu tô màu theo vai trò ngữ pháp, màu thống nhất toàn hệ thống, có chú thích màu. | M | Mọi câu trong bài đã gắn nhãn vai trò; người mù màu vẫn phân biệt được nhờ gạch chân/ký hiệu kèm màu. |
| BR-14 | Thẻ trợ từ/hư từ: chức năng, vị trí, cặp câu đối chiếu có/không có, từ Việt gần nghĩa, lỗi hay gặp, câu vần. | M | Bản MVP có tối thiểu 15 trợ từ: 的 得 地 了 过 着 吗 呢 吧 啊 把 被 就 才 都. |
| BR-15 | Từ điển tra nhanh: rê chuột/nhấn vào bất kỳ chữ nào trong bài để xem thẻ từ và nghe. | M | Hiện thẻ trong ≤ 300 ms; không rời khỏi bài đang học. |
| BR-16 | Hoạt hoạ thứ tự nét và bài tập viết theo nét bằng chuột. | S | Có cho tất cả chữ trong HSK 1–2. |
| BR-17 | Âm thanh giọng chuẩn (nam/nữ), phát được ở 0.75x / 1x / 1.25x, cắt theo cụm. | M | Mỗi câu có mốc thời gian từng cụm để tô sáng đồng bộ. |

### 4.3 Luyện phản xạ nghe

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu |
|---|---|---|---|
| BR-20 | Bài "Nghe – chọn hình": nghe cụm/câu, chọn 1 trong 4 hình, giới hạn thời gian (mặc định 5 giây, giảm dần khi trả lời đúng liên tục). | M | Thống kê thời gian phản hồi trung bình theo từng bài. |
| BR-21 | Bài "Hiểu xuôi": câu hiện dần từng cụm theo nhịp âm thanh, sau mỗi cụm chọn nghĩa của cụm đó (không chờ hết câu). | M | Không có nút "xem câu dịch" cho đến khi làm xong. |
| BR-22 | Bài "Xếp cụm": cho câu Việt, kéo các cụm Trung vào khung màu theo đúng trật tự. | M | Sai vị trí thì khung màu tương ứng rung và hiện gợi ý quy tắc. |
| BR-23 | Bài "Nghe chép": nghe và gõ pinyin hoặc chọn chữ. | S | Chấp nhận pinyin không dấu, đánh dấu riêng lỗi thanh điệu. |
| BR-24 | Chỉ số "Tốc độ phản xạ" (ms) trên trang tiến độ, so sánh theo tuần. | S | Biểu đồ đường 8 tuần gần nhất. |

### 4.4 Kiểm tra nói qua micro

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu |
|---|---|---|---|
| BR-30 | Xin quyền micro khi cần lần đầu, kèm giải thích ngắn; có kiểm tra micro (thanh mức âm). | M | Từ chối quyền thì hiện hướng dẫn bật lại và cho bỏ qua phần nói. |
| BR-31 | Ba dạng bài nói: đọc theo (từ/câu), nói đuổi (shadowing), trả lời câu hỏi ngắn theo hình. | M (2 dạng đầu), S (dạng 3) | Mỗi bài học có ít nhất 3 câu luyện nói. |
| BR-32 | Chấm điểm: điểm tổng 0–100, điểm từng chữ, đúng/sai thanh điệu, độ trôi chảy, độ đầy đủ. | M | Chữ sai được tô đỏ; nhấn vào chữ sai để nghe so sánh "chuẩn ↔ của bạn". |
| BR-33 | Phản hồi dễ hiểu bằng tiếng Việt: chỉ ra lỗi thanh điệu phổ biến (ví dụ thanh 3 đọc thành dấu hỏi quá ngắn), vẽ đường cao độ của người học chồng lên đường chuẩn. | S | Đường cao độ hiển thị trong ≤ 2 giây sau khi ghi âm. |
| BR-34 | Ghi âm tối đa 15 giây/lần; tự động dừng khi im lặng 1,5 giây. | M | Có nút ghi lại; lưu lần tốt nhất. |
| BR-35 | Quyền riêng tư giọng nói: mặc định không lưu file ghi âm sau khi chấm; người học có thể bật "lưu để xem tiến bộ" và xoá bất kỳ lúc nào. | M | Có trang quản lý bản ghi; xoá là xoá thật trên máy chủ. |

### 4.5 Ôn tập và tiến độ

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu |
|---|---|---|---|
| BR-40 | Ôn tập lặp lại ngắt quãng (SRS) cho từ, trợ từ và mẫu câu; hàng đợi ôn hằng ngày. | M | Từ trả lời sai quay lại trong cùng phiên; lịch ôn theo thuật toán FSRS hoặc SM-2. |
| BR-41 | Sổ lỗi: tự động gom câu/từ/thanh điệu người học hay sai. | S | Có nút "Ôn riêng lỗi của tôi". |
| BR-42 | Trang tiến độ: chuỗi ngày học, số từ đã thuộc, điểm nói trung bình, tốc độ phản xạ. | M | Tối đa 4 chỉ số trên một màn hình. |

### 4.6 Quản trị nội dung

| Mã | Yêu cầu | Ưu tiên | Tiêu chí nghiệm thu |
|---|---|---|---|
| BR-50 | Trình soạn bài: nhập câu, tự tách từ + sinh pinyin + âm Hán Việt; người soạn sửa lại, gắn vai trò cụm, gắn móc nhớ, tải âm thanh hoặc sinh bằng TTS. | M | Xem trước bài như người học trước khi xuất bản. |
| BR-51 | Dùng AI gợi ý nháp (gloss xuôi, câu ví dụ, câu vần, giải thích trợ từ); bắt buộc có người duyệt trước khi xuất bản. | S | Mỗi nội dung lưu trạng thái Nháp AI / Đã duyệt và người duyệt. |
| BR-52 | Nhập hàng loạt từ vựng qua CSV/Excel. | S | Báo lỗi theo dòng. |
| BR-53 | Ghi nguồn và giấy phép cho từng dữ liệu nhập từ bên ngoài. | M | Trang "Nguồn dữ liệu" công khai, tự sinh từ bảng nguồn. |

## 5. Nguồn tài liệu tiếng Trung

### 5.1 Khung chương trình

- **Chuẩn HSK 3.0** (*Chuẩn trình độ tiếng Trung trong giáo dục tiếng Trung quốc tế*, GF0025-2021): danh sách từ, chữ, điểm ngữ pháp theo cấp. Dùng làm khung chọn từ và ngữ pháp cho từng cấp độ.
- Giáo trình phổ biến ở Việt Nam (Giáo trình Hán ngữ, HSK Standard Course) chỉ dùng để **tham khảo trình tự**. Không sao chép bài khoá, hình ảnh, âm thanh vì có bản quyền.

### 5.2 Dữ liệu mở dùng được (kiểm tra lại giấy phép khi triển khai)

| Nguồn | Dùng cho | Giấy phép (tham khảo) |
|---|---|---|
| CC-CEDICT | Từ điển Trung – Anh, pinyin (làm nền rồi dịch/biên soạn nghĩa Việt) | CC BY-SA 4.0 – phải ghi nguồn và chia sẻ tương tự phần dữ liệu dẫn xuất |
| Unihan (Unicode) | Thông tin chữ, âm đọc, bộ thủ | Unicode License |
| Make Me a Hanzi / Hanzi Writer | Thứ tự nét, hoạt hoạ viết chữ | Dữ liệu Arphic Public License / LGPL; thư viện Hanzi Writer MIT |
| Tatoeba | Câu ví dụ song ngữ có sẵn (chọn lọc, biên tập lại) | CC BY 2.0 FR (một phần CC0) |
| Bảng âm Hán Việt (từ điển Hán Việt mở, Unihan kVietnamese) | Âm Hán Việt cho từng chữ | Kiểm tra từng nguồn |
| SUBTLEX-CH | Tần suất từ để sắp thứ tự dạy | Dùng cho nghiên cứu – hỏi điều khoản trước khi dùng thương mại |
| pinyin-pro (JS) / pypinyin (Python) | Tự sinh pinyin khi soạn bài | MIT |

### 5.3 Nội dung tự sản xuất (bắt buộc)

- Bài hội thoại, gloss xuôi, câu vần, câu chuyện bộ thủ, giải thích trợ từ: **đội nội dung tự viết** (có thể dùng AI làm nháp) và người biết tiếng Trung duyệt.
- Âm thanh: giai đoạn đầu dùng TTS giọng thần kinh zh-CN (Azure / Google Cloud); bài hội thoại trọng tâm nên thu giọng người bản ngữ.
- Hình minh hoạ: tự vẽ hoặc sinh bằng AI theo một phong cách thống nhất, lưu quyền sử dụng.

### 5.4 Dịch vụ chấm phát âm

| Phương án | Ưu điểm | Hạn chế |
|---|---|---|
| Azure Speech – Pronunciation Assessment (zh-CN) | Chấm điểm đến từng chữ/âm tiết, có độ chính xác, trôi chảy, đầy đủ | Trả phí theo giờ âm thanh; cần proxy qua máy chủ |
| iFlytek / dịch vụ chấm tiếng Trung khác | Chuyên tiếng Trung, chấm thanh điệu tốt | Tài liệu và thanh toán quốc tế cần kiểm tra |
| Web Speech API (miễn phí trên Chrome) | Không tốn phí, dùng làm dự phòng | Chỉ nhận dạng ra chữ, không chấm điểm; không chạy trên mọi trình duyệt |
| Tự phân tích cao độ (pitch) trên trình duyệt | Vẽ đường thanh điệu tức thì, không tốn phí | Chỉ bổ trợ, không thay chấm điểm |

> Đề xuất: Azure Pronunciation Assessment làm chính, kết hợp đường cao độ tự tính trên trình duyệt để phản hồi thanh điệu trực quan. Bọc dịch vụ chấm bằng một lớp giao diện chung để đổi nhà cung cấp mà không sửa giao diện.

## 6. Cách chia bài

### 6.1 Cấp độ

| Cấp | Tương đương | Số bài (ước tính) | Trọng tâm |
|---|---|---|---|
| 0 – Khởi động | Trước HSK 1 | 8 | Pinyin, 4 thanh + thanh nhẹ, biến điệu, 20 bộ thủ cơ bản, cách gõ pinyin |
| 1 – Sơ cấp 1 | HSK 1 | 20 | Câu đơn, khung câu cơ bản, 吗 呢 的, ~300 từ |
| 2 – Sơ cấp 2 | HSK 2 | 20 | Thời gian/nơi chốn trước động từ, 了 过 着, so sánh 比, ~300 từ mới |
| 3 – Sơ cấp 3 | HSK 3 | 25 | Bổ ngữ (得, kết quả, xu hướng), 把, 被, 就/才, ~500 từ mới |
| 4 – Trung cấp | HSK 4 | 25 | Câu phức, liên từ, nghe hội thoại dài |

Mỗi cấp chia thành **chủ đề đời sống** (chào hỏi, gia đình, mua sắm, ăn uống, đi lại, công việc, sức khoẻ…), mỗi chủ đề 4–5 bài, kết thúc bằng một bài kiểm tra chủ đề.

### 6.2 Cấu trúc một bài (15–20 phút, cố định cho mọi bài)

1. **Khởi động (1 phút):** nghe hội thoại mẫu một lần, không chữ, chỉ hình ảnh tình huống.
2. **Từ mới (4 phút):** 6–10 từ; mỗi từ: nghe → nhìn chữ + Hán Việt + móc nhớ → chọn hình đúng.
3. **Khung câu (3 phút):** 1–2 mẫu câu, hiển thị khung màu, thay từ vào ô để tạo câu mới.
4. **Trợ từ trong ngữ cảnh (2 phút):** 1 trợ từ trọng tâm, cặp câu đối chiếu, câu vần.
5. **Luyện phản xạ (4 phút):** Nghe – chọn hình, Hiểu xuôi, Xếp cụm (trộn các dạng BR-20 → BR-22).
6. **Nói (3 phút):** đọc theo 3 câu, nói đuổi hội thoại ở tốc độ 0.75x rồi 1x, chấm điểm.

Kết bài: màn hình tổng kết gồm điểm, số từ mới đã thêm vào hàng ôn, 1 lỗi cần chú ý nhất.

### 6.3 Quy tắc biên soạn

- Mỗi bài không quá 10 từ mới và 1 trợ từ trọng tâm mới.
- Mọi câu trong bài chỉ dùng từ đã học + từ mới của bài (tối đa 5% từ lạ, phải có chú thích).
- Mọi câu đều có gloss xuôi và gắn vai trò cụm.
- Mỗi từ mới xuất hiện ít nhất 3 lần trong bài ở các dạng bài khác nhau.

## 7. Luồng hoạt động

### 7.1 Người học mới

1. Vào trang chủ → xem 1 đoạn giới thiệu 30 giây → "Bắt đầu".
2. Đăng ký → chọn mục tiêu ngày → kiểm tra xếp lớp (hoặc "Tôi mới bắt đầu").
3. Kiểm tra micro (có thể bỏ qua).
4. Vào bài học đầu tiên được gợi ý.

### 7.2 Mỗi ngày

1. Trang chủ chỉ có 1 nút chính: **"Học tiếp"** (thứ tự: ôn tập đến hạn → bài mới tiếp theo).
2. Ôn tập SRS (tối đa 5 phút, phần còn lại dời sang hôm sau).
3. Bài mới theo cấu trúc 6 bước.
4. Tổng kết → cập nhật chuỗi ngày, tiến độ.

### 7.3 Một lượt kiểm tra nói

1. Hiện câu (chữ + pinyin tô màu thanh điệu) → nút nghe mẫu.
2. Nhấn giữ phím Space hoặc nút micro để ghi; thả ra hoặc im lặng 1,5 giây thì dừng.
3. Gửi âm thanh lên máy chủ → máy chủ gọi dịch vụ chấm → trả kết quả.
4. Hiển thị điểm tổng, chữ sai tô đỏ, đường cao độ so với chuẩn, 1 lời khuyên ngắn tiếng Việt.
5. Cho "Thử lại" (tối đa 3 lần tính điểm) hoặc "Tiếp tục".
6. Lỗi mạng/dịch vụ: lưu tạm, cho tiếp tục bài và chấm lại sau; không chặn người học.

### 7.4 Quản trị nội dung

Soạn bài → hệ thống tự sinh pinyin/Hán Việt/gợi ý AI → người soạn sửa, gắn vai trò cụm, móc nhớ → sinh/tải âm thanh, căn mốc cụm → xem trước → gửi duyệt → người duyệt xuất bản.

## 8. Nguyên tắc giao diện

- **Một màn hình – một việc.** Không đặt quá 3 khối nội dung trên một màn hình học.
- **Điều hướng tối thiểu:** thanh trên chỉ có Học · Ôn tập · Tiến độ · Tài khoản.
- **Nút lớn, chữ lớn:** chữ Hán tối thiểu 48px ở thẻ từ, 28px trong câu; pinyin 16px.
- **Màu có ý nghĩa, không trang trí:** chỉ dùng màu cho thanh điệu và vai trò cụm; nền sáng trung tính, nhiều khoảng trắng.
- **Bàn phím:** Space = nghe lại / giữ để ghi âm; 1–4 = chọn đáp án; Enter = tiếp; Alt+1/2/3 = bật tắt tầng chữ.
- **Phản hồi tức thì:** đúng/sai hiện ngay dưới câu trả lời, có âm thanh nhẹ (tắt được).
- **Không làm người học sợ:** không đếm "mạng sống", không phạt; sai thì giải thích và cho làm lại.
- **Tiếp cận:** độ tương phản đạt WCAG AA; màu luôn đi kèm ký hiệu (số thanh điệu, gạch chân) cho người mù màu.

## 9. Yêu cầu phi chức năng

| Mục | Yêu cầu |
|---|---|
| Hiệu năng | Trang học tải ≤ 2 giây trên mạng 4G; âm thanh câu phát ≤ 300 ms sau khi nhấn (tải trước âm thanh của bài). |
| Chấm nói | Có kết quả ≤ 3 giây sau khi dừng ghi âm (câu ≤ 15 âm tiết). |
| Bảo mật | HTTPS; khoá API dịch vụ giọng nói chỉ nằm ở máy chủ; giới hạn số lần chấm/người/ngày để kiểm soát chi phí. |
| Dữ liệu cá nhân | Tuân thủ Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân: xin đồng ý khi xử lý giọng nói, cho xuất và xoá dữ liệu. |
| Trình duyệt | Chrome, Edge, Firefox, Safari 2 phiên bản mới nhất; độ rộng tối thiểu 360px vẫn dùng được. |
| Đo lường | Ghi sự kiện: hoàn thành bài, thời gian phản xạ, điểm nói, tỉ lệ bỏ bài theo bước. |

## 10. Mô hình dữ liệu chính (phác thảo)

| Thực thể | Trường chính |
|---|---|
| Level | id, tên, thứ tự, mô tả |
| Topic | id, level_id, tên, thứ tự, hình đại diện |
| Lesson | id, topic_id, thứ tự, tiêu đề, trạng thái (nháp/duyệt/xuất bản) |
| Word | id, hanzi, traditional, pinyin, han_viet, nghĩa_vi, loại_từ, hsk_level, audio_url, image_url |
| Mnemonic | id, word_id hoặc particle_id, loại (hình/bộ thủ/câu vần/Hán Việt), nội dung, trạng thái duyệt |
| Particle | id, hanzi, chức năng, vị trí, tương đương_vi, lỗi_hay_gặp, câu_vần |
| Sentence | id, lesson_id, hanzi, pinyin, nghĩa_tự_nhiên, audio_url, chunks[] |
| Chunk | sentence_id, thứ tự, text, pinyin, gloss_xuôi, vai_trò (S/T/P/ADV/V/C/O), audio_start_ms, audio_end_ms |
| Exercise | id, lesson_id, loại (chọn hình/hiểu xuôi/xếp cụm/nghe chép/nói), dữ liệu JSON |
| UserProgress | user_id, lesson_id, điểm, hoàn thành_lúc |
| ReviewCard | user_id, item_type, item_id, hạn_ôn, tham số SRS |
| SpeechAttempt | user_id, sentence_id, điểm tổng, điểm từng chữ JSON, audio_url (rỗng nếu không lưu), tạo_lúc |
| Source | id, tên, giấy phép, đường dẫn, phạm vi dùng |

## 11. Lộ trình đề xuất

| Giai đoạn | Thời gian (ước tính) | Nội dung |
|---|---|---|
| MVP | 8–10 tuần | Tài khoản, Cấp 0 + 10 bài Cấp 1, 6 bước bài học, gloss xuôi, khung màu, 15 thẻ trợ từ, nghe – chọn hình, xếp cụm, đọc theo có chấm điểm, SRS cơ bản, trình soạn bài |
| Giai đoạn 2 | 6–8 tuần | Hoàn thiện Cấp 1–2, nói đuổi, đường cao độ, sổ lỗi, chỉ số tốc độ phản xạ, viết chữ theo nét, AI gợi ý nháp nội dung |
| Giai đoạn 3 | Theo nhu cầu | Cấp 3–4, trang giáo viên, trả lời câu hỏi bằng giọng nói, thanh toán |

## 12. Prompt xây dựng web

### 12.1 Prompt tổng (giao cho công cụ AI sinh mã hoặc đội phát triển)

```text
Bạn là kỹ sư full-stack. Hãy xây dựng web app "học tiếng Trung cho người Việt" theo đặc tả sau.

MỤC TIÊU SẢN PHẨM
- Giúp người Việt (HSK 0–4) nghe hiểu tiếng Trung nhanh, không dịch ngược trong đầu.
- Cách giải quyết: dạy theo CỤM và KHUNG CÂU theo trật tự tiếng Trung; mỗi câu có 3 tầng
  (chữ Hán + pinyin / gloss xuôi theo cụm / câu Việt tự nhiên); luyện phản xạ có giới hạn thời gian;
  thẻ trợ từ với cặp câu đối chiếu; móc nhớ (âm Hán Việt, bộ thủ, hình, câu vần); kiểm tra nói qua micro.

CÔNG NGHỆ
- Frontend: React 18 + TypeScript + Vite, React Router, TanStack Query, CSS Modules hoặc Tailwind.
  Thư viện: hanzi-writer (thứ tự nét), pinyin-pro (sinh pinyin ở trình soạn).
- Backend: Node.js + NestJS + PostgreSQL (Prisma). Lưu âm thanh trên S3-compatible storage.
- Chấm phát âm: module SpeechScoringProvider (interface) với bản cài đặt AzurePronunciationProvider
  (zh-CN, granularity = Phoneme, trả điểm Accuracy/Fluency/Completeness và điểm từng chữ).
  Khoá API chỉ ở backend. Bản dự phòng: WebSpeechFallback chỉ nhận dạng chữ, không chấm điểm.
- Phân tích cao độ trên trình duyệt (Web Audio API, thuật toán YIN hoặc autocorrelation) để vẽ
  đường thanh điệu của người học chồng lên đường chuẩn.
- SRS: thuật toán FSRS (thư viện ts-fsrs).

GIAO DIỆN (bắt buộc)
- Tiếng Việt, tối giản, mỗi màn hình một việc, tối đa 3 khối nội dung. Thanh điều hướng: Học · Ôn tập · Tiến độ · Tài khoản.
- Trang chủ có một nút chính "Học tiếp".
- Màu thanh điệu cố định: T1 đỏ, T2 cam, T3 xanh lá, T4 xanh dương, thanh nhẹ xám; luôn kèm số thanh.
- Màu vai trò cụm cố định: Chủ ngữ, Thời gian, Nơi chốn, Phó từ, Động từ, Bổ ngữ, Tân ngữ
  (chọn bảng màu dịu, đạt tương phản WCAG AA, kèm gạch chân kiểu khác nhau cho người mù màu).
- Chữ Hán ≥ 48px trên thẻ từ, ≥ 28px trong câu. Phím tắt: Space nghe lại / giữ để ghi âm,
  1–4 chọn đáp án, Enter tiếp tục, Alt+1/2/3 bật tắt tầng chữ.
- Không có cơ chế phạt; sai thì giải thích ngắn và cho làm lại.

CHỨC NĂNG (theo mã yêu cầu nghiệp vụ)
1. Tài khoản email/Google, kiểm tra xếp lớp 5 phút, mục tiêu học mỗi ngày (BR-01..03).
2. Cấu trúc Level → Topic → Lesson; mỗi Lesson đúng 6 bước: Khởi động, Từ mới, Khung câu,
   Trợ từ trong ngữ cảnh, Luyện phản xạ, Nói. Mở khoá bài khi bài trước ≥ 70% (BR-10).
3. Thẻ từ đầy đủ: hanzi, pinyin, Hán Việt, nghĩa Việt, loại từ, audio, móc nhớ, 2 câu ví dụ (BR-11).
4. Component <Sentence> hiển thị 3 tầng, tô màu theo vai trò từng Chunk, tô sáng Chunk đang phát
   theo audio_start_ms/audio_end_ms, rê chuột vào chữ để hiện thẻ từ trong ≤ 300 ms (BR-12, 13, 15, 17).
5. Thẻ trợ từ: chức năng, vị trí, cặp câu có/không có, tương đương tiếng Việt, lỗi hay gặp, câu vần (BR-14).
6. Bài tập: Nghe–chọn hình có đếm ngược (5s, giảm dần), Hiểu xuôi (câu hiện từng cụm, chọn nghĩa cụm),
   Xếp cụm vào khung màu (kéo thả + bàn phím), Nghe chép (BR-20..23).
7. Kiểm tra nói: xin quyền micro có giải thích, thanh mức âm, ghi tối đa 15s, tự dừng khi im 1,5s;
   hiển thị điểm tổng, chữ sai tô đỏ, nghe so sánh chuẩn ↔ của bạn, đường cao độ, 1 lời khuyên tiếng Việt;
   mặc định không lưu file ghi âm sau khi chấm (BR-30..35).
8. Ôn tập SRS hằng ngày tối đa 5 phút, sổ lỗi, trang tiến độ tối đa 4 chỉ số (BR-40..42).
9. Trang quản trị: soạn bài, tự tách từ + sinh pinyin + Hán Việt, gắn vai trò cụm, căn mốc audio,
   sinh TTS, xem trước, quy trình Nháp → Duyệt → Xuất bản, nhập CSV, bảng nguồn & giấy phép (BR-50..53).

DỮ LIỆU
- Dùng mô hình: Level, Topic, Lesson, Word, Mnemonic, Particle, Sentence, Chunk, Exercise,
  UserProgress, ReviewCard, SpeechAttempt, Source (trường như mục 10 của đặc tả).
- Tạo seed: Cấp 0 (pinyin & thanh điệu) và 3 bài Cấp 1 hoàn chỉnh, 5 thẻ trợ từ (的 了 吗 呢 吧).

PHI CHỨC NĂNG
- Trang học tải ≤ 2s, tải trước toàn bộ audio của bài; kết quả chấm nói ≤ 3s.
- Giới hạn lượt chấm/người/ngày (cấu hình được). Ghi log sự kiện học tập.
- Xin đồng ý xử lý giọng nói; trang tự xoá/xuất dữ liệu cá nhân.

CÁCH LÀM
- Làm theo thứ tự: (1) khung dự án + schema + seed, (2) component Sentence và thẻ từ,
  (3) luồng bài học 6 bước, (4) bài tập phản xạ, (5) kiểm tra nói, (6) SRS + tiến độ, (7) trang quản trị.
- Sau mỗi bước: viết test cho logic chính (chấm đáp án, SRS, tách cụm), chạy thử và mô tả cách kiểm tra.
- Không sao chép nội dung giáo trình có bản quyền; dữ liệu mở phải ghi nguồn vào bảng Source.
```

### 12.2 Prompt sinh nội dung một bài học (dùng ở trình soạn bài, người duyệt kiểm tra lại)

```text
Bạn là giáo viên tiếng Trung dạy người Việt. Soạn một bài học theo JSON schema bên dưới.

ĐẦU VÀO
- Cấp độ: {level} (tương đương HSK {hsk})
- Chủ đề: {topic}
- Từ đã học (chỉ được dùng các từ này + từ mới): {known_words}
- Mẫu câu trọng tâm: {pattern}
- Trợ từ trọng tâm: {particle}

YÊU CẦU
- 6–10 từ mới đúng cấp độ HSK. Mỗi từ: hanzi, pinyin có dấu, âm Hán Việt từng chữ, nghĩa Việt,
  loại từ, 1 móc nhớ (ưu tiên: Hán Việt nếu nghĩa gần; nếu không thì bộ thủ kể chuyện hoặc hình ảnh),
  2 câu ví dụ.
- Một hội thoại 6–8 lượt, tự nhiên, đúng tình huống đời thường.
- Mỗi câu tách thành cụm; mỗi cụm có: text, pinyin, gloss_xuoi (nghĩa tiếng Việt GIỮ trật tự tiếng Trung),
  vai_tro (S|T|P|ADV|V|C|O). Kèm cau_viet_tu_nhien.
- Thẻ trợ từ: chức năng, vị trí, 2 cặp câu có/không có trợ từ và khác biệt nghĩa, từ Việt gần nghĩa
  (ghi rõ chỗ KHÔNG tương đương), 2 lỗi người Việt hay mắc, 1 câu vần tiếng Việt dễ nhớ (tự sáng tác).
- 4 bài Nghe–chọn hình (mô tả hình cần vẽ), 3 bài Hiểu xuôi, 3 bài Xếp cụm, 3 câu luyện nói.

RÀNG BUỘC
- Không dùng từ ngoài danh sách cho phép, trừ tối đa 1 từ có chú thích.
- Không chép bài khoá từ giáo trình có sẵn.
- Nếu không chắc âm Hán Việt hoặc nghĩa, ghi "can_kiem_tra": true thay vì đoán.

ĐẦU RA: chỉ JSON hợp lệ theo schema {lesson_schema}.
```

### 12.3 Prompt tạo móc nhớ cho một từ

```text
Tạo 3 phương án móc nhớ cho từ {hanzi} ({pinyin}, Hán Việt: {han_viet}, nghĩa: {nghia}) dành cho người Việt.
1. Liên tưởng Hán Việt: chỉ dùng nếu nghĩa Hán Việt thật sự gần nghĩa hiện đại; nếu không, ghi "không phù hợp".
2. Câu chuyện bộ thủ: phân tích đúng các bộ phận của chữ (không bịa thành phần), kể thành 1 câu ≤ 20 chữ.
3. Câu vần hoặc hình ảnh: 1 câu vần lục bát/ 4 chữ hoặc 1 mô tả hình minh hoạ đơn giản (để hoạ sĩ vẽ).
Đánh dấu phương án bạn đề xuất dùng chính. Trả về JSON {"han_viet":..., "bo_thu":..., "van_hoac_hinh":..., "de_xuat":...}.
```

### 12.4 Prompt sinh lời khuyên phát âm từ kết quả chấm

```text
Dưới đây là kết quả chấm phát âm của một người Việt khi đọc câu {hanzi} ({pinyin}):
{ket_qua_json} (điểm từng chữ, thanh điệu nhận được so với thanh điệu chuẩn, độ trôi chảy).
Viết đúng 1 lời khuyên tiếng Việt ≤ 30 chữ, tập trung vào lỗi ảnh hưởng nhiều nhất.
Nếu lỗi là thanh điệu, so sánh với dấu tiếng Việt gần nhất và nói rõ khác ở đâu.
Giọng khích lệ, không dùng thuật ngữ ngữ âm học.
```

## 13. Câu hỏi cần khách xác nhận

1. Người học mục tiêu chủ yếu là người đi làm, sinh viên hay thi HSK? (ảnh hưởng chủ đề và thứ tự bài)
2. Dạy chữ giản thể hay cần cả phồn thể (người học Đài Loan/Hồng Kông)?
3. Ngân sách hằng tháng cho dịch vụ chấm giọng nói và TTS là bao nhiêu? Có chấp nhận giới hạn lượt chấm cho tài khoản miễn phí?
4. Có đội/người biết tiếng Trung để duyệt nội dung không, hay cần thuê ngoài?
5. Có thu giọng người bản ngữ cho hội thoại không, hay dùng TTS toàn bộ ở giai đoạn đầu?
6. Có thu phí không (gói tháng, mua khoá)? Nếu có, cần đưa thanh toán vào giai đoạn nào?
7. Phong cách hình minh hoạ mong muốn (phẳng, vẽ tay, ảnh thật)?
