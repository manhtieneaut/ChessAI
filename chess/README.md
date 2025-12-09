# Chess AI Game

Ứng dụng cờ vua với AI được tái cấu trúc với cấu trúc code rõ ràng và dễ bảo trì.

## Cấu trúc dự án

```
chess/
├── main.py              # Entry point - xử lý game loop chính
├── ChessEngine.py       # Game logic - luật chơi và trạng thái game
├── models.py            # Data models - Move và CastleRights classes
├── ui.py                # UI rendering - tất cả các hàm vẽ và hiển thị
├── ai.py                # AI logic - thuật toán minimax với alpha-beta pruning
├── constants.py         # Constants - tất cả các hằng số và cấu hình
└── assets/              # Tài nguyên - hình ảnh, âm thanh, background
```

## Các thay đổi chính

### 1. Tách code thành modules rõ ràng
- **constants.py**: Tất cả các hằng số (kích thước, màu sắc, đường dẫn)
- **models.py**: Các class dữ liệu (Move, CastleRights)
- **ui.py**: Tất cả logic UI và rendering
- **ai.py**: Logic AI (đổi tên từ SmartMove.py)
- **ChessEngine.py**: Chỉ chứa game logic

### 2. Sửa các lỗi
- ✅ Sửa lỗi logic trong `makeMove()` (dòng 48): `not self.moveLog.append(move)` → chỉ append khi không phải check
- ✅ Sửa typo: "DIMENTION" → "DIMENSION"
- ✅ Loại bỏ code trùng lặp (xóa ChessMain.py)

### 3. Cải thiện code quality
- Tách UI logic ra khỏi game logic
- Sử dụng constants thay vì magic numbers
- Code dễ đọc và bảo trì hơn
- Import statements rõ ràng

## Cách chạy

```bash
python main.py
```

## Điều khiển

- **Chuột**: Click để chọn và di chuyển quân cờ
- **Z**: Undo nước đi
- **R**: Reset game
- **Nút Reset/Undo**: Trên thanh điều khiển

## Tính năng

- ✅ Chơi với AI
- ✅ Chơi 2 người
- ✅ Undo/Redo
- ✅ Animation nước đi
- ✅ Highlight nước đi hợp lệ
- ✅ Kiểm tra checkmate/stalemate
- ✅ Hỗ trợ castling và en passant

## Cải thiện có thể thêm

- [ ] Tăng độ sâu AI (hiện tại DEPTH = 2)
- [ ] Thêm evaluation function tốt hơn
- [ ] Thêm opening book
- [ ] Lưu/load game
- [ ] Thêm timer
- [ ] Thêm sound effects

