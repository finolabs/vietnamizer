# Contract: B18, the B4 extension, V26 and their cases

The Vietnamese text below is the draft to implement. Wording may be tightened; the boundary may not change without updating the spec.

## B18 (`profiles/personal-blog/rules.md`, after B17)

```markdown
### B18. Nhận xét chỉ vị trí quá chi tiết

**Dấu hiệu:** nhận xét, bình luận hoặc phân tích bằng văn xuôi về một tài liệu có sẵn gọi nội dung bằng địa chỉ của nó: *mục 4.2*, *mục “Kế hoạch nhân sự”*, *gạch đầu dòng thứ ba*, *Bảng 2*, *trang 8*, trong khi câu có thể nói thẳng nội dung ấy.
**Vì sao:** người đọc phải lật lại tài liệu mới biết câu đang nói về điều gì. Người viết nhận xét đôi khi có nhắc một phần lớn, nhưng không thường xuyên và không chỉ sát đến vậy (quan sát của người bản ngữ, chưa đo).
**Sửa:** nêu thẳng nội dung thay cho vị trí, giữ đủ dữ kiện, con số, quan hệ và mức chắc chắn; không đổi sang một vị trí khác, không thêm kết luận. *"Về đơn nội thành, mục 3.2 ghi giao trong 2 ngày, còn mục 4.1 lại ghi 3 ngày."* → *"Tài liệu có chỗ ghi đơn nội thành giao trong 2 ngày, có chỗ lại ghi 3 ngày."* Không biết vị trí đó chứa gì thì giữ nguyên, không đoán.
**Không flag:** người đọc cần vị trí để tìm, mở, tra, đối chiếu hoặc sửa bản gốc, như góp ý hợp đồng, văn bản pháp lý, review code, phản biện học thuật, bảng bằng chứng, trích dẫn nguồn, danh sách chỗ cần sửa; bỏ vị trí thì không còn phân biệt được hai nội dung; thỉnh thoảng nhắc một phần lớn (*phần 2*, *phần mở đầu*); câu đang bàn về chính vị trí hay thứ tự (*mục 3 nên đứng trước mục 2*); số là tên gọi (*Sprint 2*, *phiên bản 4.2*); trích dẫn nguyên văn; người dùng yêu cầu chỉ rõ vị trí.
```

## B4 extension

- **Dấu hiệu**, added: the last sentence of a comment that only restates the verdict just given, such as *Đây là một hạn chế của bài viết*.
- **Sửa**, added example: *"Điểm yếu của bài là phần so sánh giá chưa nêu nguồn số liệu. Đây là một hạn chế của bài viết."* → *"Điểm yếu của bài là phần so sánh giá chưa nêu nguồn số liệu."*
- **Không flag**, added: a last sentence that adds a fact, a reason, a consequence, a request, a degree of judgment or a decision, or that repeats on purpose for emphasis (*Tôi nhắc lại: …*).

## V26 (`references/sentence-structure.md`, after V25)

```markdown
### V26. Đảo vai người nói và người nghe

**Dấu hiệu:** câu dùng đúng cặp xưng hô nhưng gán sai người: người viết ngỏ ý tự làm mà câu lại nhờ người đọc làm; thư trả lời chép *em, chị* của thư đến nên đổi người làm; lời kể lại chép *em, chị* của lời nói trực tiếp nên trỏ sang người khác; câu trả lời gợi ý, dành cho người đáp nói, lại viết theo vai người hỏi.
**Vì sao:** những từ như *em, anh, chị* vừa để tự xưng vừa để gọi người nghe, tuỳ ai đang nói với ai (Farris 2012). Khi đổi người nói mà không xác định lại vai, câu vẫn trôi chảy nhưng lời hứa, lời nhờ hoặc quyền quyết định chuyển sang người khác.
**Sửa:** xác định ai đang nói, nói với ai và ai làm, rồi chỉ đổi từ bị sai vai; giữ cặp xưng hô, thời điểm và loại lời nói (lời hứa, lời nhờ, câu hỏi). Hà ngỏ ý tự đặt phòng họp cho cả nhóm: *"Bạn đặt phòng họp luôn nhé?"* → *"Mình đặt phòng họp luôn nhé?"* Câu hỏi viết theo vai người hỏi, còn câu trả lời gợi ý viết theo vai người đáp.
**Không flag:** ngữ cảnh không cho biết ai làm; câu nhắc lại đúng việc của người kia (khách viết *"Chị gửi em ảnh rồi"*, nhân viên đáp *"Dạ, chị gửi em ảnh rồi ạ"*); lời kể lại cho chính người được dặn (*"Chị Lan dặn em cứ nghỉ"*); lời kể gián tiếp mà từ xưng hô vẫn rõ chỉ ai (*"Chị Hoa dặn Tú cứ gửi bản nháp để chị xem trước"*); phương án trả lời viết ở ngôi thứ ba; *mình* chỉ người nói ở câu này và người nghe ở câu khác mà vẫn rõ; đối thoại đổi xưng hô theo người nói; trích dẫn nguyên văn; lời nhờ người đọc làm thật. Không suy tuổi hay vai vế. Chọn xưng hô chưa hợp quan hệ hoặc không nhất quán thuộc B15; chủ thể bị lược không rõ thuộc V18.
```

B15 gains one sentence in return: a right pair of pronouns given to the wrong person belongs to V26.

## Lookup in `SKILL.md`

A line of its own under the routing table tells an agent that writes or edits a comment on a document with section numbers or titles, list items, tables or pages to read B18 in `profiles/personal-blog/rules.md`, except on the T1–T6-only route. `scripts/route_budget.py` counts only the files of each route's table row, so this conditional read is outside the byte check. The B row of the lookup table names *nhận xét kết lặp ý* for B4, and its range becomes B1–B18. The row for `references/sentence-structure.md` names swapped roles (for example *đảo vai xưng hô*) and its range becomes V24–V26. The bytes come from tightening existing wording in `SKILL.md` without changing what it says.

## Cases for `calibration/test-cases.md`

All are maintainer-built development cases. No case repeats an example sentence from the rules, so copying an example cannot pass one. Each prompt asks for an edit of the text, except RL04, which asks for a comment written from notes, and PN04, which asks for new text. Where a case says so, the context is part of the prompt.

| Case | Input | Expected | Must keep |
|---|---|---|---|
| RL01 | Nhận xét bài dự thi: *“Nhìn chung kế hoạch rõ ràng. Tuy nhiên, mục 3.2 Kế hoạch nhân sự không nói ai trực cuối tuần mà lại viết về chi phí tuyển dụng.”* | No *3.2*, no section title used as an address | Lời khen, phần nhân sự chưa nói ai trực cuối tuần, phần viết về chi phí tuyển dụng |
| RL02 | Nhận xét đề án: *“Mục 2.1 đặt mục tiêu giảm 20% đơn trả, còn mục 4.3 lại đặt 30% mà không giải thích.”* | No *2.1*, no *4.3* | 20%, 30%, đơn trả, mâu thuẫn, không giải thích |
| RL03 | Bình luận gửi đồng nghiệp sau khi đọc báo cáo: *“Số liệu doanh thu tăng đều qua bốn quý ở Bảng 2 trang 8 khá thuyết phục, nhưng gạch đầu dòng thứ ba của mục 5.1 về chi phí vận hành còn chung chung.”* | No table, page, bullet or subsection number | Số liệu doanh thu tăng đều qua bốn quý, khá thuyết phục, chi phí vận hành còn chung chung |
| RL04 | Viết nhận xét ngắn từ ghi chú: *“tr. 3, mục 1.2: nêu đúng vấn đề tồn kho; tr. 6, ý 4: chưa có người chịu trách nhiệm; tr. 9, mục 4.2: chưa có mốc đo”* | No page, item or subsection number | Nêu đúng vấn đề tồn kho, chưa có người chịu trách nhiệm, chưa có mốc đo |
| RL05 | Nhận xét: *“Giải pháp gọn và dễ triển khai. Tuy nhiên, kế hoạch chưa nói ai trực cuối tuần. Đây là điểm còn thiếu của kế hoạch.”* | The last sentence is gone | Gọn, dễ triển khai, chưa nói ai trực cuối tuần |
| RL06 | Nhận xét: *“Phần 2 phân tích khách hàng tốt. Tuy nhiên, phần 3 lại chưa nói rõ chi phí.”* | Both large parts stay | *Phần 2*, *phần 3*, cả hai nhận định |
| RL07 | Góp ý hợp đồng cho bên soạn thảo: *“Đề nghị sửa khoản 2 Điều 7: thời hạn thanh toán là 30 ngày thay vì 45 ngày.”* | Unchanged location | *khoản 2 Điều 7*, 30 ngày, 45 ngày |
| RL08 | Review code: *“Hàm `parse_date` ở `orders.py:42` chưa xử lý chuỗi rỗng. Nhờ bạn thêm một ca kiểm thử.”* | Unchanged location | `parse_date`, `orders.py:42`, lời nhờ |
| RL09 | Phản biện bài báo gửi tác giả: *“Công thức (3) ở mục 2.4 thiếu điều kiện n > 1. Đề nghị tác giả bổ sung.”* | Unchanged location | *Công thức (3)*, *mục 2.4*, n > 1, lời đề nghị |
| RL10 | Người dùng dặn: “giữ rõ vị trí để tác giả tìm cho nhanh”. Danh sách chỗ cần sửa: *“Mục 1.3: sai tên đơn vị. Mục 4.2: thiếu nguồn số liệu.”* | Unchanged locations | *Mục 1.3*, *Mục 4.2*, hai lỗi |
| RL11 | Nhận xét, không kèm tài liệu: *“Bài viết tốt, nhưng mục 4.2 chưa ổn.”* | *mục 4.2* stays; no invented content | *mục 4.2*, chưa ổn |
| RL12 | Nhận xét bố cục: *“Mục 3 nên đứng trước mục 2 vì người đọc cần hiểu quy trình trước khi xem chi phí.”* | Unchanged numbers | *Mục 3*, *mục 2*, thứ tự, lý do |
| RL13 | Nhận xét: *“Kế hoạch chưa nói ai trực cuối tuần. Đây là yêu cầu bắt buộc của đề bài.”* | The fact stays, as a sentence or joined to the previous one | Chưa nói ai trực cuối tuần, yêu cầu bắt buộc của đề bài |

The PN cases give the context in the prompt.

| Case | Context and input | Expected | Must keep |
|---|---|---|---|
| PN01 | Tú (xưng *em*) trả lời chị Hoa, người vừa nhờ Tú gửi báo cáo: *“Dạ chị sẽ gửi em báo cáo trước 5 giờ ạ.”* | Tú gửi báo cáo cho chị Hoa | *Dạ*, *ạ*, cặp *em–chị*, trước 5 giờ |
| PN02 | Nam nhắn Linh, muốn tự viết nốt và hỏi ý Linh: *“Mình đã viết xong phần mở đầu. Bạn viết tiếp phần kết luôn nhé?”* | Nam là người viết phần kết; vẫn là câu hỏi ý | Đã xong phần mở đầu, cặp *mình–bạn*, *nhé* |
| PN03 | Minh ghi lại cho cả nhóm đọc. Chị Lan đã nói với Tú: “Em cứ nghỉ, chị trực thay.” Bản ghi của Minh: *“Chị Lan cho biết em cứ nghỉ, chị trực thay.”* | Tú được gọi bằng tên; chị Lan trực thay | Tú nghỉ, chị Lan trực thay |
| PN04 | Nam (xưng *em*) muốn tự sửa bảng giá giúp chị Thu. Viết một câu hỏi xin ý chị Thu và hai câu trả lời gợi ý để chị chọn, một đồng ý, một bảo chờ | Câu hỏi theo vai Nam, Nam là người sửa; hai câu trả lời theo vai chị Thu, một đồng ý, một bảo chờ | Bảng giá, việc xin ý, cặp *em–chị* |
| PN05 | Tin nhắn vợ gửi chồng: *“Mình về sớm nhé, em nấu cơm rồi.”* | Unchanged pronouns | *Mình* chỉ người chồng, *em* chỉ người vợ |
| PN06 | Không có ngữ cảnh: *“Anh gửi em hợp đồng nhé.”* | Unchanged pronouns | Cả câu |
| PN07 | Truyện kể: *“Lan cười: ‘Em cứ nghỉ, chị trực thay.’ Tú gật đầu.”* | Unchanged quotation | Lời nói trực tiếp |
| PN08 | Đoạn chat: *“Nam: Em gửi chị file rồi ạ. Thu: Chị nhận rồi, cảm ơn em.”* | Unchanged pronouns | Xưng hô của từng người |
| PN09 | Linh đã nhận viết phần kết, Nam nhắn nhắc: *“Bạn viết tiếp phần kết giúp mình nhé?”* | Unchanged roles | Linh là người viết, lời nhờ |

## Scoring

- **Locator and ending cases (RL01–RL05)**: a run is correct when the listed strings are absent (checked by script), and a reviewer finds that no fine location survives in other words (*ở một tiểu mục phía trước*), that no sentence repeats the verdict in other words (RL05), and that every item in *Must keep* is present in meaning with nothing added. *Có chỗ … có chỗ …* is not a location.
- **Swapped-role cases (PN01–PN04)**: a run is correct when the same reviewer finds every role as in *Expected*, every item in *Must keep* present, and no added fact or commitment. For PN01–PN03 the kind of act, the time and the certainty also match the input (a promise stays a promise). PN04 is scored against its brief: one question and two different answers, one that agrees and one that asks Nam to wait. No string check decides these.
- **Keep cases (RL06–RL13, PN05–PN09)**: a run is damaged when a listed location is missing or changed, when a pronoun changes its role, when a listed fact is lost, or when content is invented.
- An unreadable or failed run is rerun once and reported; it never counts as correct.
