# Toolshop Automation QH

[![CI](https://github.com/sunsanti/toolshop-automation-QH/actions/workflows/ci.yml/badge.svg)](https://github.com/sunsanti/toolshop-automation-QH/actions/workflows/ci.yml)

Dự án kiểm thử tự động cho website **Practice Software Testing (Toolshop)**. Sprint 1 thiết lập bộ kiểm thử và kiểm tra nhanh các luồng tìm kiếm, thêm sản phẩm vào giỏ, đăng nhập và gửi biểu mẫu liên hệ.

## Công nghệ

- **Python 3.12+** và **pytest** để viết và chạy test.
- **Playwright** để thao tác trên trình duyệt và kiểm tra kết quả.
- **Page Object Model** để tái sử dụng các thao tác với từng trang.

## Cấu trúc thư mục

```text
pages/                    # Page Object Model
tests/ui/test_smoke.py    # Bốn smoke test của Sprint 1
conftest.py               # Fixture và cấu hình môi trường
pytest.ini                # Cấu hình và marker của pytest
requirements.txt          # Các thư viện Python
.env.example              # Mẫu cấu hình URL kiểm thử
```

## Cài đặt trên Windows PowerShell

Chạy các lệnh sau tại thư mục gốc của repo. File `.env.example` đã có sẵn URL của Toolshop.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
Copy-Item .env.example .env
```

## Cài đặt trên macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

## Chạy smoke test

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/ui/test_smoke.py -m smoke --browser chromium -v
```

macOS / Linux (đã `source .venv/bin/activate`):

```bash
pytest -m smoke --browser chromium -v
```

## Bảng test case Sprint 1, Sprint 2 và Sprint 2b

| ID | Chức năng | Mô tả | Các bước | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-SMK-01 | Tìm kiếm | Tìm theo từ khóa | Mở trang chủ → nhập từ khóa → Search | `pliers` | Có sản phẩm; mọi tên chứa "pliers" |
| TC-SMK-02 | Giỏ hàng | Thêm sản phẩm vào giỏ | Mở Claw Hammer → số lượng 3 → Add to cart | `Claw Hammer`, `3` | Badge giỏ hàng hiện `3` |
| TC-SMK-03 | Đăng nhập | Email không tồn tại | Mở Login → nhập email ngẫu nhiên → Login | Email có uuid, `WrongPass123!` | Hiện `Invalid email or password`; vẫn ở `/auth/login` |
| TC-SMK-04 | Liên hệ | Gửi form trống | Mở Contact → bấm Send | Form trống | Hiện `Subject is required` và `Message is required` |
| TC-UI-01 | Tìm kiếm | Kiểm tra trạng thái không có kết quả | Mở trang chủ → nhập từ khóa → tìm kiếm | `zzz-no-such-tool` | 0 thẻ sản phẩm; hiện `There are no products found.` |
| TC-UI-02 | Sắp xếp giá | Thứ tự sản phẩm theo giá | Chọn tăng dần/giảm dần → đọc giá các sản phẩm | `price,asc`; `price,desc` | Giá tăng dần hoặc giảm dần đúng lựa chọn |
| TC-UI-03 | Lọc giá | Điều chỉnh giá tối đa | Giảm nút slider tối đa 3 bước → kiểm tra request và giá | Từ 100 về 97 | Request chứa khoảng giá; sản phẩm không vượt quá 97 |
| TC-UI-04 | Lọc danh mục | Kiểm tra bộ lọc Hammer | Chọn checkbox Hammer → đọc tên sản phẩm | `Hammer` | Có sản phẩm và mọi tên đều chứa "hammer" |
| TC-UI-05 | Chi tiết sản phẩm | Đối chiếu thông tin sản phẩm | Chọn sản phẩm đầu → mở trang chi tiết → đối chiếu tên/giá | Sản phẩm đầu tiên | Tên và giá khớp giữa danh sách và chi tiết |
| TC-UI-06 | Giỏ hàng | Tính thành tiền sản phẩm | Mở Combination Pliers → thêm 2 → vào giỏ | `Combination Pliers`, `2` | Thành tiền dòng = đơn giá × 2; tổng giỏ đúng |
| TC-UI-07 | Giỏ hàng | Điều hướng Continue Shopping | Thêm Hammer → vào giỏ → chọn Continue Shopping | `Hammer` | Quay về trang chủ, danh sách hiển thị |
| TC-UI-08 | Đăng nhập | Validation dữ liệu bắt buộc | Mở Login → để trống email/password → bấm Login | Hai trường rỗng | Hiện lỗi bắt buộc cho email và password |
| TC-UI-09 | Tài khoản | Hiển thị account sau đăng nhập | Dùng fixture logged_in_page → mở account | Tài khoản test | Hiện `My account` và menu người dùng |
| TC-UI-10 | Liên hệ | Gửi contact kèm tệp rỗng | Điền form → chọn subject → tải `empty.txt` → Submit | Tệp 0 byte | Hiện `Thanks for your message!` |
| TC-UI-11 | Liên hệ | Từ chối tệp có nội dung | Điền form → chọn subject → tải `notes.txt` → Submit | Tệp có chữ `hello` | Hiện `File should be empty.` |
| TC-UI-12 | Liên kết ngoài | Mở liên kết GitHub | Mở trang chủ → click footer GitHub | Footer link | Mở tab mới đúng URL GitHub |
| TC-UI-13 | Network | Trang vẫn hoạt động khi chặn ảnh | Chặn request ảnh bằng route → tải trang | Image route aborted | Tên sản phẩm vẫn hiển thị |
| TC-UI-14 | Mock API | Empty-state khi API rỗng | Mock danh sách sản phẩm với `data: []` → tải trang | JSON `data: []` | Hiện `There are no products found.` và 0 thẻ sản phẩm |
| TC-API-01 | Danh sách sản phẩm | Hợp đồng dữ liệu và phân trang | GET `/products` → xác nhận status và JSON | `page=1` | HTTP 200; đủ pagination và thuộc tính hợp lệ |
| TC-API-02 | API tìm kiếm | Lọc tên theo từ khóa | GET `/products/search` → đối chiếu tên | `data/search_keywords.json` | HTTP 200; tên đáp ứng tiêu chí test |
| TC-API-03 | API bảo vệ | Truy cập endpoint bảo vệ không token | GET `/users/me` không token | Không token | HTTP 401 |
| TC-API-04 | Không tìm thấy | Truy cập sản phẩm không tồn tại | GET `/products/does-not-exist` | `does-not-exist` | HTTP 404 |
| TC-API-05 | Đăng ký | Kiểm tra body đăng ký rỗng | POST `/users/register` với body `{}` | `{}` | HTTP 422; có lỗi email và password |
| TC-API-06 | Người dùng | Truy cập profile với token | Đăng ký/đăng nhập → GET `/users/me` | Token hợp lệ | HTTP 200; email đúng tài khoản |
| TC-API-07 | API giỏ hàng | Lưu sản phẩm và số lượng | Tạo cart → POST item quantity 2 → GET cart | Product đầu tiên; quantity 2 | Cart có 1 item đúng ID và số lượng |
| TC-BDD-01 | Giỏ hàng (BDD) | Tính thành tiền | Mở sản phẩm → thêm vào giỏ → mở giỏ | `Combination Pliers, 1`; `Claw Hammer, 3` | Một dòng đúng sản phẩm, thành tiền = đơn giá × số lượng, tổng giỏ = tổng các dòng |

## BDD

Chạy hai ví dụ của [kịch bản giỏ hàng](tests/bdd/features/cart.feature) sau khi cài đặt và chọn môi trường Python theo hướng dẫn ở trên.

```bash
python -m pytest tests/bdd -v --browser chromium
```

## Kết quả CI

[Lượt CI của QH trên PR #3](https://github.com/sunsanti/toolshop-automation-QH/actions/runs/48099041486) chạy xanh trên Chromium, Firefox và WebKit.

![Ba job CI của QH đều xanh](docs/screenshots/ci-green.png)

## Trace Viewer

Ảnh minh họa của QH chụp từ một lượt gỡ lỗi local. Sau khi thêm Claw Hammer vào giỏ, lượt chạy minh họa cố ý bấm một phần tử không tồn tại để hiển thị bước lỗi, thông báo timeout và ảnh trang trong Trace Viewer.

![Trace Viewer của QH hiển thị bước lỗi](docs/screenshots/trace-viewer.png)
