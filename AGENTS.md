# AGENTS.md

Hướng dẫn dành cho agent làm việc trong repo này.

## Repo này chứa gì

Đây là một agent skill viết bằng Markdown, không có bước build. `SKILL.md` là tài liệu điều khiển chính; các profile và bảng tra bổ sung quy tắc theo thể loại hoặc cung cấp ví dụ chi tiết.

Skill được viết riêng cho tiếng Việt, không phải bản dịch của một skill tiếng Anh. Nhiều lỗi trong repo xuất hiện khi cấu trúc tiếng Anh được giữ nguyên rồi thay bằng từ tiếng Việt. Vì vậy, đừng nhập một quy tắc từ skill tiếng Anh vào đây nếu chưa kiểm tra xem nó có đúng với tiếng Việt hay không.

## Vai trò của từng file

| File | Vai trò |
|---|---|
| `SKILL.md` | Kiểm tra thể loại, bộ điều phối tuyến đọc, cổng dữ liệu/thể loại, năm chốt và cách trả kết quả; uỷ quyền nội dung V/T cho catalog. **Đây là nguồn chuẩn.** |
| `profiles/personal-blog/rules.md` | B1–B18 cho blog, bài cá nhân, nội dung công việc và marketing |
| `profiles/personal-blog/styles/` | Sáu style card tương thích với profile có tác giả hiện diện |
| `profiles/enterprise-technical/rules.md` | K1–K7 cùng các giới hạn riêng của tài liệu kỹ thuật, doanh nghiệp và học thuật |
| `profiles/enterprise-technical/styles/` | Sáu style card cho hướng dẫn kỹ thuật, vận hành, học thuật, thông báo nội bộ, tài liệu yêu cầu và tin |
| `references/missing-words.md`, `references/sentence-structure.md`, `references/terms-and-lead-ins.md` | Nguồn canonical duy nhất V1–V26, chia theo nghi vấn; không đọc cả ba mặc định |
| `references/typography.md` | Nguồn canonical duy nhất T1–T6; cổng áp dụng ở core |
| `references/write-first.md` | Tuyến viết mới từ ý, ghi chú, brief: nối ý trước khi viết, viết thành lời, soát trước khi trả |
| `references/writing-workflow.md` | Workflow meaning-first để biên tập bài/phần có tổ chức, không dùng cho sửa nhỏ |
| `references/style-sources.md` | Metadata/link tham chiếu chuyên môn, chỉ đọc khi được giao tìm/chọn nguồn |
| `references/sino-vietnamese.md` | Bảng tra Hán-Việt và thuần Việt, kèm điều kiện phải giữ nguyên thuật ngữ |
| `references/terminology-consistency.md` | Bảng thuật ngữ, xưng hô, cách viết số khi nhận bài dài hoặc sửa nhiều vòng, và quét nhất quán trước khi trả; không thống nhất biến thể đang dùng nhất quán |
| `scripts/check-consistency.py` | Công cụ tùy chọn ngoài gói: đếm dấu thanh, i/y, dấu phân cách số, cách tự xưng; kết quả là ứng viên, không sửa file |
| `calibration/register-notes.md` | Mẫu ghi chú ngữ vực có nhãn xuất xứ, chưa có số đo; không phải luật |
| `references/function-words.md` | Bảng tra hư từ, loại từ, tiểu từ và câu hỏi chẩn đoán |
| `references/style-resolution.md` | Năm chiều ngữ cảnh, thứ tự ưu tiên và registry trỏ tới mười hai style card khi lựa chọn chưa rõ/pha chức năng; không sở hữu pattern |
| `references/voice-from-samples.md` | Cách rút đặc tính, tiếp nhận tham chiếu chuyên môn có xuất xứ và khai triển theo mẫu trong chế độ do `SKILL.md` chọn; kiểm nghĩa/giọng riêng, không sở hữu precedence hay pattern; việc lưu hồ sơ thuộc tuyến opt-in trong `references/voice-profile.md` |
| `references/voice-profile.md` | Mục lục và mục 1 của tuyến opt-in tạo, lưu, áp dụng và cập nhật hồ sơ giọng có tên, cá nhân (mặc định) hoặc thương hiệu, mỗi lần một hồ sơ; trỏ tới đúng một phần cho mỗi việc |
| `references/voice-profile-learn.md`, `references/voice-profile-save.md`, `references/voice-profile-apply.md`, `references/voice-profile-update.md`, `references/voice-profile-reminder.md`, `references/voice-profile-drive.md` | Các phần của tuyến hồ sơ giọng: đồng ý và soạn; lưu (file, kho project `.vietnamizer/`, Orrery, Obsidian, Google Drive, bộ nhớ của Chat); gọi và áp qua sổ project rồi sổ `~/.agents/vietnamizer/registry.md`, cuối cùng sổ `registry.json` trong Drive; cập nhật, chấm, A/B; lời nhắc; kho Google Drive (mục 9, chủ duy nhất của quy tắc Drive: thư mục `Vietnamizer`, sổ JSON, gọi, lưu, chép, thay file) |
| `references/voice-sources.md` | Ba nguồn mẫu: dán bài, file export LinkedIn/Facebook, trang qua công cụ trình duyệt host sẵn có (mục 4a tài khoản của chính người dùng; mục 4b trang công khai của thương hiệu từ tối đa ba URL người dùng đưa, đường đọc cố định, từ chối trang đối thủ; mục 4c Trang Facebook mang tên chính người dùng cho hồ sơ cá nhân, sau cảnh báo và xác nhận); xác nhận chủ tài khoản, chỉ giữ bài tự viết, cảnh báo điều khoản LinkedIn và Facebook, không xử lý mật khẩu hay cookie |
| `references/voice-chat-history.md` | Mục 10 của tuyến hồ sơ giọng (spec 033): học giọng cá nhân từ file lịch sử prompt của Claude Code và Codex trên máy, chỉ khi người dùng chọn; host dùng được, một câu đồng ý nêu file và ngày, cách chạy script, mẫu mỏng thì dừng, hồ sơ chỉ mô tả kênh “chat với agent” |
| `references/brand-voice.md` | Dựng hồ sơ `kind: brand` từ bộ quy chuẩn, bài đã đăng (dán, export của trang, hoặc trang đọc qua trình duyệt theo `references/voice-sources.md` mục 4b) và tài liệu nội bộ người dùng đưa, sau lời xác nhận được nói thay thương hiệu; quy tắc thương hiệu tách khỏi nét quan sát, mâu thuẫn vào điểm chưa quyết, lược tên nhân viên và khách hàng |
| `references/help.md` | Hướng dẫn một màn hình và bước thiết lập giọng (loại giọng, nguồn, đồng ý, học, chấm, lưu); không đọc file của người dùng, không lưu nếu người dùng dừng |
| `references/voice-analysis.md` | Hướng dẫn phân tích giọng tiếng Việt và mẫu hồ sơ; đặc tính có phạm vi, căn cứ, mức độ chắc chắn và ranh giới tùy chọn; mục điểm chưa quyết (hồ sơ cũ có thể thiếu), quy tắc thương hiệu (chỉ hồ sơ thương hiệu) và lịch sử chấm do người dùng lưu; không chứa dữ liệu cá nhân |
| `calibration/LOG.md` | Nhật ký bằng chứng dùng để sửa quy tắc chung; không lưu hồ sơ văn phong cá nhân |
| `calibration/test-cases.md` | Ca kiểm thử chạy tay cho từng pattern, gồm cả ca chống sửa quá tay |
| `README.md` | Giới thiệu ngắn, ví dụ, sơ đồ thiết lập giọng, cài nhanh và điều hướng tài liệu |
| `docs/installation.md`, `docs/usage.md` | Cài đặt theo nền tảng, cách dùng, phạm vi và dữ liệu |
| `docs/write-first-prompt.md` | Prompt đầy đủ cho agent không cài được skill; phần “Viết thành lời” phải giống hệt `references/write-first.md` |
| `docs/style-and-voice.md`, `docs/architecture.md` | Giọng mẫu/phong cách và cấu trúc nguồn; trỏ về quy tắc canonical |
| `docs/patterns.md`, `docs/changelog.md`, `docs/sources.md` | Danh mục đủ 57 pattern, lịch sử phiên bản và nguồn có mức độ tin cậy |
| `docs/benchmarks.md`, `docs/figures/` | Chỉ mục bằng chứng, hình README, dữ liệu nguồn và công cụ vẽ tùy chọn; không phải raw benchmark |
| `CONTRIBUTING.md` | Hướng dẫn góp ca sửa sai, kiểm offline, bootstrap tooling và ranh giới source/local |
| `LICENSE` | MIT notice của sản phẩm, bắt buộc có trong cả hai archive |
| `agents/openai.yaml` | Tên hiển thị và lời gọi mặc định trên các nền tảng tương thích |
| `assets/` | Icon và wordmark SVG sáng/tối, nền trong suốt; chữ ă violet ở bản sáng, mint ở bản tối; được đóng gói cùng metadata UI |
| `.codex-plugin/plugin.json` | Manifest và metadata hiển thị của plugin Codex |
| `.plugin-skills/vietnamizer/SKILL.md` | Adapter discovery cho plugin source, nạp root `SKILL.md`; không sở hữu quy tắc biên tập |
| `.plugin-skills/help/SKILL.md` | Adapter `help` của plugin (`/vietnamizer:help`), nạp `references/help.md`; gói plugin đặt nó ở `skills/help/` |
| `.antigravity-plugin/plugin.json` | Manifest của plugin Antigravity; cài từ URL repo, không có catalog |
| `.claude-plugin/plugin.json` | Manifest của plugin Claude Code |
| `scripts/validate-package.py` | Kiểm tra version, số hiệu pattern, danh mục trong docs, điều hướng README và giới hạn dòng |
| `scripts/read-prompt-history.py`, `tests/test_read_prompt_history.py` | Script duy nhất đi cùng gói: chỉ mở hai file lịch sử prompt cố định, lọc và che trước khi agent đọc, không mạng, không ghi file |
| `scripts/package-skill.sh` | Đóng gói `dist/vietnamizer.skill` và `dist/vietnamizer-claude-org.zip` |
| `scripts/package-plugin.py` | Kiểm metadata/asset và tạo ZIP plugin ba nền tảng từ cùng public payload |
| `scripts/route_budget.py`, `benchmarks/route-budget.json`, `tests/test_route_budget.py` | Công cụ của maintainer, ngoài gói (spec 038): cộng số byte mỗi tuyến trong bảng tuyến của `SKILL.md` phải đọc và báo lỗi khi một tuyến vượt ngân sách đã ghi; `--write` không cho vượt mức 0.16.2 |
| `docs/plugin-distribution.md` | Hướng dẫn kiểm cài đặt; plugin phân phối qua catalog chung `finolabs/plugins`, không có marketplace riêng |
| `PRIVACY.md`, `TERMS.md` | Thông tin dữ liệu và điều kiện dùng gói mã nguồn mở |
| `SECURITY.md` | Ranh giới bảo mật và kênh báo lỗi riêng, không dùng Issues công khai |
| `.github/ISSUE_TEMPLATE/` | Mẫu báo lỗi tối thiểu đã ẩn dữ liệu và đường dẫn báo bảo mật riêng |
| `scripts/scan-tells.sh` | Tìm những dấu hiệu có thể quét bằng biểu thức chính quy để người biên tập xem lại; kết quả chỉ để người biên tập xem lại, không phải điểm hay cổng |
| `.specify/` | Cấu hình, template và script của Spec Kit; constitution trong `.specify/memory/constitution.md` chi phối spec, plan và implementation |
| `.specify/LICENSE` | MIT notice của GitHub Spec Kit được vendor trong repo |
| `specs/` | Đặc tả, checklist, plan và task của từng feature; Spec Kit là nguồn chuẩn cho các artifact này |
| `.agents/skills/` | Generated Codex tooling local, bị gitignore; bootstrap theo `CONTRIBUTING.md` |
| `benchmarks/` | Corpus giả lập và runner pilot biên tập; kết quả raw giữ local trong `artifacts/`, không phải tập holdout hoặc bằng chứng chất lượng đã chấm độc lập |
| `benchmarks/holdout_036.py` | Chấm tất định bộ holdout của spec 036 (14 bài cho 0.17.0) theo phiếu Fio đánh dấu: lỗi đã sửa, cụm cần giữ bị đổi, sửa ngoài cụm cho Fio xét ẩn phiên bản; bài, phiếu và đầu ra nằm ngoài Git, repo chỉ giữ manifest SHA-256 |
| `benchmarks/holdout_marker.py`, `benchmarks/holdout_marker.html` | Trang chấm phiếu holdout chạy trên máy người chấm (chỉ nghe 127.0.0.1): bôi chọn cụm lỗi hoặc cụm cần giữ, phiếu `Hnn.sheet.md` tự ghi cạnh bài sau mỗi thay đổi và được kiểm bằng chính bộ đọc của `holdout_036.py`; agent chỉ kiểm trang bằng bài giả |
| `benchmarks/mr_compare.py` | Đối chiếu đóng băng MR01–MR12 giữa 0.12.0/0.12.1 trên cùng Codex: 14 tình huống × 2 phiên bản, raw riêng, không chạy lại mẫu; nhãn agent là kiểm tra hồi quy trên tập phát triển |
| `benchmarks/gemini_text_only.py`, `benchmarks/gemini_text_guard.mjs`, `benchmarks/gemini-text-only-agent.md` | Đợt Gemini dùng agent riêng, guard đối soát registry theo capability proof và chặn tool call thực tế; raw ngoài workspace, live smoke 1/80 |
| `benchmarks/gemini_manual.py` | Script để owner tự chạy 80 đầu ra Gemini qua Agybird trong terminal; prepare/test offline, giữ raw và trần lượt, không thay Forms |
| `benchmarks/gemini_boundary.mjs`, `benchmarks/gemini_capture_cli.mjs` | Proxy egress Google HTTPS và bộ ghi raw theo byte cho runtime Gemini riêng; chưa nghiệm thu tích hợp/inference |
| `benchmarks/mindfio_pilot.py` | Pilot giữ giọng riêng: bốn bài Mindfio, ba chế độ trên cùng Codex; hồ sơ được chủ nhân duyệt, tối đa 12 lượt sinh, raw CLI và đối chiếu trước/sau giữ local; không thay các đợt cũ hoặc Forms |
| `benchmarks/voice_pilot.py`, `benchmarks/voice_guard.mjs`, `benchmarks/voice_continue.py`, `benchmarks/voice_analysis.py` | Pilot giữ giọng tham chiếu 2×2 trên cùng Codex: mẫu và skill là hai yếu tố riêng, 32 đầu ra trong 56 lượt; chấm ẩn nhãn Codex/Gemini, giữ phiếu lỗi là thiếu, đối soát raw/mapping và phân tích offline riêng; không thay các benchmark cũ hoặc Forms |
| `benchmarks/voice_versions.py`, `benchmarks/voice_version_analysis.py` | Pilot021so0.12.1/0.13.0:32đầu ra trên cùng Codex, prompt theo mẫu rõ, hai đối chứng cùng input;52lượt tối đa gồm calibration/judge, raw riêng và tái dựng offline, không dùng điểm lịch sử làm đối chứng trực tiếp |
| `benchmarks/voice_patch_versions.py`, `benchmarks/voice_patch_analysis.py` | Pilot023so0.13.0/0.13.1 trên cùng Codex:32đầu ra, hai đối chứng prompt+mẫu;52lượt tối đa, raw riêng và kiểm V1thêm mệnh đề; không chạy lại/sửa các đợt cũ hoặc Forms |
| `benchmarks/voice_section_versions.py`, `benchmarks/voice_section_analysis.py` | Pilot025so0.13.1/0.13.2 trên cùng Codex,32đầu ra và52lượt tối đa; nguồn/task/đối chứng như023, kiểm riêng N2giọng/nghĩa/chức năng phần; raw và tái dựng riêng, không sửa đợt cũ/Forms |

Generated integration files, raw runs, scratch output, environment files và cache được giữ local
theo `.gitignore`. Khi contributor cần Spec Kit, dùng bootstrap trong `CONTRIBUTING.md`; constitution,
template, scripts, workflows, specs và evidence đã duyệt vẫn là source public được track.

## Không có evaluator ngoài

Từ 0.14.0 Vietnamizer không chứa runner, registry hay đường gọi dịch vụ ngoài (Jev/TypeSafe đã gỡ,
spec `specs/029-remove-jev/`); không đọc `TYPESAFE_API_KEY`. Gói gồm Markdown, profile, asset và
manifest và đúng một script, `scripts/read-prompt-history.py` (spec 033); `scripts/validate-package.py` từ chối mọi file mã khác trong payload. Principle V của constitution
2.13.0 có điều khoản riêng cho script này và cho gói kèm script chạy tại chỗ theo đúng các điều kiện của nó; đưa thêm script vào gói cần spec riêng
và cập nhật kiểm trong `scripts/validate-package.py`.

Các feature nghiên cứu 001, 002, 005, 007–014 và `calibration/` là hồ sơ lịch sử đã ngừng triển khai.
Chúng không phải hướng dẫn chạy, không chứng minh hiệu quả cho workflow hiện hành và không
được dùng để tự khôi phục dependency hoặc tiêu quota.

## Ranh giới giữa quy tắc chung và profile

Đây là quyết định kiến trúc quan trọng nhất của repo.

- V1–V26 trong các catalog do `SKILL.md` chỉ định kiểm tra cách dùng từ và cấu trúc câu. Chúng chỉ chạy trên các thể loại được phép biên tập, đồng thời phải tuân theo mục **Không flag** của từng pattern.
- B1–B18 và K1–K7 phụ thuộc vào thể loại, người đọc và giọng văn. Chúng nằm trong `profiles/`.

Nếu một cách viết tự nhiên trong công văn nhưng dễ thành sáo ngữ trong blog, hãy xử lý nó ở profile. Không đưa vào V1–V26 như một lỗi áp dụng cho mọi văn bản.

Style card không phải tầng pattern thứ năm. Nó chỉ giải các lựa chọn đều hợp lệ sau khi cổng thể loại
đã chọn đúng profile; quyền sửa lỗi hoặc điều chỉnh theo mẫu do chế độ trong `SKILL.md` quyết định. Mỗi profile family giữ pattern trong `rules.md` và card tương thích trong
`styles/`; không sao chép nội dung card vào rules. `references/style-resolution.md` là nguồn chuẩn
cho resolver và registry, còn `SKILL.md` sở hữu thứ tự gọi.

## Hợp đồng bảo trì

- **Số hiệu pattern:** bốn tiền tố `V`, `T`, `B`, `K` đều bắt đầu từ 1 và tăng liên tục. `V` và `T` do core uỷ quyền cho bốn catalog trong `references/`; `B` thuộc profile blog; `K` thuộc profile kỹ thuật. Khi thêm, bỏ hoặc đổi số, phải cập nhật bảng trong `docs/patterns.md` và số lượng/tóm tắt trong `README.md` cùng lúc.
- **Ngưỡng thêm pattern:** một dấu hiệu chỉ được thành pattern riêng khi không pattern nào hiện có ngụ ý nó. Còn lại thì mở rộng mục **Dấu hiệu** của pattern gần nhất. Khi hai pattern chạm nhau, pattern hẹp hơn phải có một câu phân vai trỏ sang pattern kia, như K6 trỏ sang V21 cho phần lời chào và lời mời làm tiếp.
- **Version:** `metadata.version` trong `SKILL.md`, mục mới nhất trong `docs/changelog.md`, bản tóm tắt phiên bản trong `README.md` và `version` trong ba manifest `.claude-plugin/`, `.codex-plugin/`, `.antigravity-plugin/` phải giống nhau. Giữ version bên trong `metadata`; không đặt khoá `version` ở cấp cao nhất của frontmatter vì một số nền tảng không nhận khoá này. Catalog chung `finolabs/plugins` không ghi version. Catalog `.claude-plugin/marketplace.json` ghim `ref` vào tag phát hành (đang là `v0.17.0`), còn `.agents/plugins/marketplace.json` của Codex chưa ghim nên theo nhánh mặc định. Sau mỗi tag, chuyển `ref` sang tag mới bằng một pull request ở `finolabs/plugins`, khi chủ repo đồng ý.
- **Giới hạn dòng:** `SKILL.md` tối đa 550 dòng, profile blog tối đa 320 dòng, profile kỹ thuật tối đa 220 dòng. Các file trong `references/` không bị giới hạn.
- **Nguồn:** khi thêm pattern dựa trên tài liệu bên ngoài, phải thêm nguồn vào `docs/sources.md` và giữ đường dẫn từ `README.md`, ghi đúng mức độ tin cậy. Nếu chỉ là suy luận, phải nói rõ là suy luận. Không tự tạo nguồn hoặc số liệu tần suất.
- **Kiểm tra trước khi phát hành:** chạy `python3 scripts/validate-package.py`, `python3 scripts/route_budget.py`, `python3 scripts/package-plugin.py`, `npx skills add . --list`, `claude plugin validate .` và `claude plugin validate .claude-plugin/plugin.json --strict` và `agy plugin validate .`. Plugin ZIP phải chứa đúng hai skill, `vietnamizer` và `help`; icon và manifest phải resolve trong gói. Giữ root `SKILL.md` canonical, chỉ đổi layout trong output sinh ra.

## Khi sửa nội dung

- Giữ YAML frontmatter hợp lệ và đúng thụt lề.
- Mỗi pattern phải có đủ bốn mục: **Dấu hiệu**, **Vì sao**, **Sửa**, **Không flag**. Mục cuối ngăn skill sửa nhầm văn bản vốn đã đúng nên quan trọng ngang phần phát hiện.
- Ví dụ trước và sau khi sửa phải là tiếng Việt tự nhiên. Không dịch nguyên ví dụ từ skill tiếng Anh.
- Không dùng ngưỡng số làm điều kiện kết luận nếu ngưỡng đó chưa được kiểm chứng trên một bộ ngữ liệu phù hợp.
- Không biến lựa chọn phong cách thành lỗi ngôn ngữ. Chỉ đưa một cách viết vào quy tắc chung khi có thể chỉ ra điều gì sai và xác định được trường hợp cần loại trừ.
- Tự rà lại phần vừa viết bằng chính `SKILL.md`. Chú ý câu thiếu từ, câu bị nén thành nhãn cấu hình, thuật ngữ tiếng Anh không cần thiết và cách diễn đạt hạ giọng quá mức.
- Ví dụ minh hoạ không dùng tên đơn vị hành chính đã sáp nhập theo Nghị quyết 202/2025/QH15, có hiệu lực từ ngày 01/07/2025.

## Học từ phản hồi thực tế

Phản hồi của người dùng có thể giúp sửa skill, nhưng không phải khác biệt nào cũng được đưa vào quy tắc chung.

**Nguồn bằng chứng, xếp từ mạnh đến yếu:**

1. Bản do người dùng viết lại từ kết quả của skill.
2. Văn bản do người bản ngữ tự viết trong một tình huống sử dụng thật.
3. Nhận xét trực tiếp của người dùng về một pattern.
4. Quy tắc tiếng Việt do người bản ngữ nêu ra, kèm ít nhất một ví dụ và có thể kiểm tra độc lập.

Trước khi sửa skill, phải xếp quan sát vào đúng nhóm:

| Nhóm | Cách nhận biết | Nơi xử lý |
|---|---|---|
| Sở thích cá nhân | Cả hai cách viết đều tự nhiên; khác nhau ở nhịp câu, xưng hô, mức trang trọng hoặc cách dùng từ | Hồ sơ do đúng người dùng chủ động cung cấp cho tác vụ |
| Pattern sửa nhầm hoặc bỏ sót | Quy tắc chung sửa một câu vốn đúng, hoặc bỏ qua một lỗi xác định được | `calibration/LOG.md`, rồi điều chỉnh **Không flag** hoặc phần phát hiện |
| Hiện tượng mới | Một lỗi chưa có pattern nào mô tả và xuất hiện trong nhiều mẫu độc lập | `calibration/LOG.md`, rồi cân nhắc thêm pattern |

### Hồ sơ văn phong cá nhân

Không ghi sở thích của một người vào `calibration/LOG.md`. Skill dùng mẫu hoặc hồ sơ phong cách
người dùng dán hoặc chỉ định trong tác vụ; không tự tìm mẫu hay hồ sơ trong memory hoặc lịch sử;
ngoại lệ duy nhất là lịch sử prompt trên máy khi người dùng chọn nguồn đó và đồng ý (`references/voice-chat-history.md`).
Tuyến opt-in trong `references/voice-profile.md` cho phép tạo và lưu nhiều hồ sơ có tên: đọc mẫu
sau khi người dùng đồng ý, hiển thị hồ sơ trước khi lưu và chỉ lưu/cập nhật khi người dùng yêu
cầu rõ. Người dùng chọn Orrery, Obsidian hoặc đường dẫn Markdown; chỉ đề nghị Orrery/Obsidian
khi thấy công cụ tương ứng trong danh sách công cụ của agent và không quy tắc nào của host hay người
dùng cho ngừng dùng kho đó. Nếu không có, hỏi đường dẫn và
gợi ý `~/.agents/vietnamizer/profiles`; không tự tạo thư mục, không ghi đè đích đã có khi chưa được đồng ý,
từ chối file chỉ dẫn của agent và chỉ ghi vào cây Git khi được xác nhận. Lưu xong, người dùng đồng ý thì
ghi một dòng (tên, loại, mặc định, kho, vị trí; không có nội dung) vào sổ hồ sơ
`~/.agents/vietnamizer/registry.md` và skill in câu gọi lần sau. Khi áp dụng, chỉ đọc hồ sơ người dùng
dán, chỉ định hoặc gọi bằng tên, `cá nhân` hay “theo giọng của tôi”; lời gọi ấy cho đọc sổ và đúng một hồ
sơ khớp, không dò kho và không nạp hồ sơ ở phiên sau khi người dùng chưa gọi. Phiên có thư mục project ghi được (Cowork trên máy) lưu được hồ sơ
và sổ trong `.vietnamizer/` của thư mục đó, và sổ project được tra trước sổ ở home. Riêng Chat không có file
(claude.ai, Desktop, Mobile, Cowork chạy trên cloud) lưu được bản gọn khoảng 1.200 ký tự trong bộ nhớ của
Chat, có câu chặn phạm vi, sau khi người dùng xem đúng văn bản và đồng ý; host khác không ghi hồ sơ vào bộ
nhớ của agent. Mọi host thấy công cụ của connector Google Drive đưa Drive thành một kho ngang các kho khác: hồ sơ
là `<slug>.md` trong thư mục `Vietnamizer` ở My Drive, cùng sổ `registry.json` (Vietnamizer ghi slug, tên, loại, mặc định; trường lạ đã có trong sổ thì giữ nguyên). Lời gọi
tra bản gọn, sổ project, sổ ở home rồi mới tới sổ của Drive, chỉ đọc sổ và đúng một hồ sơ trong thư mục đó; sửa bài
thường và lời nhắc không liên hệ Drive. Tạo hồ sơ không bắt buộc: chưa có hồ sơ thì vẫn sửa bài ngay và chỉ nhắc một dòng mỗi phiên.

Mỗi đặc tính cần có phạm vi áp dụng và một ví dụ ngắn đã loại dữ liệu cá nhân. Không chép nguyên văn bản, không lưu dữ liệu cá nhân hoặc bí mật vào hồ sơ, không dùng hồ sơ của người này cho người khác. Yêu cầu trong lượt hiện tại luôn được ưu tiên hơn hồ sơ đã lưu; hồ sơ không thay đổi năm chốt trong `SKILL.md`.

Không có mẫu hoặc hồ sơ được cung cấp thì tiếp tục theo thể loại và giọng của văn bản, không tự
tìm dữ liệu bên ngoài tác vụ hoặc suy đoán danh tính. Cơ chế memory riêng của maintainer/host không
phải một bước của workflow Vietnamizer.

### Nhật ký hiệu chuẩn dùng chung

`calibration/LOG.md` chỉ ghi bằng chứng có thể làm thay đổi quy tắc dùng chung. Mỗi mục cần có ngày, thể loại, đoạn trước khi sửa, bản đối chiếu, tên khác biệt, pattern liên quan, cách phân loại và quyết định.

Ghi bằng chứng trước khi sửa quy tắc. Một trường hợp sửa nhầm có thể đủ để bổ sung trường hợp loại trừ nếu lỗi được xác định rõ và có thể kiểm tra lại. Pattern mới cần nhiều mẫu độc lập, trừ khi người bản ngữ nêu một quy tắc ngôn ngữ có thể kiểm chứng ngay bằng nguồn đáng tin cậy.

Không dùng quan sát của một cá nhân để âm thầm điều chỉnh skill theo giọng của họ hoặc của tổ chức họ. Nếu một bản fork cố ý phục vụ riêng một tổ chức, phải nói rõ phạm vi đó trong changelog và không trình bày nó như quy tắc chung của tiếng Việt.

## Những việc còn thiếu

- Repo chưa có bộ ngữ liệu đủ để đặt ngưỡng tần suất cho các dấu hiệu. Số lần xuất hiện chỉ dùng để tìm chỗ cần đọc kỹ hơn.
- Một số nguồn trong `docs/sources.md` vẫn là nguồn trình bày lại. Xem mục “Nguồn còn thiếu” trước khi nâng mức độ tin cậy.
- Skill không tự kiểm tra được những phát biểu về cấu trúc repo. Mỗi khi thêm, đổi tên hoặc xoá file, phải đối chiếu lại `README.md` và `AGENTS.md` với cây thư mục thật.

## Agent skills

This repository uses the finolabs-vibecode skills. Routing on: use `fnl-coding-router`. Use Spec Kit. Pull requests follow `fnl-review-gate` "Pull requests"; reviewers may post code/security reviews. Help: `/fnl-ask`.
