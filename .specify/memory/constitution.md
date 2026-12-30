<!--
Sync Impact Report
- Version change: 2.12.0 -> 2.13.0 (MINOR: the voice-profile constraint gains one source, the user's own
  prompt history on a local host; Principle V gains the clause for the script that reads it; no
  principle's obligation is removed).
- Owner approval: 2026-11-16, Fio approved both exact texts in specs/033-chat-voice-profile/spec.md
  ("Duyệt"); on 2026-12-30 Fio asked for the whole backlog, this spec included, to be finished.
- First user: `scripts/read-prompt-history.py`. The text names Antigravity CLI; its file format is not
  confirmed, so the script does not read it.
- No meaning-preservation chốt, protected span or pattern changed.
- Previous amendment: 2.11.0 -> 2.12.0 (below).

- Version change: 2.11.0 -> 2.12.0 (MINOR: the voice-profile constraint lets every host with the Google
  Drive connector save a full profile there and find it through a JSON registry in the `Vietnamizer`
  folder; no principle's obligation is removed).
- Owner approval: 2026-12-15, Fio approved the exact text in specs/042-drive-voice-profiles/contracts/
  constitution-amendment.md ("Duyệt, làm đi").
- Modified constraint "Tuyến hồ sơ giọng": the Drive registry is read last, after the registries on the
  machine, and on Chat after a compact copy with the called name; Drive is used only when the user calls,
  saves or updates a profile or names a Drive location; an old file may be replaced and trashed after the
  user is told and agrees.
- Principle V unchanged: the host's own connector does the reading and writing.
- Previous amendment: 2.10.0 -> 2.11.0 (below).

- Version change: 2.10.0 -> 2.11.0 (MINOR: the voice-profile constraint gains two stores, a project
  registry in `.vietnamizer/` of an attached project folder and a full copy in the user's Google Drive;
  no principle's obligation is removed).
- Owner approval: 2026-11-26, Fio approved the exact text in specs/039-cloud-voice-profiles/contracts/
  constitution-amendment.md ("Duyệt").
- Modified constraint "Tuyến hồ sơ giọng": the registry read is the open project's
  `.vietnamizer/registry.md` when present, else `~/.agents/vietnamizer/registry.md`; a Drive copy may be
  saved and named in the compact copy, read back only by that name.
- Principle V unchanged: stores are written through the host's own tools and connectors.
- Previous amendment: 2.9.0 -> 2.10.0 (below).

- Version change: 2.9.0 -> 2.10.0 (MINOR: the version-sync set and the pre-release check list are
  widened to match `AGENTS.md`; no principle's obligation is removed).
- Owner approval: Fio, 21/11/2026, "Theo AGENTS.md đi vậy cần update constitution luôn", after four
  conflicts between `AGENTS.md` and this constitution were reported.
- Principle I: external sources are recorded in `docs/sources.md`, with a link kept from `README.md`
  (was `README.md`).
- Principle III and "Ràng buộc về gói": V-series and T-series content lives in the four catalogs in
  `references/`; `SKILL.md` stays canonical for the workflow, gates, the five chốt and output (was
  "`SKILL.md` là nguồn chuẩn cho workflow, V-series và T-series"). Pattern inventory changes update
  `docs/patterns.md` and the README count and summary together (was the README inventory only).
- "Ràng buộc về gói": version must match in `SKILL.md` `metadata.version`, the latest
  `docs/changelog.md` entry, the README version summary and all three plugin manifests (was
  `SKILL.md`, the README history entry and `.claude-plugin/plugin.json`).
- Gate 5: the pre-release list adds `python3 scripts/package-plugin.py`, the strict Claude manifest
  check and `agy plugin validate .`; the reinstall and byte check is kept.
- Templates: `.specify/templates/` carry no copy of these rules; no change needed. `AGENTS.md` already
  states the new text; no change needed.
- No meaning-preservation chốt, protected span or pattern changed.
- Previous amendment: 2.8.0 -> 2.9.0 (below).

- Version change: 2.8.0 -> 2.9.0 (MINOR: Principle V allows optional offline scripts in the package; no
  obligation removed).
- Owner approval: Fio, 15/11/2026, "Bản mày sửa" (spec 036 decision 6).
- Modified principle V: its first paragraph is rewritten in plain Vietnamese without MUST/MUST NOT, same
  obligations; a second paragraph lets the package ship a script that runs locally when the skill still
  does the whole job without it, uses only the Python standard library, calls no network, reads no
  secret or API key, writes no file, reads only the task text and package data files, and prints only
  candidates for the agent; any script that reads other files on the user's machine needs its own
  clause in this constitution. The Jev/TypeSafe sentence is unchanged.
- First user: `scripts/scan-lexicon.py` (spec 036).
- No meaning-preservation chốt, protected span or pattern changed.
- Previous amendment: 2.7.0 -> 2.8.0 (below).

- Version change: 2.7.0 -> 2.8.0 (MINOR: the voice-profile constraint gains one store, the Chat's own
  memory on Chat hosts without local files, and a first-use reminder; no principle's obligation is removed).
- Owner approval: 2026-11-14, Fio approved the exact added text ("Duyệt") in the session of spec 032,
  after the coordinator relayed his two requests of the same day (native memory for Chat-only users;
  onboarding optional, remind once when no profile exists).
- Modified constraint "Tuyến hồ sơ giọng": on Chat hosts without local files (claude.ai web, Desktop,
  Mobile, cloud Cowork) a compact profile of about 1,200 characters may be saved in that Chat's memory,
  opening with a scope sentence, without excerpts, after the user sees the exact text, is told memory
  loads into every chat and is offered a Project; applied only when called; no other host writes a
  profile into agent memory. With no profile, the skill edits at once and reminds in one line at most
  once per session; it checks only whether the registry exists (or, on Chat, whether a compact profile
  is in context) and never reads the registry for this; turning the reminder off creates an empty
  registry with `reminder: off`, or one memory line on Chat, after the user's yes.
- Principle V unchanged: no network code; memory is written through the Chat host itself.
- No meaning-preservation chốt, protected span or pattern changed.
- Previous amendment: 2.6.1 -> 2.7.0 (below).

- Version change: 2.6.1 -> 2.7.0 (MINOR: the voice-profile constraint gains a lookup path, a fixed
  profile registry the skill reads when the user calls a saved profile; no principle's obligation is
  removed).
- Owner approval: 2026-11-14, Fio approved the exact replacement text (spec 032, "Constitution
  amendment"), written in plain Vietnamese at his request, with the registry file named `registry.md`.
- Modified constraint "Tuyến hồ sơ giọng": the sentence "Skill MUST NOT tự tìm hồ sơ hoặc mẫu trong
  memory hay lịch sử; chỉ đọc hồ sơ người dùng dán hoặc chỉ định." is replaced: the user may call a
  saved profile by name, by `cá nhân` or by "theo giọng của tôi" in their own message; the skill may
  then read `~/.agents/vietnamizer/registry.md` (names, kinds, stores, locations and the default
  personal profile; no profile content); the call is the read consent for the registry and exactly
  one matching profile; no other profile is read and no store is searched on no match; rows change
  only with the user's yes; the registry never sits in a Git work tree or an agent instruction or
  memory file or folder, and no instruction file points to it.
- Reversal: the shipped rules "không tạo chỉ dẫn tự nạp hồ sơ ở phiên sau" (as a lookup ban) and "không
  liệt kê, tìm kiếm, gộp hoặc chọn giữa các hồ sơ" in `references/voice-profile.md`, and "không tự liệt
  kê, chọn hay nạp ở phiên sau" in `AGENTS.md`, are rewritten in the same pull request (spec 032
  FR-015); calibration route case 5 is reversed by spec 032 decision 6.
- Principle V unchanged: no network code; the registry is a local Markdown file.
- No meaning-preservation chốt, protected span or pattern changed.
- Previous amendment: 2.6.0 -> 2.6.1 (below).

- Version change: 2.6.0 -> 2.6.1 (PATCH: names what does not count as a redirect on the brand page
  route; the same exceptions already stood in `references/voice-sources.md` mục 4b; no obligation
  added or removed).
- Owner approval: 2026-11-14, Fio approved the exact added sentence ("Duyệt") during the 0.16.0
  description review.
- Modified constraint "Tuyến hồ sơ giọng": after the redirect stop, a move between `www.`, `m.` and
  `web.facebook.com` on the same path and query string, an added trailing `/`, or `profile.php?id=<số>`
  to a one-segment `facebook.com/<tên-trang>` on those hosts is not a redirect; every other check runs
  on the page reached.
- Previous amendment: 2.5.0 -> 2.6.0 (below).

- Version change: 2.5.0 -> 2.6.0 (MINOR: the brand page route may read the fixed post paths of shared
  publishing platforms, outside the listing page's path prefix; no principle's obligation is removed).
- Owner approval: 2026-11-14, Fio approved the exact replacement sentence ("Duyệt") during the review
  of PR #49 (spec 031 decision 12).
- Modified constraint "Tuyến hồ sơ giọng": the fixed-route sentence now names the shared-platform
  exception (Substack `/archive` with posts at `/p/`; Blogspot and WordPress.com yearly archives
  `/<năm>/` with posts under them); every page stays on the same host and the listing page is never the
  site root. The rest of the constraint is unchanged.
- Principle V unchanged; no meaning-preservation chốt, protected span or pattern changed.
- Previous amendment: 2.4.1 -> 2.5.0 (below).
- Version change: 2.4.1 -> 2.5.0 (MINOR: the voice-profile constraint gains a source, public brand
  pages read through the host browser for `kind: brand`; no principle's obligation is removed).
- Owner approval: 2026-11-14, Fio approved the "Constitution amendment" text of spec 031
  (`specs/031-brand-page-browser/spec.md`), applied verbatim as the first sentence of the constraint.
- Modified constraint "Tuyến hồ sơ giọng": a `kind: brand` profile may also read the brand's public
  page (Facebook fanpage, LinkedIn company page, listing page on the brand's own website or blog)
  through the host browser tool, from at most three URLs the user gives per run, each after a consent
  question naming the brand and the URL with the authority statement; the route is fixed, reads only
  brand post bodies, opens no comments, messages, reviews or follower lists, records no staff names,
  and stops on a redirect or a brand-name mismatch. The rest of the constraint is unchanged.
- Reversal (replaces the pending line of 2.4.1): the 2026-11-13 implementation choice of spec 030
  FR-006, "brand pages are not read through the browser", is reversed by the owner on 2026-11-14
  (spec 031 settled decision 1).
- Principle V unchanged: the package still ships no network code; the brand browser path uses a host
  tool and the route works without it.
- No meaning-preservation chốt, protected span or pattern changed.
- Previous amendment: 2.4.0 -> 2.4.1 (below).
- Version change: 2.4.0 -> 2.4.1 (PATCH: wording only, no obligation added or removed).
- Owner approval: 2026-11-14, Fio's go on the parked follow-ups of release 0.15.0.
- Clarified constraint "Tuyến hồ sơ giọng": the export clause also names the brand authority
  statement for a brand page's export, as `references/brand-voice.md` already requires (security
  review LOW, PR #43).
- Previous amendment: 2.3.0 -> 2.4.0, spec 030 (below).
- Version change: 2.3.0 -> 2.4.0 (MINOR: the voice-profile constraint gains two sources and a
  stored user rating; no other principle's obligation changes).
- Owner approval: 2026-11-13, spec 030 settled decisions 3, 5 and 7 ("Tao muốn Vietnamizer hỗ trợ
  cả brand voice và personal voice", learning from LinkedIn/Facebook, "Lưu cả điểm vào hồ sơ").
- Reason: users learn their voice from their own social posts and teams keep a brand voice.
- Modified constraint "Tuyến hồ sơ giọng": samples may also come from a platform export the user
  supplies or from the user's own page through a browser tool the host offers, after consent and
  an ownership statement; a profile of `kind: brand` may draw on material by several authors after
  the user states they may speak for the brand; the user's own ratings may be stored in their
  profile, while the skill never scores voice similarity itself.
- Now used (2026-11-13, spec 030 US3–US4): `references/brand-voice.md` relies on the brand
  multi-author allowance (after the user states they may speak for the brand; no author, staff or
  customer names stored), and `references/voice-profile.md` mục 7 relies on stored ratings (one
  `Lịch sử chấm` line per saved session, labelled as the user's judgement; the skill computes no
  similarity score). The browser source stays limited to the user's own personal account; brand
  pages are not read through the browser or any fetch tool (implementation choice 2026-11-13,
  pending the owner's confirmation; spec FR-006).
- Browser rules aligned with `references/voice-sources.md` (2026-11-13 review): no captcha, no
  like/comment/post/send, no account settings change; stop on a login wall, another account, a
  captcha or a rate-limit page.
- Principle V unchanged: the package still ships no network code; the browser path uses a host
  tool and the route works without it.
- No meaning-preservation chốt, protected span or pattern changed.
- Previous amendment: 2.2.0 -> 2.3.0, spec 029 (Jev removed).
-->
# Constitution của vi-humanizer

## Core Principles

### I. Bằng chứng tiếng Việt đứng trước convention

Mỗi quy tắc MUST mô tả một lỗi tiếng Việt cụ thể, giải thích vì sao đó là lỗi, nêu cách sửa
và chỉ rõ khi nào MUST NOT flag. Quy tắc từ humanizer tiếng Anh, nhận định chung về model và
lựa chọn phong cách không tự trở thành bằng chứng. Nguồn bên ngoài MUST được ghi trong
`docs/sources.md` đúng với mức độ tin cậy, và `README.md` MUST giữ đường dẫn tới trang đó; suy
luận MUST được gọi đúng là suy luận.

### II. Giữ nghĩa và giọng trước khi làm câu hay hơn

Mỗi edit MUST giữ dữ kiện, chủ thể, thời điểm, quan hệ nhân quả, mức chắc chắn, mức cam kết,
thứ tự, quan hệ đồng thời, thể loại và giọng ổn định của bản gốc, trừ khi yêu cầu hiện tại của
người dùng chủ động thay đổi một yếu tố. Sửa lỗi ngôn ngữ MUST gọi tên được pattern và loại trừ mục **Không flag**. Khi người dùng
chủ động yêu cầu theo giọng mẫu, điều chỉnh phong cách MAY đổi cấu trúc câu đúng nếu có căn cứ
trong mẫu đúng phạm vi và giữ mọi bất biến về nghĩa, thể loại cùng vùng bảo toàn. Điều chỉnh
này MUST được phân biệt với sửa lỗi; có mẫu đơn thuần không cấp quyền chuyển giọng. Edit thiếu
căn cứ tương ứng MUST bị bỏ hoặc chuyển cho người xem. Bản trôi chảy nhưng đổi nghĩa vẫn là lỗi.

### III. Tách quy tắc chung khỏi profile thể loại

V-series và T-series, do `SKILL.md` điều phối và nằm trong bốn catalog ở `references/`
(`missing-words.md`, `sentence-structure.md`, `terms-and-lead-ins.md`, `typography.md`), MUST
chỉ chứa những lỗi áp dụng được trên mọi thể loại mà cổng đầu vào cho phép. Phán đoán phụ thuộc thể loại, người đọc hoặc thanh ngữ vực MUST nằm
trong profile tương ứng. Chỉ được chuyển pattern qua ranh giới này khi có bằng chứng gắn nhãn,
các ca chống sửa quá tay và thay đổi đồng bộ trong bảng của `docs/patterns.md` cùng số lượng và
tóm tắt trong `README.md`.

### IV. Hiệu chỉnh từ bằng chứng có nhãn

Mọi thay đổi quy tắc dùng chung MUST bắt đầu từ bằng chứng ở đơn vị nhỏ nhất còn đủ nghĩa:
đoạn gốc, edit đề xuất, ngữ cảnh, phán đoán mong đợi, nguồn nhãn và pattern liên quan. Sở thích
cá nhân MUST nằm trong hồ sơ riêng của đúng người dùng, không nằm trong calibration log dùng
chung. Ngưỡng số MUST được chọn trên tập phát triển có nhãn và đánh giá trên tập holdout tách
biệt; cùng một ca MUST NOT vừa dùng để chỉnh ngưỡng vừa dùng để chứng minh ngưỡng.

### V. Giữ skill Markdown tự đứng được

`SKILL.md` và các profile phải dùng được mà không cần build, dịch vụ mạng, secret hoặc runner. Gói phát
hành không được chứa mã gọi dịch vụ ngoài hay đọc API key, và không được phụ thuộc một repo local khác.

Gói có thể kèm script chạy tại chỗ, với điều kiện skill vẫn làm đủ việc khi không chạy script đó. Script
chỉ dùng thư viện chuẩn của Python. Script không gọi mạng, không đọc secret hay API key và không ghi
file. Script chỉ đọc văn bản người dùng giao trong tác vụ cùng các file dữ liệu trong gói, và chỉ in ra
các ứng viên để agent xét. Sửa hay giữ vẫn do agent quyết định theo pattern và mục Không flag. Script
nào cần đọc file khác trên máy người dùng phải có điều khoản riêng trong constitution này.

Riêng script đọc lịch sử prompt của tuyến hồ sơ giọng được đọc file trên máy người dùng. Script chỉ
đọc sau khi người dùng đồng ý, và chỉ đọc đúng những file đã nêu khi hỏi ý họ. Script chỉ dùng thư
viện chuẩn của Python, không gọi mạng, không đọc biến môi trường chứa secret và không ghi file.

Evaluator ngoài (Jev/TypeSafe) đã bị gỡ theo quyết định owner ngày 13/11/2026; thêm lại cần amendment.

## Ràng buộc về gói và dữ liệu

- `SKILL.md` là nguồn chuẩn cho workflow: thứ tự đọc, cổng dữ liệu và thể loại, năm chốt và
  cách trả kết quả. Nội dung V-series nằm ở `references/missing-words.md`,
  `references/sentence-structure.md` và `references/terms-and-lead-ins.md`; nội dung T-series nằm
  ở `references/typography.md`. Mỗi pattern chỉ có một nguồn canonical.
- Số hiệu V, T, B và K MUST liên tục. Khi thêm, bỏ hoặc đổi số pattern, bảng trong
  `docs/patterns.md` và số lượng cùng tóm tắt trong `README.md` MUST đổi trong cùng commit.
- `metadata.version` trong `SKILL.md`, mục mới nhất của `docs/changelog.md`, bản tóm tắt phiên
  bản trong `README.md` và `version` trong ba manifest `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json`, `.antigravity-plugin/plugin.json` MUST giống nhau.
- Giới hạn dòng giữ nguyên: `SKILL.md` 550, profile blog 320, profile kỹ thuật 220.
- Tuyến hồ sơ giọng trong `SKILL.md` MAY tạo và dùng lại hồ sơ có tên từ văn bản người dùng dán
  hoặc chỉ định trong tác vụ, từ file export nền tảng người dùng tự đưa, hoặc từ trang của chính
  người dùng qua công cụ trình duyệt host sẵn có, sau câu đồng ý đọc và lời khẳng định chủ tài
  khoản (với file export của trang thương hiệu: lời khẳng định được nói thay thương hiệu). Với
  hồ sơ `kind: brand`, tuyến MAY đọc thêm trang công khai của thương hiệu qua công cụ trình
  duyệt đó (fanpage Facebook, trang công ty LinkedIn, hoặc trang danh sách bài trên website hay
  blog riêng của thương hiệu), từ tối đa ba URL người dùng đưa trong một lượt, mỗi URL sau một
  câu đồng ý đọc gọi tên thương hiệu và URL cùng lời khẳng định được nói thay thương hiệu đó;
  trang của thương hiệu người dùng được nói thay không phải trang của người khác. Đường đọc ấy
  MUST cố định: chính trang đó và mục bài đăng của nó; với website thêm các trang bài cùng host,
  dưới tiền tố đường dẫn của trang danh sách, trừ nền tảng đăng bài dùng chung có đường bài cố
  định riêng (Substack: trang danh sách `/archive`, bài ở `/p/`; Blogspot và WordPress.com:
  trang lưu trữ theo năm `/<năm>/`, bài nằm dưới đó); mọi trang ở cùng host và trang danh sách
  không bao giờ là trang gốc; MUST NOT theo link nào khác; chỉ đọc thân bài thương hiệu đã đăng;
  MUST NOT mở bình luận, tin nhắn, đánh giá hay danh sách người theo dõi; MUST NOT ghi tên nhân
  viên; và MUST dừng khi trang chuyển hướng sang trang hay host khác hoặc không mang tên thương
  hiệu người dùng nêu; không tính là chuyển hướng: chuyển giữa `www.`, `m.` và `web.facebook.com`
  trên cùng đường dẫn và cùng chuỗi truy vấn, chỉ thêm `/` ở cuối, hoặc `profile.php?id=<số>` sang
  `facebook.com/<tên-trang>` một đoạn trên một trong ba host đó; mọi điều kiểm khác vẫn chạy trên
  trang tới. Tuyến MUST NOT lấy mẫu qua connector khác, MUST NOT đọc trang của người
  khác, kể cả trang thương hiệu người dùng không được nói thay, và MUST NOT xử lý mật khẩu,
  cookie hay token. Trên trình duyệt, skill MUST giữ các điều cấm: không giải captcha; không bấm
  thích, bình luận, đăng hay gửi; không đổi cài đặt tài khoản; và MUST dừng khi gặp màn đăng
  nhập, tài khoản khác, captcha hoặc trang giới hạn truy cập. Hồ sơ `kind: brand` MAY dùng tài
  liệu của nhiều người viết sau khi người dùng khẳng định được nói thay thương hiệu; dữ liệu
  riêng vẫn phải được lược. Hồ sơ MAY lưu số lượt người dùng tự chấm, ghi rõ là đánh giá của
  người dùng; skill MUST NOT tự tính điểm giống giọng. Hồ sơ MUST chỉ được lưu khi người dùng
  yêu cầu rõ, tại kho hoặc đường dẫn do họ chọn. Với hồ sơ cá nhân, skill được đọc file lịch sử prompt của chính người dùng trên host chạy tại máy
  (Claude Code, Codex CLI hoặc app Codex trên máy, Antigravity CLI), trong tối đa 30 ngày gần nhất.
  Trước khi đọc, skill hỏi ý người dùng và nêu rõ từng file cùng khoảng ngày. Việc đọc và lọc do
  script trong gói làm, agent không tự mở file lịch sử. Trước khi agent đọc, script chỉ giữ lời
  người dùng gõ, bỏ các đoạn dán, các lệnh và mục có dấu hiệu chứa secret, rồi che đường dẫn, URL,
  email, số điện thoại và mã định danh. Script không đọc toàn bộ transcript, câu trả lời của agent
  hay kết quả của tool, và không ghi mẫu đã lọc ra bất kỳ đâu. Ngoài nguồn này, skill không được tự
  tìm hồ sơ hay mẫu trong bộ nhớ của agent, lịch sử hội thoại hoặc kho lưu; chỉ đọc hồ sơ người dùng
  dán hoặc chỉ định. Người dùng
  có thể chỉ định một hồ sơ đã lưu bằng tên, bằng chữ `cá nhân` hoặc bằng câu “theo giọng của tôi”
  ngay trong tin nhắn của mình. Khi đó skill được đọc sổ hồ sơ của project đang mở, tức file `.vietnamizer/registry.md` trong thư mục
  project người dùng đã gắn vào phiên và agent ghi được; không có sổ ấy thì đọc sổ
  `~/.agents/vietnamizer/registry.md`.
  Khi các sổ trên máy không có hồ sơ khớp, hoặc host không đọc được file trên máy, và host có
  connector Google Drive, skill được đọc sổ `registry.json` trong thư mục `Vietnamizer` ở gốc My
  Drive của người dùng. Trên Chat, nếu bộ nhớ có bản gọn mang tên được gọi thì skill dùng bản gọn đó
  trước.
  Hồ sơ lưu theo project nằm trong `.vietnamizer/profiles/` của
  chính thư mục đó, chỉ khi người dùng chọn lưu vào project.
  Sổ chỉ ghi tên, loại, kho và vị trí của từng hồ sơ, cùng hồ sơ cá nhân nào là mặc định; sổ không
  chứa nội dung hồ sơ. Lời gọi của người dùng được tính là đồng ý cho skill đọc sổ và đọc đúng một
  hồ sơ khớp tên. Skill không đọc hồ sơ nào khác và không dò kho khi không có hồ sơ khớp. Chỉ thêm
  hoặc sửa dòng trong sổ khi người dùng đồng ý. Sổ không được nằm trong cây Git, trong file hay thư
  mục chỉ dẫn hoặc bộ nhớ của agent, và không file chỉ dẫn nào được trỏ tới sổ. Trên Chat không đọc
  được file trên máy (claude.ai bản web, Desktop, Mobile và Cowork chạy trên cloud), người dùng có
  thể lưu bản gọn của hồ sơ vào bộ nhớ của chính Chat đó. Bản gọn dài khoảng 1.200 ký tự, mở đầu
  bằng câu nói rõ chỉ dùng khi người dùng gọi tên hồ sơ với Vietnamizer, và không chứa trích đoạn
  bài viết. Trước khi ghi, người dùng xem đúng văn bản sẽ ghi, được báo bộ nhớ nạp vào mọi cuộc trò
  chuyện và được gợi ý lưu trong một Project để thu hẹp phạm vi; chỉ ghi khi họ đồng ý. Người dùng
  xoá được bản gọn trong phần cài đặt của Chat. Skill chỉ áp bản gọn ấy khi người dùng gọi tên nó.
  Trên mọi host có connector Google Drive, người dùng có thể chọn lưu bản đầy đủ của hồ sơ thành một
  file Markdown trong Drive của chính họ. Nếu file nằm trong thư mục `Vietnamizer` ở gốc My Drive,
  skill ghi thêm một dòng vào sổ `registry.json` của thư mục đó khi người dùng đồng ý, để các host
  khác gọi được hồ sơ. Bản gọn có thể ghi tên file đó để lần gọi sau đọc đúng file ấy. Skill chỉ ghi
  lên Drive khi người dùng đồng ý và host duyệt thao tác. Skill chỉ dùng Drive khi người dùng gọi,
  lưu hoặc cập nhật hồ sơ, hoặc chỉ ra một vị trí trên Drive; việc sửa bài thông thường và lời nhắc
  tạo hồ sơ không dùng tới Drive. Mỗi lần gọi, skill chỉ tìm thư mục `Vietnamizer`, đọc sổ trong đó
  và đọc đúng một hồ sơ khớp tên, hoặc đọc đúng file mà bản gọn hay người dùng đã chỉ ra. Skill
  không đọc hay tìm file nào khác trong Drive. Khi connector không ghi đè được nội dung của một
  file, skill được tạo file mới để thay và chuyển file cũ vào thùng rác của Drive, sau khi đã báo rõ
  việc này và người dùng đồng ý.
  Trên các host khác, skill không ghi hồ sơ vào bộ nhớ của agent. Khi người dùng chưa có hồ sơ,
  skill vẫn sửa bài ngay theo giọng hiện có và chỉ nhắc một dòng, tối đa một lần mỗi phiên, rằng có
  thể tạo hồ sơ; tạo hay không là do người dùng. Để biết đã có hồ sơ chưa, skill chỉ kiểm sổ hồ sơ
  có tồn tại hay không sau khi đã trả bài, hoặc trên Chat xem bộ nhớ đang có trong ngữ cảnh không có bản gọn và
  không có dòng tắt nhắc của Vietnamizer; skill không đọc nội dung sổ cho việc này. Người dùng muốn tắt lời nhắc thì, khi họ đồng ý, skill tạo sổ
  trống có dòng `reminder: off`, hoặc trên Chat ghi một dòng vào bộ nhớ. Ngoại lệ lưu này
  MUST giữ nguyên năm chốt và vùng bảo toàn trong `SKILL.md`; sở thích cá nhân MUST nằm trong hồ sơ riêng
  của đúng người dùng, MUST NOT ghi vào `calibration/LOG.md`.
- Production evaluator MUST chỉ gửi phần văn bản cần cho phán đoán. Raw prose MUST NOT xuất
  hiện trong telemetry hoặc báo cáo health. Lọc credential không thay thế cho phân loại dữ liệu
  và tối thiểu hóa trường gửi đi.
- Mọi kết quả eval MUST ghi model version và corpus version. Judgment run tạo trước khi fit policy
  MUST ghi evaluation-config version và MUST ghi `policy_version=null`; report hoặc run áp dụng
  policy MUST ghi decision-policy version. Typed output chỉ đảm bảo interface, không chứng minh
  phán đoán là đúng.

## Cổng phát triển và phát hành

1. Hành vi mới bắt đầu từ một ca kiểm thử đỏ và test được độc lập. Parsing, tính toán và policy
   tất định nằm trong code; model chỉ làm phán đoán ngữ nghĩa.
2. Mỗi task MUST tạo một deliverable review được và có verification riêng. Checkbox không kèm
   output mới của lệnh kiểm tra không phải bằng chứng.
3. Behavioral eval MUST báo harmful-edit recall, valid-edit false-block rate, review rate, lỗi
   dịch vụ, latency và cost. Số lượt guard bắn chưa chứng minh guard đúng.
4. Không có evaluator ngoài trong gói. Agent MUST kiểm năm chốt chặn trước khi giữ edit; không có
   policy số tự động quyết định edit. Quyết định owner ngày 16/10/2026 trong spec 007 (nhánh có key
   tự động thử Jev) bị thay thế bởi quyết định ngày 13/11/2026 và chỉ còn là lịch sử.
5. Trước khi phát hành, MUST chạy và đọc output của `python3 scripts/validate-package.py`,
   `python3 scripts/package-plugin.py`, `npx skills add . --list`, `claude plugin validate .`,
   `claude plugin validate .claude-plugin/plugin.json --strict` và `agy plugin validate .`, theo
   danh sách trong `AGENTS.md`. Sau đó cài lại gói cho mọi runtime đang dùng bản chép và đối chiếu
   bytes đã cài.

## Governance

Constitution này chi phối spec, plan và implementation trong repo. `AGENTS.md` vẫn là hợp đồng vận
hành; nếu hai tài liệu xung đột thì MUST dừng và giải quyết trước khi làm tiếp. Mỗi amendment cần
lý do bằng văn bản, impact report, owner approval và semantic version bump: MAJOR khi thay đổi
không tương thích một principle, MINOR khi thêm hoặc mở rộng governance, PATCH khi chỉ làm rõ.
Mọi spec và review MUST kiểm tra các principle này. Complexity không truy ngược được tới outcome
hoặc acceptance criterion MUST bị bỏ.

**Version**: 2.13.0 | **Ratified**: 2026-09-26 | **Last Amended**: 2026-12-30
