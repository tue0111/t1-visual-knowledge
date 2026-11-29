---
name: t1-minimalism
description: Ảnh và album tối giản (minimalism photography) cho T1 to 9 - khoảng trống làm chủ thể, một vật nhỏ lệch về đường 1/3, chân trời thấp hoặc cao nhưng không giữa khung, nền lạnh một điểm màu nóng, nắng gắt có bóng hoặc sáng đều bằng màu; năm kiểu bố cục (trời mênh mông, mặt tường, đất cuộn, dải ngang, chia khung), mười hai động cơ sinh ý niệm, bảng chặn model lấp khoảng trống (chim, mây vụn, người, chữ, HDR), số đo để soát ảnh ra. Dùng khi brief nói tối giản, minimal, negative space, khoảng trống, "ít mà đủ", khi ảnh tham chiếu là một vật nhỏ giữa trời hay tường trơn, hoặc khi album cần khung thở.
---

Skill này đi kèm `t1-visual-prompt` (ảnh đơn) hoặc `t1-creative-album` (album), không thay chúng. Khuôn, luật cứng và brand vẫn theo hai skill đó.

1. Chạy skill chính tới bảng quyết định (ảnh đơn) hoặc phiếu ý niệm (album).
2. Mở `system/15_MINIMALISM.md`. Chủ đề mở thì chọn **một động cơ** ở §7 (lai tối đa hai). Đọc dòng chống lối mòn ở cuối §7: đổi danh từ trước khi đổi bố cục.
3. Chọn **một kiểu bố cục** A–E ở §3. Album: không quá hai khung cùng kiểu liền nhau.
4. Chốt bằng số theo §2: khoảng trống ≥ 60%, vật ≤ 15% và ở đường 1/3 nào, chân trời ở đâu (không 0,45–0,55), quay về phía khoảng trống (§4).
5. Chọn màu nền + một màu điểm (§5) và chìa sáng (§6, `14` §3).
6. Viết theo thứ tự §9: **khoảng trống trước**, rồi vật, đường chân trời, sáng, màu, chất ảnh.
7. Negative lấy từ cột chặn ở §8, chỉ dòng hợp cảnh, tổng ≤ 14.
8. Ghi prompt ra file tạm, chạy `python tools/t1lint.py <file>` đến khi PASS.
9. Có ảnh ra: chạy `python tools/minimal_measure.py <thư mục ảnh>` (cần `opencv-python`, `numpy`) để soát theo ngưỡng §2, rồi mắt người dùng duyệt. Ghi một dòng `system/LEARNINGS.md` và sửa bảng §12.
10. Ảnh sẽ làm clip: đọc §11 và ghi trong phần rủi ro rằng máy phải khoá, chuyển động duy nhất là gì.
