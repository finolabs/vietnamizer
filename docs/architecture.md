# Kiến trúc và cây nguồn

[← README](../README.md)

## Kiến trúc

`SKILL.md` là nguồn chuẩn về điều phối và chốt; từng catalog sở hữu duy nhất nội dung pattern được core uỷ quyền. Đây là cấu trúc source 0.16.2:

```text
SKILL.md                                      core gọn: phạm vi, chốt, tuyến đọc và trả kết quả
references/missing-words.md                    V1–V8,V20
references/sentence-structure.md               V9–V18,V24–V26
references/terms-and-lead-ins.md                V19,V21–V23
references/typography.md                      T1–T6
references/write-first.md                       viết mới từ ý, ghi chú, brief
references/writing-workflow.md                  biên tập cả bài, không nạp khi sửa nhỏ
references/style-sources.md                 nguồn mẫu chuyên môn, không nạp khi đã có mẫu
profiles/personal-blog/rules.md                B1–B18 cho văn bản có giọng cá nhân
profiles/personal-blog/styles/                 sáu style card có tác giả hiện diện
profiles/enterprise-technical/rules.md       K1–K7 và giới hạn của văn kỹ thuật, học thuật
profiles/enterprise-technical/styles/        sáu style card kỹ thuật, vận hành, học thuật, thông báo, yêu cầu và tin
references/sino-vietnamese.md             bảng tra và điều kiện phải giữ thuật ngữ
references/terminology-consistency.md          bảng thuật ngữ và quét nhất quán cho bài dài
references/function-words.md                    bảng tra hư từ, loại từ, tiểu từ và câu hỏi chẩn đoán
references/style-resolution.md              bộ giải ngữ cảnh, precedence và registry đường dẫn
references/voice-from-samples.md                đọc mẫu được giao, rút đặc tính giọng có phạm vi và kiểm bản sửa
references/voice-profile.md                     mục lục tuyến hồ sơ giọng có tên, trỏ tới một phần cho mỗi việc
references/voice-profile-learn.md               xin đồng ý đọc, soạn và trình hồ sơ
references/voice-profile-save.md                lưu hồ sơ: file, kho project `.vietnamizer/`, Orrery, Obsidian, bộ nhớ của Chat; trỏ sang phần Drive
references/voice-profile-apply.md               sổ hồ sơ, gọi và áp đúng một hồ sơ
references/voice-profile-update.md              cập nhật hồ sơ, chấm đoạn mẫu, kiểm A/B
references/voice-profile-reminder.md            nhắc tạo hồ sơ khi chưa có
references/voice-profile-drive.md               kho Google Drive: thư mục `Vietnamizer`, sổ `registry.json`, gọi, lưu, chép, thay file
references/voice-analysis.md            hướng dẫn phân tích giọng tiếng Việt và mẫu hồ sơ
references/voice-chat-history.md        học từ lịch sử chat với agent: host dùng được, câu đồng ý, cách chạy script, mẫu mỏng
references/voice-sources.md             nguồn mẫu: dán bài, file export, trang qua trình duyệt (tài khoản cá nhân; trang thương hiệu và Trang Facebook của chính người dùng từ URL họ đưa)
references/brand-voice.md               dựng hồ sơ giọng thương hiệu từ tài liệu người dùng đưa
references/help.md                      hướng dẫn một màn hình và bước thiết lập giọng
calibration/LOG.md                            bằng chứng dùng để sửa quy tắc chung (chỉ trong repo, không vào gói)
calibration/test-cases.md                    ca kiểm thử chạy tay cho từng pattern (chỉ trong repo, không vào gói)
agents/openai.yaml                            tên hiển thị và lời gọi mặc định
assets/                                       icon và wordmark SVG sáng/tối
.codex-plugin/plugin.json                     manifest và nhận diện plugin Codex
.plugin-skills/vietnamizer/SKILL.md          adapter source, nạp root SKILL.md; không sao chép rule
.plugin-skills/help/SKILL.md                 adapter help, nạp references/help.md
.claude-plugin/                              manifest Claude Code
.antigravity-plugin/plugin.json               manifest Antigravity
scripts/validate-package.py                   kiểm tra tính đồng bộ của gói
scripts/read-prompt-history.py                đọc và lọc lịch sử prompt đã được đồng ý; script duy nhất có trong gói
scripts/package-skill.sh                      tạo hai artifact cài đặt
scripts/package-plugin.py                     kiểm metadata và tạo ZIP plugin ba nền tảng
scripts/route_budget.py                       kiểm số byte mỗi tuyến đọc so với benchmarks/route-budget.json (ngoài gói)
README.md                                    giới thiệu ngắn, bằng chứng trực quan và điều hướng
docs/installation.md, docs/usage.md           cài đặt, cách dùng, phạm vi và dữ liệu
docs/style-and-voice.md                       hướng dẫn giọng mẫu và phong cách
docs/patterns.md, docs/changelog.md           danh mục đầy đủ và lịch sử phiên bản
docs/benchmarks.md, docs/figures/             bằng chứng, hình README và tooling vẽ tùy chọn
docs/sources.md                              nguồn và mức độ tin cậy
docs/plugin-distribution.md                   đường cài, kiểm thử và giới hạn publication
scripts/scan-tells.sh                         tìm những chỗ có thể rà bằng biểu thức chính quy; kết quả chỉ để người biên tập xem lại
.specify/                                     constitution, template và script của Spec Kit
specs/                                        đặc tả, checklist, plan và task theo từng feature
benchmarks/                                   corpus, runner pilot giọng và phân tích; raw giữ local
```

Ngoài các file từ `.specify/` trở xuống, `docs/`, manifest source và adapter discovery
cũng phục vụ source hoặc phát triển, không nằm trong gói `vietnamizer.skill`.
Thư mục `scripts/` trong repo nguồn phục vụ maintainer; gói chỉ chứa `scripts/read-prompt-history.py`.

Generated agent skills, Spec Kit integration state, raw run và scratch output được giữ local.
Xem [hướng dẫn đóng góp](../CONTRIBUTING.md) để cài tooling maintainer và chạy kiểm tra offline.

Bộ giải phong cách dùng đúng mười hai card trong [hướng dẫn phong cách](style-and-voice.md). Nội dung chuẩn của từng card nằm
trong thư mục `styles/` của profile tương thích; `references/style-resolution.md` chỉ sở hữu cách
chọn card, thứ tự ưu tiên và registry đường dẫn.

Trước khi chạy pattern, skill kiểm tra thể loại. Pháp quy, hợp đồng, thơ, văn cổ phong và nghi lễ chỉ
được rà soát T1–T6. Code, schema, dữ liệu có cấu trúc, bảng tham số, trích dẫn nguyên văn, tên riêng và ví
dụ đang được bàn tới là vùng bảo toàn từng byte. Xem danh sách và ngoại lệ đầy đủ trong `SKILL.md`.


Từ source 0.13.3, root điều khiển cùng quy trình lập ý → chọn giọng → khai triển → review cho
viết mới và biên tập. Brief hoặc bản gốc đầy đủ là nguồn đối chiếu; outline không thay nguồn.
Guide mẫu giữ chi tiết cách dùng bằng chứng giọng cá nhân/tham chiếu chuyên môn, không sở hữu
quy trình riêng. Quy trình này không đổi danh mục pattern; kiểm nghĩa với brief
khi viết mới vẫn do host thực hiện. Ca EW01–EW16 là kỳ vọng thủ công, chưa phải pilot chất lượng.


Tuyến mặc định không nạp catalog hoặc resolver. Sửa nhỏ chỉ tra nghi vấn;
làm bài thêm workflow và một card; có mẫu thêm guide; tuyến hồ sơ giọng chỉ nạp khi có yêu cầu rõ ràng.
Resolver chỉ nạp khi mâu thuẫn hoặc pha chức năng, guide nguồn chỉ nạp khi chọn nguồn. Tiết kiệm ký tự hướng dẫn chưa chứng minh giảm billing
token hoặc tăng chất lượng.
