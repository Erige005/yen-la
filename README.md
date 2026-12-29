# Yên Lã

Game đi dạo góc nhìn thứ nhất, dựng lại một góc Yên Lã (Từ Sơn, Bắc Ninh): vòng ao làng, chợ, phố Yên Lã, chùa và đình.

Đang làm. Bản hiện tại đi lại được trên Mac; người và xe còn là hình tạm, chưa có âm thanh, ngày đêm và thời tiết.

## Phím

WASD hoặc mũi tên để đi, chuột để nhìn, Shift chạy, Space nhảy, F1 xem fps, Esc thoát.

## Dựng từ nguồn

Cần Blender 5.3 và Unreal Engine 5.9 trên Mac. Script đang giả định thư mục là `~/Projects/yen-la`. Toàn bộ mô hình sinh ra từ code Python, repo không chứa file asset.

```sh
B=/Applications/Blender.app/Contents/MacOS/Blender
mkdir -p build/tex
python3 blender/layout.py
for f in vong_ao cho pho_dinh ghep nhieu; do $B -b --python blender/$f.py; done
./tools/lam_het.sh    # xuất FBX, biên dịch, nhập vào Unreal, dựng màn chơi, chạy thử
./tools/dong_goi.sh   # đóng gói app vào build/ban_choi
```

## Nguồn dữ liệu

Đường, ao và ranh giới lấy từ [OpenStreetMap](https://www.openstreetmap.org/copyright), © những người đóng góp OpenStreetMap, giấy phép ODbL. Số điện thoại trên biển hiệu đã bỏ.
