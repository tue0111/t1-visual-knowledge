# 15 — MINIMALISM: khoảng trống làm chủ, một vật, một màu nóng

Lớp mỏng, tra khi cần. Dùng khi brief nói **tối giản, minimal, khoảng trống, negative space, "ít mà đủ"**, khi ảnh tham chiếu là một vật nhỏ giữa mặt trời hay mặt tường trơn, hoặc khi album cứ ra dày đặc mà cần một khung thở.
Không dùng khi: ảnh cần chiều sâu nhiều lớp (`14`), cần không khí dày (`07`), cần nơi chốn có kiến trúc phức tạp (`12`).

**File này là chỗ ghép.** Chìa sáng nằm ở `14` §3, vật mang chuyện ở `13`, ví dụ album không người ở `examples/creative/H_ghe_cho_chu.md`. Ở đây chỉ có thứ các file đó chưa nói: khoảng trống như một chất liệu, số đo của bố cục tối giản, cách nghĩ ra ý niệm tối giản, và chỗ model ảnh phá khoảng trống.

**Nhãn.** [sách] = có trong kho `film-library`, ghi trang đã đọc. [nghề] = kiến thức chung của nhiếp ảnh và hội hoạ. [đo] = số đo trên 12 ảnh mẫu Tuệ gửi ngày 2026-11-29 (ảnh không đưa vào repo, chỉ giữ số). [suy luận] = phân tích của file này. Câu tiếng Trung là [giả thuyết] tới khi §12 ghi "đã thử". `LEARNINGS.md` và mắt người dùng cao hơn.

| Gặp chuyện gì | Tra |
|---|---|
| Cần hiểu tối giản là gì, không chỉ "ít đồ" | §1 |
| Cần số để viết prompt và soát ảnh | §2 |
| Chọn kiểu bố cục | §3 |
| Vật nhỏ quá mà vẫn phải là chỗ mắt dừng | §4 |
| Chọn màu, chọn sáng | §5, §6 |
| Chủ đề mở, cần ý niệm tối giản không rập khuôn | §7 |
| Ảnh ra bị lấp chim, mây vụn, người, chữ, chân trời giữa khung | §8 |
| Viết prompt | §9 |
| Làm album tối giản | §10 |
| Đem ảnh làm clip | §11 |
| Tối giản phi thực tế: vũ trụ, người trôi, phi thời gian, cô đơn | §13 |

---

## §1. Tối giản là gì

1. **Khoảng trống là sự có mặt, không phải chỗ thiếu.** Mỹ học Thiền gọi là *mu*: khoảng giữa các cành trong bình hoa là một phần của bình hoa. Mã Viễn đời Tống chỉ vẽ một góc tranh, phần còn lại để trắng, và cái thuyền nhỏ ở góc làm cho cả khoảng trắng có nghĩa. Một tờ giấy trắng chỉ là giấy; phải đặt một nét lên thì nó mới thành trống [sách: Schrader, *Transcendental Style in Film*, tr. 69].
   → Viết prompt thì **tả khoảng trống như tả một vật**: nó là gì (trời, tường, cát, nước lặng), màu gì, chuyển sắc thế nào, chiếm bao nhiêu khung.
2. **Đảo quy tắc Hitchcock.** Bình thường cỡ của vật trong khung bằng tầm quan trọng của nó [sách: Mercado, *The Filmmaker's Eye*, tr. 24–25]. Ảnh tối giản đảo lại: vật **càng nhỏ thì khoảng trống càng thành chủ thể**, và cảm giác (cô đơn, yên, mênh mông, chờ) nằm ở khoảng trống.
3. **Bớt cho tới khi gãy.** Một khung tối giản là khung mà bớt thêm một thứ nữa thì mất nghĩa. Không phải khung ít đồ nhất có thể [nghề].
4. **Một khung là một tổng thể trọn.** Mỗi khung đã bắt đầu và đã khép lại, gánh trọn nghĩa của nó, nên phải chọn đúng khoảnh khắc có sức nặng nhất [sách: phân tích tableau của Roy Andersson, *ROY ANDERSON ANALYSIS*, tr. 61].
5. **Tối giản không phải là tối, không phải là trắng, không phải là trống trơn.** Nó chạy được ở nắng gắt, sương trắng, đêm, màu rực. Cái chung là: **một điểm nhìn, nhiều mặt trơn, ít đường** [suy luận].

## §2. Số đo của 12 ảnh mẫu [đo]

Đo bằng `tools/minimal_measure.py` (lưới 24×24, ô có mật độ cạnh dưới 1,5% là "trống"). Vân mịn như cát gợn, cỏ, ruộng bị tính là có chi tiết, nên khoảng trống thật còn lớn hơn số dưới.

| Thứ đo | Khoảng ở 12 ảnh | Trung vị | Ngưỡng dùng để soát |
|---|---|---|---|
| Khoảng trống | 55–98% | 75% | ≥ 60% |
| Chủ thể (nhìn bằng mắt) | 2–15% diện tích | ~6% | ≤ 15% |
| Chủ thể theo chiều dọc | 1/3 dưới ở 9/12 ảnh | | không ở giữa, trừ ảnh đối xứng có chủ ý |
| Chủ thể theo chiều ngang | lệch về một đường 1/3 ở 8/12 ảnh | | chọn trái hoặc phải, ghi rõ |
| Chân trời (tính từ trên, 0–1) | 0,70–0,91 khi trời chiếm khung; 0,23–0,46 khi đất hay tường chiếm khung | | **không nằm trong 0,45–0,55** |
| Độ bão hoà trung bình | 0,14–0,53 | 0,35 | ≤ 0,55 |
| Độ tương phản (độ lệch chuẩn độ sáng) | 0,06–0,25 | 0,15 | ≤ 0,26 |
| Số màu đáng kể | 2–3 | | ≤ 3 |
| Tỷ lệ khung | 3:4 dọc cả 12 | | dọc hợp với trời cao; ngang hợp với đường chân trời dài |

Chạy ngưỡng trên chính 12 ảnh mẫu: 10 PASS, 2 bị cờ XEM (một ảnh vì vân cỏ bị tính là chi tiết, một ảnh vì đỉnh đồi nằm sát giữa khung trong bố cục gần đối xứng). Ngưỡng là **cờ để nhìn lại**, không phải luật loại tự động.

Chất chung nhìn bằng mắt: nền trời chuyển sắc mịn từ đậm ở trên xuống nhạt gần chân trời; mặt phẳng matte, hạt film mịn; không vignette, không HDR; không người, không chữ.

## §3. Năm kiểu bố cục

| Kiểu | Công thức | Ví dụ thế giới (đổi liên tục, đừng chép) |
|---|---|---|
| **A. Trời mênh mông** | 70–98% trời; chân trời thấp hoặc không thấy; vật nhỏ ở 1/3 dưới, lệch một bên | máy bay nhỏ, cánh diều, đôi giày trên dây, cây đơn bên đường |
| **B. Mặt tường** | một mặt phẳng một màu lấp khung; một vật gắn trên đó; bóng nắng sắc là hình thứ hai | đèn tường, cửa sổ, dây phơi, ống nước |
| **C. Đất cuộn** | đồi, ruộng, cát trơn lấp phần lớn khung; sọc sáng tối do nắng xiên; một nhà hay một cây trên đỉnh | nhà trên đồi cỏ, cây trên gò, đụn cát |
| **D. Dải ngang xếp lớp** | 3–4 dải ngang (đường, tường, biển, trời); vật đặt trên một dải | hai xe đạp dựa tường biển, cây dừa bên đường |
| **E. Chia khung** | một đường thẳng (mép tường, bóng, mặt nước) chia khung làm hai mảng màu; vật đứng ngay trên đường chia | nửa trời nửa tường; nửa nắng nửa bóng; nhìn thẳng từ trên xuống mặt nước và bãi cát |

Tối giản nhìn từ trên xuống (kiểu E và biến thể của A) bỏ được chân trời. Khi đó luật "chân trời" đổi thành luật "đường chia".

## §4. Vật nhỏ mà vẫn thắng khung

Vật chiếm 5% khung mà mắt vẫn tìm thấy ngay nhờ **trọng lượng thị giác**: cỡ, màu, độ sáng, vị trí cùng quyết định nó nặng hay nhẹ [sách: Mercado, tr. 25].

- **Màu bù màu.** Nền lạnh rộng + một điểm nóng nhỏ: xanh với cam, tím với vàng, đỏ với xanh lá. Hai màu bù nhau làm đầy bộ ba màu gốc, nên mắt thấy "đủ" [sách: Betty Edwards, *Color*, tr. 44]. Ở 9/12 ảnh mẫu, nền là xanh thép, navy hoặc xanh trời; điểm nhấn là cam, vàng, đỏ, hồng [đo].
- **Sáng trên tối hoặc tối trên sáng.** Tường trắng trên đồi xanh tối; đèn đen trên tường tím nhạt.
- **Mép sắc.** Vật nét, mặt trơn không vân. Không để vật chìm vào vân nền.
- **Bóng nhân đôi vật.** Bóng sắc làm vật nặng gấp đôi mà không thêm đồ.
- **Hướng mở vào khoảng trống.** Vật có hướng (máy bay, xe, người nhìn, cành nghiêng) thì quay **về phía khoảng trống**, cho vật "chỗ để đi" [sách: Mercado, tr. 24]. Quay vào mép khung thì thấy bí; dùng khi muốn ý "hết đường".
- **Đôi và lặp.** Hai vật giống nhau (hai xe đạp, hai cây) nặng hơn một mà vẫn gọn. Một hàng lặp (khăn phơi, gợn cát) đọc như một khối. Tối đa một đôi hoặc một hàng mỗi khung.

## §5. Màu

| Bảng | Nền (mảng lớn) | Điểm (mảng nhỏ) | Cảm giác |
|---|---|---|---|
| Xanh – cam | xanh thép, navy | cam, vàng mù tạt, cam lá thu | trưa hè xa, hoài niệm |
| Pastel nóng – lạnh | vàng, hồng san hô, đào | ngọc lam, xanh bạc hà | phố biển, sáng sớm |
| Tím nhạt – đen | tím oải hương, xanh phấn | đen | lặng, gần trừu tượng |
| Xanh rêu – trắng | đồi cỏ tối | tường trắng, mái đỏ | cô độc, cuối ngày |
| Xám bão – nâu cam | trời bão | cây nâu cam, ruộng lúa mì | chờ đợi, sắp đổi |
| Gần đơn sắc | xám, cát | không có, hoặc một vệt rất nhạt | trống, khô |

Luật: **≤ 3 màu đáng kể, bão hoà vừa, không đen sâu, không cháy sáng**. Album nhiều khung: giữ một màu nền, đổi màu điểm theo nhịp (`13` mục màu để dành).

## §6. Sáng

Chọn chìa theo `14` §3. Tối giản hợp nhất với ba chìa:
- **C. Nắng gắt một hướng:** bóng sắc thành hình thứ hai. Dùng cho kiểu B, D.
- **D. Sáng đều bằng màu:** mảng màu phẳng, gần như không bóng. Dùng cho kiểu A, E.
- **B. Sáng trắng:** sương, tuyết, nắng trưa cháy nhẹ, vật đen nhỏ trên nền trắng.

Chìa A (tối ngược sáng) cũng thành tối giản được: biển đêm phơi sáng dài, một ngọn đèn. Nhưng đó là lối đã dùng nhiều ở T1, nên chỉ chọn khi ý niệm đòi.

## §7. Mười hai động cơ sinh ý niệm tối giản

Dùng ở bước §2 của `10_CREATIVE_ALBUM.md`. Chọn một, lai tối đa hai.

| # | Động cơ | Câu hỏi để nghĩ | Ví dụ ý |
|---|---|---|---|
| M1 | Bớt cho tới khi gãy | Cảnh đầy đủ của chủ đề này là gì? Bớt từng thứ, cái cuối cùng còn lại là gì? | chợ quê bớt dần còn một cái quang gánh trên bãi trống |
| M2 | Một vật, một khoảng trời | Vật nào của chủ đề đứng một mình mà vẫn kể đủ? | một cánh diều; một cái nón trên đê |
| M3 | Người vắng mặt | Đồ vật nào giữ dấu người vừa đi? | hai ghế, một ấm trà; đôi dép trước cửa |
| M4 | Đôi và lệch | Hai vật giống nhau, khác đúng một điểm? | hai xe đạp, một hồng một xanh |
| M5 | Lặp và một vết vỡ | Một hàng đều nhau, một cái lệch | hàng khăn trắng, một khăn đỏ |
| M6 | Chia khung | Ranh giới nào cắt đôi thế giới của chủ đề? | mép nắng và bóng; mép nước và cát |
| M7 | Bóng thay vật | Cái bóng kể được gì mà vật không kể? | bóng tàu lá trên tường, không thấy cây |
| M8 | Đảo tỷ lệ | Vật nhỏ tới đâu thì khoảng trống thành nhân vật? | máy bay bằng con kiến giữa trời |
| M9 | Lạc chỗ, điềm tĩnh | Vật quen đặt ở nơi không ngờ, không ai thấy lạ | đôi giày trên dây điện; cầu tàu giữa đồng cỏ |
| M10 | Một màu đi qua nhiều khung | Màu điểm nào đi xuyên album? | một chấm đỏ xuất hiện ở mỗi khung, mỗi khung một vật |
| M11 | Giờ trong ngày | Cùng một khung, ánh sáng nào đổi nghĩa nó? | một bức tường từ trưa gắt tới chạng vạng |
| M12 | Bản địa hoá | Vật thường ngày nào chỉ nơi này mới có? | ghế nhựa đỏ, nón lá, thuyền thúng, tường vàng phố cổ |

**Chống lối mòn riêng của tối giản** [suy luận]: model và kho ảnh mạng kéo mọi ảnh tối giản về một bộ từ vựng duy nhất là tường pastel Địa Trung Hải, cây dừa, xe cổ Mỹ, xe đạp châu Âu. 12 ảnh mẫu đều nằm trong bộ đó. Muốn khác thì đổi **danh từ** (M12, `12` mục nơi chốn Việt) trước khi đổi bố cục.

## §8. Model ảnh phá khoảng trống ở đâu

[suy luận, chờ thử]

| Attractor | Vì sao | Chặn |
|---|---|---|
| Lấp trời bằng chim, mây vụn, máy bay nhỏ | model coi mảng trống là thiếu chi tiết | tả trời là một vật: `天空是从顶部深钢蓝到地平线奶油色的平滑渐变，无云` + negative `鸟群，碎云` |
| Vật to ra, lên giữa khung | thói quen ảnh sản phẩm | ghi tỷ lệ và vị trí bằng số: `主体只占画面不到十分之一，位于下三分之一偏右` |
| Chân trời về giữa khung | bố cục mặc định | ghi vị trí: `地平线笔直，压在画面下方五分之一处` + negative `地平线居中` |
| Thêm người cho "có chuyện" | | negative `人物` và để vật mang dấu người (M3) |
| Chữ trên tường, biển hiệu | tường phẳng gợi bảng hiệu | negative `文字，招牌，涂鸦` |
| HDR, bão hoà cao, vignette | "ảnh đẹp" mặc định | `低饱和，低对比，哑光` + negative `HDR，暗角，高对比` |
| Vân và bẩn trên mặt phẳng | thêm "chân thật" | `墙面干净平整` hoặc `沙面细腻均匀` |
| Dây điện, cột, rác lẫn vào | phố thật nhiều dây | negative `电线，杂物`, trừ khi dây là chủ thể |
| Bố cục đối xứng giữa khung | | ghi đường 1/3 cụ thể; chỉ đối xứng khi ý niệm đòi |
| Trôi về Địa Trung Hải | xem §7 | danh từ Việt cụ thể (`12`) |

## §9. Viết prompt

Thứ tự câu (theo thứ tự mắt đi):
1. Tỷ lệ khung.
2. **Khoảng trống trước:** nó là gì, chiếm bao nhiêu, chuyển sắc ra sao.
3. Vật: là gì, cỡ bao nhiêu phần khung, ở đâu (đường 1/3 nào), quay về phía nào.
4. Đường chân trời hoặc đường chia: ở đâu, thẳng.
5. Sáng: chìa, hướng, bóng.
6. Màu: nền + điểm, bão hoà.
7. Chất ảnh.
8. Negative lấy từ cột chặn §8, chỉ lấy dòng hợp với cảnh, tổng ≤ 14.

Câu mẫu [giả thuyết]:
```
画面约七成以上是干净的留白
主体很小，只占画面不到十分之一，位于画面下三分之一靠右的交点上，朝向空白一侧
地平线笔直，压在画面下方五分之一处
天空从顶部的深钢蓝平滑渐变到地平线附近的浅奶油色，无云
正午硬光从左上方照下，在墙面投下一道清晰锐利的影子
大面积冷色背景上只有一处暖色点缀
低饱和，低对比，哑光，中画幅胶片质感，细腻颗粒
```
Negative chung [giả thuyết]: `人物，文字，招牌，鸟群，碎云，电线，杂物，HDR，暗角，高对比，过饱和，地平线居中，倾斜地平线，鱼眼`

Giữ khuôn của `AGENTS.md` (3 phần, keyword hoặc văn xuôi ngắn) và chạy `tools/t1lint.py`. Brand: ảnh tối giản thường để trống chữ, chữ ký đóng hậu kỳ, nên keyword hoặc văn xuôi ngắn hợp hơn 3 phần có brand trong ảnh.

## §10. Album tối giản

Hình dạng hợp (xem `10` §4):
- **Loại hình:** cùng một luật chụp, đổi vật (`examples/creative/H_ghe_cho_chu.md`). Giống nhau là ý đồ.
- **Bớt dần:** mỗi khung ít hơn khung trước một thứ; khung cuối gần trống.
- **Một màu đi qua** (M10): cùng màu điểm, mỗi khung một thế giới.
- **Giờ trong ngày** (M11): cùng khung, đổi sáng.

Nhịp: tối giản cả bộ thì mắt mỏi vì quá giống nhau. Xen kiểu bố cục (A–E), không quá hai khung cùng kiểu liền nhau; đổi chiều chân trời (thấp / cao / không có). Khung kết nên **trống hơn khung mở** hoặc lặp lại khung mở theo cách khác (§11).

Ví dụ: `examples/creative/J_mot_vat_mot_troi.md`.

## §11. Khi đem thành clip

Chi tiết nằm ở repo phim `code-motion-video-skill`, `skills/film-craft/references/minimal-film.md`. Tóm tắt:
- **Máy khoá.** Giá trị nằm ở bố cục; máy trượt là phá nó. Ngược với montage cần động (case tiên hiệp 2026-11-28).
- **Một chuyển động nhỏ mà thật, có sẵn trong ảnh:** mây trôi, khăn bay, bóng nắng trượt, vật bay ngang. Không thêm vật.
- Khung tĩnh cuối phim lặp lại khung mở nhưng đã khác nghĩa: "núi lại là núi" [sách: Schrader, tr. 89].
- Ảnh đem làm clip thì chừa trời phía trước hướng đi của vật để nó có đường bay.

## §12. Trạng thái thử (2026-11-29)

| Mục | Trạng thái | Ghi chú |
|---|---|---|
| Số đo §2 | **ĐO trên 12 ảnh mẫu** | ảnh mạng do Tuệ gửi, không phải ảnh T1 sinh; ngưỡng là điểm xuất phát |
| Câu prompt §8, §9 | UNTESTED | |
| Động cơ M1–M12 | UNTESTED | |
| Bản địa hoá M12 giữ được chất tối giản | UNTESTED | rủi ro: danh từ Việt kéo thêm chi tiết (chợ, người, chữ) |
| Prompt MJ tiếng Anh cùng luật | chưa chạy | bộ 24 prompt tiếng Anh nằm ở thư mục dự án Minimalism (ngoài repo); có kết quả thì ghi `LEARNINGS.md` |
| §13 bẫy vũ trụ | **ĐÃ THẤY** 2026-11-30, GPT Image, 1 ảnh/khung | bộ galaxy 6 ảnh; xem `LEARNINGS.md` |
| §13 thang mức 0–4, bảng cảm xúc | UNTESTED | |

## §13. Tối giản phi thực tế: vũ trụ, người trôi, phi thời gian

§1–§11 viết cho tối giản đời thực (trời, tường, cát). Mục này cho làn **phi thực tế**: một mảnh đời sống nhỏ giữa một cấu trúc sáng khổng lồ. Thêm vào từ bộ galaxy 2026-11-30.

**Bốn ý tư duy bổ sung cho §1** [nghề]:
1. **Cái "không" mới dùng được** (Đạo Đức Kinh, chương 11: bình, bánh xe, căn phòng). Trước khi để trống, trả lời khoảng trống này chứa gì: ánh sáng loang, sương, nước lặng, bóng đen sâu, thời gian. Không trả lời được là trống chết.
2. **間 vừa là không gian vừa là quãng thời gian.** Khoảng trống trong khung đọc như một quãng lặng. Muốn "phi thời gian" thì cho khoảng trống chứa dấu thời gian: vệt phơi sáng dài, bụi treo, nước không gợn. Phông chảy, người đứng yên: hai thang thời gian trong một khung.
3. **Ánh sáng là vật liệu** (trường phái Light and Space). Galaxy, cột sáng, vòng cung là **vật thể**: có mép, độ dày, che được thứ sau nó. Viết như viết một vật.
4. **Cái cao cả.** Người cực nhỏ trước cái vô hạn sinh ra vừa sợ vừa say. Người là thước đo, không phải chủ thể.

**Thang mức** (đếm loại vật, không tính người; một điểm vào ở mọi mức):

| Mức | Loại vật | Gần đen / trống | Người | Ví dụ bộ galaxy |
|---|---|---|---|---|
| 0 Tối đa có trật tự | 3–4, phần dày là một mô-đun lặp | ≥ 30% | 0,5–1% | cầu Ô Thước nối hai bờ; tông môn trên tảng đá trôi |
| 1 Hai thế giới | 2–3, nối bằng một đường nối vật lý | 40–50% | 1–3% | thác sao rơi xuống hẻm |
| 2 Mảnh đời ≤ 1/3 | 1 cụm sinh hoạt + 1 cấu trúc sáng | 50–65% | 1–2% | ghế trên hồ muối; trạm chờ xe trôi |
| 3 Một vật, một ánh | 1 vật + 1 nguồn sáng | 65–80% | ~1% | chiếu ngủ dưới cột sáng; ghế trống và dấu chân |
| 4 Một đốm | gần như không | 80–90% | `人物渺小如尘` | một đốm đèn dầu, dải sáng gần tắt |

Muốn dày lên thì **nhân mô-đun** (thêm cột sáng, thêm bóng tròn), không thêm loại vật mới. Bảng màu ba phần: một trung tính lớn (đen ngả teal), một dải tán sắc nhạt (cam, coban chỉ ở mép), một điểm ấm nhỏ (đèn, lửa).

**Cảm xúc của khoảng trống** [suy luận]:

| Cảm xúc | Dấu nhìn thấy | Viết |
|---|---|---|
| Bình yên | người làm việc vặt thản nhiên; đồ vật vẫn hoạt động như ở nhà | `神态平静`, `灯笼亮着`, `炉火正旺` |
| Cô đơn | một vật chỉ ra sự vắng mặt; ánh sáng không với tới người; người quay về hư không, đặt ở mép khung | `对面一把空椅子`, `光照不到她`, `面朝纯黑虚空` |
| Cao cả | người ngước nhìn, cấu trúc sáng ≥ 2/3 khung | `仰望`, `占画面三分之二以上` |

**Bẫy model đã thấy** (GPT Image, 2026-11-30):

| Bẫy | Sửa |
|---|---|
| `星河`, `星云`, `橙` ra tranh vũ trụ wallpaper: tinh vân lửa, sợi cam bão hoà, sao dày | tả như hiện tượng ống kính: `一道巨大弯曲的长曝光光带，像镜头中被拉长的光，柔焦低饱和，白色光芯为主体，边缘只有淡淡的橙与钴蓝色散，光带外是纯黑虚空，星点稀少`; negative `星云，火焰状纹理，高饱和，太空壁纸，数字绘画` |
| Vệt sao mảnh đều như "warp speed", ra ảnh thật chứ không ảo | `宽阔柔和`, `非细线`; negative `细线星轨` |
| Người to, thấy mặt nghiêng, ra chất ảnh thời trang | `广角远景` + `人物仅占画面约1%` + `看不清面容`; negative `面部特写` |
| `残影` thành 3–4 cơ thể trắng phát sáng xếp hàng như hồn ma | bỏ `残影`; dùng `一道连续的淡淡光迹，不是人形` hoặc `周围光尘向上飘升，与下沉方向相反`; negative `残影人形，重复人物，白色发光人体` |
| Người rơi trắng nhợt như ma-nơ-canh, tư thế vặn | `穿深色宽松衣服`, `整体是暗色剪影`, `身体完全放松` |
| Vật trôi mà model thêm đất, chân trời [giả thuyết] | `无地面无地平线` đặt ở đầu prompt |

**Hậu kỳ** [đã thấy, 6 ảnh]: grade chung một bộ: giảm bão hoà mạnh hơn ở điểm đã gắt, đen nâng rất nhẹ ngả teal-olive, vùng sáng nén mềm ngả hồng đào, quầng ấm nhẹ quanh lõi sáng, S-curve nhẹ, vignette mềm, làm mịn rất nhẹ. Không hạt, không làm nét, không ép sáng.
