# Phân loại kết quả kiểm thử trên Toolshop BUGGY

[Lượt CI QH trên PR #4](https://github.com/sunsanti/toolshop-automation-QH/actions/runs/48104978592), commit `54920ce` trước khi thêm TC-UI-15, chạy cả bộ test trên Docker.

| Môi trường | Kết quả |
|---|---|
| PROD | 31 passed trên mỗi trình duyệt Chromium, Firefox và WebKit |
| BUGGY | 14 failed, 16 passed, 1 error trên Chromium |

Artifact `report-buggy` chứa `report-buggy.html`, ảnh lỗi và trace. 15 kết quả đỏ gồm 10 lần thất bại do 7 lỗi nghiệp vụ và 5 kết quả do khác môi trường, trong đó có 1 lỗi khởi tạo fixture.

## Cột 1 - Lỗi thật (tính điểm): 7 lỗi

| Mã | Chức năng | Lỗi | Test phát hiện | Bằng chứng (thực tế) |
|---|---|---|---|---|
| BUG-001 | Giỏ hàng | Cột Total từng dòng luôn `$00.00` (tổng giỏ vẫn đúng) | `tests/ui/test_shop.py::test_cart_line_price_equals_unit_price_times_quantity`, `tests/bdd/test_cart.py::test_cart_line_price_is_unit_price_times_quantity[Claw Hammer-3]`, `[Combination Pliers-1]` | `assert [0.0] == [28.3]`; 2 x Combination Pliers $14.15 |
| BUG-002 | Tìm kiếm (API) | `GET /products/search?q=wrench` trả về cả sản phẩm không chứa "wrench" | `tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]` | `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` |
| BUG-003 | Danh sách sản phẩm | Không có kết quả thì không hiện "There are no products found." | `tests/ui/test_shop.py::test_search_unknown_keyword_shows_no_results_message`, `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results` | `get_by_test_id("no-results")`: element(s) not found |
| BUG-004 | Lọc theo giá | Kéo nút phải của thanh giá xuống 97, request không gửi giá trần | `tests/ui/test_shop.py::test_price_slider_lower_max_reloads_cheaper_products` | Request thực tế `GET /products?between=price,1&page=0` (mong đợi `between=price,1,97`) |
| BUG-005 | Đăng nhập | Bấm Login với form trống không hiện lỗi bắt buộc | `tests/ui/test_shop.py::test_login_empty_form_shows_required_errors` | Không có `email-error`; chỉ hiện "Invalid email or password" |
| BUG-006 | Liên hệ | Đã chọn Subject "Customer service" vẫn báo "Subject is required", không gửi được | `tests/ui/test_shop.py::test_contact_empty_attachment_is_sent` | Thông báo thực tế: `Subject is required` (mong đợi "Thanks for your message!") |
| BUG-007 | Giỏ hàng | Thêm vào giỏ thành công (badge tăng) nhưng toast báo "Oeps, something went wrong." | `tests/ui/test_smoke.py::test_add_claw_hammer_to_cart` (sau khi siết assertion kiểm nội dung toast) | `unexpected value " Oeps, something went wrong. "` (mong đợi "Product added to shopping cart.") |

## Không tính

| Test | Cột | Lý do |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` (ERROR setup) | Khác môi trường | BUGGY không có API `POST /carts` (404 `Resource not found`) |
| `tests/ui/test_shop.py::test_account_page_logged_in_shows_user_menu` | Khác môi trường | BUGGY lưu token trong `sessionStorage`, `storage_state` không mang theo nên bị đưa về trang login; menu user cũng đổi `data-test` thành `nav-user-menu` |
| `tests/ui/test_shop.py::test_footer_github_link_opens_new_tab` | Khác môi trường | Footer bản BUGGY dựng bằng Docker trên CI không có link `github.com/testsmith-io` như PROD (site BUGGY công khai thì có, test xanh) |
| `tests/ui/test_shop.py::test_cart_continue_shopping_returns_to_home` | Khác môi trường | Trang giỏ của bản BUGGY không có nút "Continue shopping" (giao diện phiên bản cũ) |
| `tests/ui/test_shop.py::test_contact_non_empty_attachment_is_rejected` | Khác môi trường | BUGGY dùng luật đính kèm khác ("txt, pdf, jpg, < 500KB", không phải "file phải rỗng"); form còn bị chặn bởi BUG-006 |

Khác dữ liệu (không làm test đỏ, ghi để tham khảo): 26 sản phẩm thay vì 50, id là số, brand tên `Brand name 1..10`.
