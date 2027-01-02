---
name: vietnamizer
description: |
  Dùng TRƯỚC KHI viết hoặc sửa văn bản tiếng Việt mà người dùng sẽ gửi, đăng, nộp hay ký tên: email,
  tin nhắn, trả lời khách, bài đăng, báo cáo, lời nhận xét, thông báo; kể cả khi họ chỉ nói “viết giúp”.
  Cũng dùng để biên tập bản nháp AI, bản dịch còn gượng; học/lưu/áp dụng hồ sơ giọng khi được yêu cầu.
  Không dùng khi bạn trả lời chính người dùng: giải thích, tư vấn, tóm tắt cho họ đọc, báo kết quả, viết code.
---

# vietnamizer plugin adapter

Resolve the plugin root as two directories above the directory containing this file. Before
writing, editing or reviewing, read `<plugin-root>/SKILL.md` in full: it owns routing and safeguards; the catalogs it selects own pattern bodies. Resolve its `profiles/`, `references/` and `scripts/` paths from that plugin
root, not from this adapter directory. Text the user typed after the command (for example `/vietnamizer:vietnamizer giong-cong-viec` or
`/vietnamizer:vietnamizer cá nhân`) is part of their request. Follow the canonical workflow for the user's request.
