# Toolshop Automation QH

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
