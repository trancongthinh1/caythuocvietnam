# Cây thuốc Việt Nam

Ứng dụng web tra cứu **609 cây và con làm thuốc**, dữ liệu lấy từ bộ sách *Cây thuốc và động vật làm thuốc ở Việt Nam* (Tập 1 và Tập 2). Ứng dụng nằm trọn trong một file `index.html`, không cần máy chủ và không cần cài đặt; dùng được trên máy tính và điện thoại.

> **Lưu ý:** Thông tin trong ứng dụng chỉ để tham khảo. Hãy hỏi ý kiến thầy thuốc trước khi dùng, nhất là với phụ nữ có thai, trẻ em và người đang dùng thuốc khác.

## Tính năng

- Tìm theo tên Việt, tên khác, tên khoa học hoặc tên bệnh; gõ không dấu cũng tìm được.
- Lọc theo 11 nhóm bệnh: Tiêu hóa · Ho, hô hấp · Cảm, sốt · Xương khớp · Da liễu · Gan, mật · Tiết niệu · Phụ khoa · Tim mạch, máu · Thần kinh, giấc ngủ · Vết thương, rắn cắn.
- Trang chi tiết gồm bộ phận dùng, tính vị và công năng, công dụng, liều dùng, bài thuốc, và phần chú ý.
- Ảnh loài lấy từ [iNaturalist](https://www.inaturalist.org) và [POWO (Kew)](https://powo.science.kew.org), tải khi mở trang chi tiết. Mỗi ảnh ghi tác giả, giấy phép và đường dẫn về trang gốc.
- Tên khoa học được đối chiếu với POWO: ứng dụng hiện tên được chấp nhận và báo khi tên trong sách đã trở thành tên đồng nghĩa.
- Đánh dấu và lưu các cây hay xem. Danh sách đã lưu nằm trong trình duyệt của bạn.
- Biểu tượng nhân sâm (lá, chùm quả đỏ và củ) hiện trên tab trình duyệt và khi thêm app vào màn hình chính.

Ảnh và tên theo POWO chỉ hiện khi có mạng. Khi không có mạng, mọi phần còn lại vẫn dùng bình thường.

## Cấu trúc thư mục

```
├── index.html                  Ứng dụng đã build (mở trực tiếp là chạy)
├── data/
│   └── du_lieu_cay_thuoc.json  Dữ liệu gốc, 609 mục
├── src/
│   └── template.html           Giao diện và mã JavaScript
├── scripts/
│   └── build.py                Ghép dữ liệu vào template để tạo index.html
├── icons/                      Biểu tượng app (nhân sâm): PNG 32/64/180/192/512
├── manifest.webmanifest        Thông tin cài app lên màn hình chính (Android/Chrome)
├── .nojekyll                   Để GitHub Pages phục vụ file nguyên trạng
└── README.md
```

## Đưa lên GitHub và bật GitHub Pages

1. Tạo một repository mới trên GitHub.
2. Tải toàn bộ nội dung thư mục này lên, bằng nút **Add file → Upload files** hoặc bằng lệnh:
   ```bash
   git init
   git add .
   git commit -m "Cây thuốc Việt Nam"
   git branch -M main
   git remote add origin https://github.com/<tên-tài-khoản>/<tên-repo>.git
   git push -u origin main
   ```
3. Vào **Settings → Pages**, mục *Source* chọn **Deploy from a branch**, nhánh `main`, thư mục `/ (root)`, rồi bấm **Save**.
4. Sau khoảng một phút, ứng dụng sẽ có địa chỉ `https://<tên-tài-khoản>.github.io/<tên-repo>/`.

Trên iPhone, mở địa chỉ đó bằng Safari rồi chọn **Chia sẻ → Thêm vào MH chính** để dùng như một ứng dụng. Trên Android, dùng Chrome và chọn **Thêm vào màn hình chính** (hoặc **Cài đặt ứng dụng**).

## Sửa dữ liệu hoặc giao diện

- Sửa nội dung một cây: chỉnh trong `data/du_lieu_cay_thuoc.json`.
- Sửa giao diện hoặc chức năng: chỉnh trong `src/template.html`. Giữ nguyên hai chỗ đánh dấu `__DATA__` và `__CATS__`.
- Sau khi sửa, build lại (chỉ cần Python 3, không phải cài thư viện nào):
  ```bash
  python3 scripts/build.py
  ```
  rồi commit cả file `index.html` mới.

### Các trường dữ liệu

| Trường | Ý nghĩa |
|---|---|
| `id` | Mã mục, không trùng nhau |
| `tap` | Tập 1 hoặc Tập 2 |
| `ten` | Tên Việt |
| `latin` | Tên khoa học theo sách |
| `ten_khac` | Tên khác, tên địa phương |
| `ho` | Họ thực vật hoặc động vật |
| `bo_phan` | Bộ phận dùng, cách thu hái và chế biến |
| `tinh_vi` | Tính vị, công năng |
| `cong_dung` | Công dụng, liều dùng, bài thuốc (tối đa 5.000 ký tự) |
| `chu_y` | Kiêng kỵ, cảnh báo |
| `nhom` | Nhóm bệnh, gán tự động theo từ khóa, mỗi mục tối đa 3 nhóm |
| `tom_tat` | Một dòng tóm tắt, hiện trong danh sách |
| `da_chua` | `true`: mục đã được hiệu đính sau khi nhận dạng chữ (OCR) |

## Tình trạng dữ liệu

- Văn bản được nhận dạng tự động (OCR) từ bản scan rồi hiệu đính lại. Chỗ nào không khôi phục được thì ghi **[?]**.
- Có 18 mục chưa có phần công dụng, do bản gốc không còn nội dung đọc được (ví dụ Điều, Ổi, Dền gai, Đỗ trọng).
- Một số mục có thêm cảnh báo an toàn trong trường `chu_y`, chủ yếu với vị thuốc độc và động vật quý hiếm, kể cả khi sách không ghi.
- Trường `latin` giữ nguyên tên như trong sách. Tên theo POWO chỉ được tra và hiện lúc xem.

## Nguồn và ghi công

- Nội dung: *Cây thuốc và động vật làm thuốc ở Việt Nam*, Viện Dược liệu, NXB Khoa học và Kỹ thuật.
- Ảnh: người đóng góp trên iNaturalist (giấy phép Creative Commons ghi dưới từng ảnh) và POWO, Royal Botanic Gardens, Kew.
- Tên khoa học: Plants of the World Online (POWO), Royal Botanic Gardens, Kew.
