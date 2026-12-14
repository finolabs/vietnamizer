# Contract: constitution amendment 2.11.0 → 2.12.0 (approved by Fio on 15/12/2026, "Duyệt, làm đi")

This changes the constraint "Tuyến hồ sơ giọng" in the section "Ràng buộc về gói và dữ liệu". The Vietnamese text below is what Fio approved word for word.

## Change 1: the Drive registry

After the sentence ending "không có sổ ấy thì đọc sổ `~/.agents/vietnamizer/registry.md`.", add:

> Khi các sổ trên máy không có hồ sơ khớp, hoặc host không đọc được file trên máy, và host có connector
> Google Drive, skill được đọc sổ `registry.json` trong thư mục `Vietnamizer` ở gốc My Drive của người
> dùng. Trên Chat, nếu bộ nhớ có bản gọn mang tên được gọi thì skill dùng bản gọn đó trước.

## Change 2: Drive as a full store on every host

The current sentences:

> Khi host có connector Google Drive, người dùng có thể chọn lưu thêm bản đầy đủ của hồ sơ thành một file
> Markdown trong Drive của chính họ. Bản gọn có thể ghi tên file đó để lần gọi sau đọc đúng file ấy. Skill
> chỉ ghi khi người dùng đồng ý và host duyệt thao tác; lần gọi chỉ đọc đúng file đã ghi tên, không đọc hay
> tìm file nào khác trong Drive.

become:

> Trên mọi host có connector Google Drive, người dùng có thể chọn lưu bản đầy đủ của hồ sơ thành một file
> Markdown trong Drive của chính họ. Nếu file nằm trong thư mục `Vietnamizer` ở gốc My Drive, skill ghi
> thêm một dòng vào sổ `registry.json` của thư mục đó khi người dùng đồng ý, để các host khác gọi được hồ
> sơ. Bản gọn có thể ghi tên file đó để lần gọi sau đọc đúng file ấy. Skill chỉ ghi lên Drive khi người
> dùng đồng ý và host duyệt thao tác. Skill chỉ dùng Drive khi người dùng gọi, lưu hoặc cập nhật hồ sơ,
> hoặc chỉ ra một vị trí trên Drive; việc sửa bài thông thường và lời nhắc tạo hồ sơ không dùng tới Drive.
> Mỗi lần gọi, skill chỉ tìm thư mục `Vietnamizer`, đọc sổ trong đó và đọc đúng một hồ sơ khớp tên, hoặc
> đọc đúng file mà bản gọn hay người dùng đã chỉ ra. Skill không đọc hay tìm file nào khác trong Drive.
> Khi connector không ghi đè được nội dung của một file, skill được tạo file mới để thay và chuyển file cũ
> vào thùng rác của Drive, sau khi đã báo rõ việc này và người dùng đồng ý.

## Unchanged

- A registry holds no profile content, and rows change only after the user's yes.
- The call is the consent to read the registries and exactly one profile.
- No host other than Chat writes a profile into agent memory.
- Principle V: the package adds no script and no network code. The host's connector does the reading and writing.
