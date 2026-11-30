# CHANGELOG

## v3.5.1 — 2026-11-30
- `system/15_MINIMALISM.md` thêm §13 "Tối giản phi thực tế": bốn ý tư duy bổ sung (cái không mới dùng được, 間 là cả thời gian, ánh sáng là vật liệu, cái cao cả); thang mức 0–4 từ tối đa có trật tự tới một đốm; bảng cảm xúc của khoảng trống (bình yên, cô đơn, cao cả); bẫy model đã thấy ở bộ galaxy; hậu kỳ chung một bộ. §12 thêm hai dòng trạng thái.
- `LEARNINGS.md`: một dòng bộ galaxy 2026-11-30.

## v3.5.0 — 2026-11-29
- Thêm `system/15_MINIMALISM.md`, nhiếp ảnh tối giản: khoảng trống là chất liệu, không phải chỗ thiếu (mu, lối một góc, đảo quy tắc Hitchcock; có trang sách `film-library`); số đo từ 12 ảnh mẫu Tuệ gửi (khoảng trống 55–98%, chân trời 0,70–0,91 hoặc 0,23–0,46, bão hoà ≤ 0,53, tương phản ≤ 0,25) và ngưỡng soát; năm kiểu bố cục (trời mênh mông, mặt tường, đất cuộn, dải ngang, chia khung); vật nhỏ thắng khung bằng trọng lượng thị giác (màu bù, mép sắc, bóng, hướng mở vào khoảng trống, đôi và lặp); sáu bảng màu; chìa sáng hợp với tối giản; **mười hai động cơ ý niệm** M1–M12 và lối mòn riêng (mọi thứ trôi về tường pastel Địa Trung Hải); bảng chặn model lấp khoảng trống; thứ tự câu và câu mẫu tiếng Trung; album tối giản; khi đem làm clip. Ảnh mẫu không đưa vào repo. Chưa thử ảnh.
- Skill mới `.claude/skills/t1-minimalism/`: 10 bước.
- Tool mới `tools/minimal_measure.py`: đo khoảng trống, chân trời, bão hoà, tương phản, bảng màu; in PASS hoặc XEM theo ngưỡng; xuất ảnh tổng hợp có đánh dấu. Cần `opencv-python`, `numpy`. Chạy trên 12 ảnh mẫu: 10 PASS, 2 XEM.
- Ví dụ mới `examples/creative/J_mot_vat_mot_troi.md`: album "Một chấm đỏ", một màu đi qua sáu khoảng trống Việt Nam, hai prompt văn xuôi ngắn.
- Phần phim tối giản (máy khoá, một chuyển động, khép bằng khung lặp lại khung mở) viết ở repo `code-motion-video-skill`, `skills/film-craft/references/minimal-film.md`.
- `AGENTS.md`, `README.md`: thêm dòng `15`. Thứ tự quyền: lớp mỏng là `05–15`.

## v3.4.0 — 2026-11-12
- Thêm `system/14_DEPTH_AND_PARALLAX.md`, chỗ ghép của `07`, `11`, `12`, viết theo nguyên tắc **không có mặc định** (chiều sâu không thuộc về nền tối, khói, một kiểu người hay một góc máy): mười dấu sâu của ảnh tĩnh; bản đồ lớp L0 đến L4 và ba luật (có khe, kề nhau khác ít nhất hai trong sáu thứ, so le theo một thuộc tính); **sáu chìa sáng** (tối ngược sáng, sáng trắng, nắng gắt, sáng đều bằng màu, đêm nhiều màu đèn, phẳng có chủ đích); tám dạng không khí; bốn loại tương phản và một đỉnh; **mười lăm phép thị sai đóng băng** P1 đến P15 trong bốn nhóm (hai chỗ nhìn, tỷ lệ, mặt phẳng thành khối, bóng và khúc xạ); **bảng xoay bảy trục chống lối mòn**; chuẩn bị ảnh cho clip; quy trình và bảng năm dòng; cặp xung đột; trạng thái thử.
- Đã thử 11 ảnh qua Codex CLI (hai đợt, 1 ảnh mỗi khung), ghi ở `LEARNINGS.md` và `14` §11. Đạt: mảnh gương, bóng phản chiếu lệch, sương trắng, sâu bằng màu, bóng làm việc khác, kính vừa soi vừa xuyên, sân khấu giấy. Đạt một phần: tranh tràn ra phòng, khúc xạ qua cốc. Không thấy tác dụng: chép câu luật lớp vào cảnh đã đủ lớp. Đợt một 5/5 ảnh ra nền tối vì 母版锁 khoá tông; đợt hai bỏ khoá thì 6/6 thoát.
- Skill mới `.claude/skills/t1-depth-layers/`: 12 bước, chọn chìa sáng và đi qua bảng xoay trước khi viết.
- Ví dụ mới `examples/I_depth_layers.txt`: sáu khung, sáu thế giới (ruộng muối sương trắng, hái hồng, cửa kính, bóng chạy trên tường vàng, cốc nước, sân khấu giấy); qua lint, đã sinh ảnh.
- `AGENTS.md`, `README.md`, `02` K6, `03` Bước 2, `07`, `09` trục D, `10` §3, hai skill cũ: mỗi nơi một dòng trỏ tới `14`. Thứ tự quyền: lớp mỏng là `05–14`.

## v3.3.0 — 2026-11-12
- Thêm `system/13_WORLD_AND_TELLING.md`: ba câu hỏi một bối cảnh phải trả lời; sơ đồ nơi chốn để nhiều khung cùng một căn phòng và một bộ đồ; vật mang chuyện ba trạng thái; vết mòn có vị trí và nguyên nhân; màu để dành; mốc thời kỳ; bảy lối kể cho album (khung như tranh, tay và vật thay mặt, sự việc ngoài khung, nguyên tố và thời gian, người xem biết trước, lặp và một vết vỡ, phi lý điềm tĩnh); cảm xúc bằng thân. Chưng từ skill `film-craft` của repo `code-motion-video-skill`, chỉ giữ phần dùng cho ảnh tĩnh; phần thuộc thời gian (dựng, âm, i2v) nằm lại bên đó. Chưa thử ảnh.
- `AGENTS.md`, `README.md`, `02` K8, `10` §3 và §4: mỗi nơi một dòng trỏ tới `13`. Thứ tự quyền: lớp mỏng là `05–13`.

## v3.2.1 — 2026-11-11
Dọn dẹp, không thêm kiến thức.
- `system/05_CRAFT.md`: §1.6 đưa lên trước §1.6a, §1.6b (giữ nguyên số để mọi tham chiếu cũ còn đúng); §3.6 chỉ còn là cách chọn shot cho ảnh đơn hoặc một đoạn của album chuỗi kể chuyện, không còn là cách chia cả album; §1.6b, §7.3a trỏ sang `10` để hai nơi không nói hai luật.
- Xoá bốn nhánh remote cũ đã lấy hết bài học về `main` ở v3.1.0 (`ccr-508e05c2-3t9gyt`, `ccr-55a9da20-wcprko`, `ccr-e01bac73-z7m4vs`, `claude/wonderful-dijkstra-yufh61`). Phần quy trình VSC của hai nhánh `ccr-508e05c2` và `ccr-e01bac73` không lấy (xung đột nhau và trái quyết định ở v3.2.0); đầu mỗi nhánh được giữ lại bằng một tag `archive/<tên nhánh>` để tra lại khi cần.

## v3.2.0 — 2026-11-11
- Thêm `system/12_SPACE_AND_STAGING.md`: 8 cách lấy chiều sâu từ kiến trúc (trục lùi, khung cửa, mượn cảnh, hành lang cột, hiên sâu, giếng trời, lớp bán trong, mặt phản chiếu); danh từ nơi chốn và trang phục Việt để ảnh không trôi sang Trung Hoa hay Nhật; dàn cảnh hai người đối nhau; cảnh thật hay cảnh dựng trong trường quay; người trong nơi của họ. Viết từ kiến thức chung, chưa thử ảnh.
- Quyết định về kho VSC: repo **không** chứa mục lục phong cách của VSC (điều khoản kho cấm xuất). Agent tra VSC trực tiếp lúc làm theo `10` §3; repo chỉ giữ nguyên lý tự viết. Bản chưng cất F12 trên nhánh cũ và bản nháp 12 mục không đưa vào main.
- `AGENTS.md`, `README.md`, `02` K8, `10` §3: mỗi nơi một dòng trỏ tới `12`.

## v3.1.0 — 2026-11-11
Gom kiến thức còn rải rác vào đúng chỗ, sau khi v3.0.0 dựng hai làn.
- Thêm `system/11_LIGHT_AND_OPTICS.md`: bảy kiểu đèn trên mặt người đọc bằng bóng mũi; phía chiếu khi mặt quay ba phần tư (thon hay đầy mà không sửa mặt); cỡ nguồn, độ suy giảm theo khoảng cách (nền tối không cần phông), cái đối diện nguồn; đốm sáng trong mắt; vùng nét, nền mờ, đốm sáng nền; tiêu cự là góc thu còn phối cảnh do chỗ đứng. Chưa thử ảnh.
- Thêm `examples/creative/`: G "Chàm ăn dần" (biến tấu, keyword, 3 prompt qua lint) và H "Ghế chờ chủ" (loại hình vắng người, văn xuôi ngắn). Ví dụ quy trình, chưa sinh ảnh.
- `system/09_SHOT_VOCAB.md`: trục B thêm 7 điểm đứng máy, trục D thêm 6 kiểu chiều sâu, **trục H mới** (khung nối: sổ trạng thái, hướng nhìn nối, insert, nhìn qua vai và cảnh ngược), mục "Theo tỷ lệ khung" có cổng crop, bẫy chữ chuyển động máy, mẫu bảng khung có cột VIỆC.
- `system/02_KNOWLEDGE.md`: K4 thêm sáng một màu tối một màu, đêm đáng tin nhờ quan hệ trời–bóng–nguồn, bạc màu kiểu giữ bạc; K1, K2 trỏ sang `11`.
- `system/10_CREATIVE_ALBUM.md`: bảng mốc màu cho album; cách đưa kết quả tra vào prompt; không mở album bằng cận cơ thể; giao theo đợt khi nơi nhận giới hạn số tin.
- `system/LEARNINGS.md`: lấy về 14 dòng từ hai nhánh cũ chưa merge (2026-10-25 đến 2026-11-01: SATIN, Cold Denim, Hell House, Phòng 1207, Qipao, nhà rường Huế, cầu ngói Thanh Toàn…) và mục "Kinh nghiệm chung" 9 điểm. `04_TEMPLATES.md`: ghi chú ví dụ C cập nhật theo bằng chứng cầu ngói.
- `system/05_CRAFT.md`: bảng chỉ mục "gặp chuyện gì → đọc mục nào" (23 tình huống), §4.11 chân trụ và điểm tì, §6 trỏ sang `10`. Không xoá nội dung cũ.
- `tests/test_docs_links.py`: 3 test kiểm đường dẫn trong `AGENTS.md`/`README.md`, mọi file `system/NN_` được nhắc tên, mọi skill có `name` khớp thư mục (35 test tổng).
- Chưa vào repo: lexicon VSC (điều khoản kho cấm xuất; agent tra trực tiếp lúc làm theo `10` §3).

## v3.0.0 — 2026-11-11
Hệ thống có hai làn. Trước đây mọi yêu cầu đi qua một cái phễu (bảng quyết định 6 dòng → 3 phần), album chỉ có ba dòng hướng dẫn, nên album sáng tạo bị rập theo album trước.
- Thêm `system/10_CREATIVE_ALBUM.md` (làn sáng tạo): đọc độ mở; chống lối mòn (khác album trước ở ≥ 3/5 thứ); 10 động cơ sinh ý niệm; tra cứu mở rộng có ngân sách (web, VSC, film-library) gom thành bảng vật liệu; phiếu ý niệm; 8 hình dạng album, mỗi hình dạng một luật đa dạng riêng; việc của từng khung và nhịp album; chọn khuôn đóng gói sau cùng theo generator; tự soát cấp album. Nhãn giả thuyết, chưa chạy album nào theo quy trình này.
- `AGENTS.md`: bảng chọn làn; luật cứng số 2 viết lại (khuôn là bước cuối, ba khuôn: 3 phần, keyword, văn xuôi ngắn); luật tối thiểu chung cho mọi khuôn; mục "Tra cứu mở rộng"; đầu ra mặc định cho làn sáng tạo; thứ tự quyền thêm lớp mỏng và kết quả tra cứu.
- `system/03_WORKFLOW.md`: ghi rõ là làn chính xác; mục Album tách series theo quy cách khỏi album sáng tạo.
- `system/09_SHOT_VOCAB.md`: là kho để tra, không phải ma trận; luật "≥ 3 trục" chỉ áp cho hình dạng khám phá; sửa câu sai về tiêu cự (tiêu cự là góc thu, phối cảnh đổi theo chỗ máy đứng).
- Skill mới `.claude/skills/t1-creative-album`; skill `t1-visual-prompt` trỏ sang khi gặp yêu cầu mở. `README.md` cập nhật.
- Không đổi: khuôn 3 phần, khuôn keyword, brand, linter, 6 ví dụ, `01`, `02`, `05`–`08`.

## v2.13.0 — 2026-11-11
- Thêm `system/09_SHOT_VOCAB.md`: từ vựng khung để dựng album sáng tạo: 7 trục (cỡ cảnh, điểm đứng máy, đầu và ánh nhìn theo máy, bố cục, kể chuyện nhỏ, không khí, chất ảnh) với keyword tiếng Trung, bảng ghép máy–đầu, luật "khác nhau ít nhất 3 trục", mẫu bảng 8 khung, bẫy.
- Nguồn: 5 clip khẩu quyết chụp chân dung, viết lại bằng lời T1. Nhãn quan sát, chưa thử ảnh. Không có ảnh, khung hình hay preset số của người khác trong repo.
- `AGENTS.md`, `README.md`: một dòng trỏ tới `09`.

## v2.12.0 — 2026-11-11
- Thêm `system/08_KEYWORD_FORMAT.md`: khuôn keyword một dòng nối bằng `+` như luật bổ sung (không thay khuôn 3 phần): hình dạng, 9 luật cứng, khối khoá nhân vật thay 母版锁, thói quen đã chứng minh, và bảng "Tránh xung đột lint và Git".
- `tools/t1lint.py`: thêm kiểu keyword (`lint_keyword`, `detect_style`, `lint_any`), cờ `--style auto|three|keyword`, mặc định tự nhận. Lệnh cũ `t1lint --strict examples/*.txt` giữ nguyên hành vi.
- Thêm `examples/keyword/E_smoke_backlight_keyword.txt` (3 prompt của album khói đỏ). Ví dụ keyword ở thư mục con để glob `examples/*.txt` và test cũ không bao giờ chạm tới.
- `tests/test_t1lint.py`: thêm 16 test (32 test tổng): ví dụ keyword PASS strict; mọi file trực tiếp trong `examples/` phải là kiểu 3 phần; từng luật keyword; tự nhận kiểu qua CLI.
- `AGENTS.md`: luật cứng số 2 có ngoại lệ keyword, thêm dòng nạp `08`. `CLAUDE.md`: thêm lệnh lint keyword. `README.md`, skill `t1-visual-prompt`: một dòng trỏ tới `08`.
- Không đổi luật khuôn 3 phần, brand, hay bốn ví dụ A, B, C, D. Cần áp v2.11.0 trước.

## v2.11.0 — 2026-11-11
- Thêm `examples/D_smoke_backlight_hanfu.txt`: ví dụ đầy đủ khuôn 3 phần cho album "ánh sáng trước" (nguồn sáng mạnh sau người, khói chỉ sáng nơi ánh chạm, nền trống, tiền cảnh lụa có hướng): 3 khung (xoay trong khói 16:9, cổng vòm đối xứng 9:16, đàn tranh trong đại điện 16:9). PASS `t1lint --strict`.
- `system/07_ATMOSPHERE_DEVICES.md`: thêm bảng "Trạng thái thử". AD-01, AD-04, AD-06, AD-08 đã thử và đạt; AD-07 và AD-09 thử một phần; AD-02, AD-03, AD-05, AD-10 vẫn UNTESTED.
- `system/LEARNINGS.md`: thêm hai dòng: album v1 phẳng và rối (2026-11-10), album khói đỏ cung điện 8/8 trúng (2026-11-11).
- Không đổi luật cứng và `t1lint`. Cần áp v2.10.0 trước.

## v2.10.0 — 2026-11-10
- Thêm `system/07_ATMOSPHERE_DEVICES.md`: lớp mỏng tra khi cần, 10 thủ pháp `AD-01`…`AD-10` chia 4 nhóm (ánh sáng; không khí và khoảng trống; che và dẫn; chuyển động và góc máy). Mỗi mục: nguyên lý, câu hỏi, dấu kiểm, bẫy model, câu mẫu 中文 [giả thuyết]. Thêm bảng cặp xung đột và ghi chú vận hành (khung nghiêng ở hậu kỳ, kiếm trên Midjourney, không cộng hậu kỳ trùng lớp).
- Nhãn: nguồn [quan sát] từ ảnh minh hoạ người khác chia sẻ và một bài tóm 4 thủ pháp, viết lại bằng lời T1, không lưu ảnh, không chép bài, không ghi tên. Ảnh T1: UNTESTED cho cả 10 mục.
- Thêm skill `.claude/skills/t1-atmosphere-devices` (đi kèm `t1-visual-prompt`). `AGENTS.md`, `README.md` và skill `t1-visual-prompt` thêm một dòng trỏ tới `07`.
- `LEARNINGS.md` thêm hai dòng từ ảnh T1 tự sinh: bản phim bỉ ngạn viết bằng prompt keyword (2026-11-06) và bộ hồ koi, hiên gỗ, quạt do Grok bot viết prompt từ ảnh mẫu (2026-11-09).
- Không đổi luật cứng (tiếng Trung, 3 phần, brand), không đổi `t1lint`.

## v2.9.0 — 2026-11-04
- `04_TEMPLATES.md`:
  - 分镜 thêm ba câu tuỳ chọn: 第一眼 (gửi điểm đọc đầu tiên thẳng cho model), một câu gọi tên chỗ căng, thứ tự đọc 3 tầng.
  - Thêm "Khuôn series có tham số (nền + gia vị)": 母版锁 viết luật theo chủ đề, 分镜 chỉ chứa kỳ hiện tại.
- `05_CRAFT.md`:
  - §1.1a chất liệu theo chuỗi vật lý, có chỗ được hỏng và chỗ phải giữ.
  - §5.8 khung không cần mặt thì đừng cho thấy mặt.
  - §6.5 series nhiều chủ đề: khoá quan hệ, không khoá giá trị.
  - §6.6 album tái dựng: đặt ảnh sinh cạnh ảnh mẫu trước khi chọn.
  - §7.10 nguồn sáng trong hay ngoài khung (画外/画内) phải nói rõ.
- `LEARNINGS.md` thêm các dòng từ album tái dựng ngày 2026-11-04: GPT Image qua Codex, 34 ảnh, A/B/C một khung.
- Nguồn: thực hành công khai của người khác về cặp LLM viết prompt + model ảnh render, viết lại bằng lời T1, không chép prompt, không ghi tên. Phần [đã thấy] đến từ ảnh T1 tự sinh.
- Không đổi luật cứng (tiếng Trung, 3 phần, brand), không đổi `t1lint`.

## v2.8.0 — 2026-10-05
- `06_FILM_GROUNDING.md`: FG-14 thêm giới hạn khung dọc (tách ngang không phải cách duy nhất; có thể lệch sâu hoặc cao độ khi hành động chung và điểm tiếp xúc vẫn rõ). Không thêm cơ chế mới; vẫn 14 cơ chế, ảnh UNTESTED.
- Thêm một dòng link tới nhóm F ở mục nhiều người.

## v2.6.0 — 2026-10-04
- Thêm nhóm F của `system/06_FILM_GROUNDING.md`: FG-13 về điểm đứng máy/hình chiếu, FG-14 về tách ngang thân khi telephoto gây chồng lấp; mỗi mục có câu hỏi, dấu kiểm, giới hạn và câu mẫu 中文 [giả thuyết].
- Hai mục được lọc qua đối chiếu prompt văn bản: bản bổ sung có dấu kiểm còn bản gốc thiếu. Nhãn nguồn [sách]; ảnh vẫn UNTESTED, ứng dụng prompt là suy luận; LEARNINGS và mắt người dùng cao hơn.
- Cập nhật liên kết tra nhóm F và số cơ chế thành 14; giữ khuôn ba phần, brand, luật cứng và bài học đã quan sát.

## v2.5.0 — 2026-10-04
- Thêm `system/06_FILM_GROUNDING.md`: lớp mỏng, tra khi cần; 12 cơ chế mã `FG-01`…`FG-12` (đích–cản–can thiệp–giá, hành động bị kìm, hai lớp hành động/hai đường nhìn, màu gắn vào vật mang, ngoại lệ nhóm đồng dạng), mỗi cơ chế một nguyên lý, một câu hỏi, một dấu kiểm, một giới hạn, một câu mẫu 中文 [giả thuyết].
- Nhãn hai trục: nguồn [sách]/[nhiều sách]; ảnh UNTESTED cho cả 12 mục, câu mẫu 中文 là [giả thuyết]. LEARNINGS và mắt người dùng cao hơn. Không chép tên nguồn hay trích dẫn; gốc nguồn giữ ở kho nội bộ, không công khai.
- `02_KNOWLEDGE.md` K4/K7 và `05_CRAFT.md` §3 mỗi nơi thêm một dòng link; `05 §4.5` thêm một câu ngoại lệ nhóm đồng dạng theo brief (FG-12), mặc định giữ nguyên.

## v2.4.0 — 2026-10-04
- chưng cất vòng 2 bởi Astra: bổ sung kiểm sai lệch tham chiếu, vùng chất liệu, chuyển động từng vật, silhouette và biến điều khiển độc lập.
- Bổ sung chuyển cấu trúc đồ vật thành chức năng tạo hình; kiểm điểm neo ở kích thước xem thực tế. Mọi mục mới mang nhãn giả thuyết, chưa kiểm bằng ảnh T1.
- Soát mâu thuẫn grain/độ phân giải, ánh sáng, candid, hệ quy chiếu; sửa diễn đạt tiếng Trung và các khẳng định quá mức.
- Hiệu chỉnh nhãn độ tin, bỏ xếp hạng ổn định và ngưỡng negative thiếu bằng chứng; giữ brand, luật ba phần và phạm vi người lớn không lộ liễu.

## v2.3.0 — 2026-10-04
- `05_CRAFT.md` thêm mục §4b "Gợi cảm người lớn, an toàn":
  - Phạm vi: người trưởng thành tự tạo, mặc đầy đủ, không lộ liễu; bộ lọc generator là cổng cuối, không dạy lách.
  - Thang ổn định, công thức, sức căng trang phục, dáng, bảng nhân cách, bảng ống kính, ánh sáng.
  - Bốn lý do ảnh rẻ tiền; câu biên tiếng Trung cho 母版锁 và negative.
- Chuyển thủ pháp khung riêng tư (nhìn qua khe cửa, bình phong) từ tranh khắc cổ sang ảnh an toàn; không lấy nội dung lộ liễu.

## v2.2.0 — 2026-10-03
- Chưng cất thêm một kho cộng đồng thực hành (~50 bài; bỏ bài khoá trả phí, bài thuần video/plugin, danh sách prompt).
- `05_CRAFT.md`:
  - Khái niệm dày nghĩa như bản brief nén; khám phá phong cách có hệ thống.
  - Sửa ảnh có sẵn: khoá tường minh, chỉ làm một việc. Chép kế hoạch chụp của mẫu. Nhân vật tự tạo từ cấu trúc xương.
  - Nhân cách điều khiển biểu cảm; gợi cảm có chủ quyền.
  - Bộ nhận dạng IP; một thế giới, nhiều lát cắt.
  - Mục mới 6b về thủ pháp: phơi sáng kép, vật khổng lồ, tương phản tỷ lệ, poster ý niệm, poster đội hình.
  - Rộng trước sâu sau; upscale mài da.
- `02_KNOWLEDGE.md`: K1 phân bổ độ sáng (chủ thể nhận sáng, nền lùi, mép tách); K3 thứ bậc độ rõ.
- `01_MINDSET.md`: thêm nguyên lý 11–12.

## v2.1.0 — 2026-10-03
- Thêm `system/05_CRAFT.md`: chưng cất ~400 kinh nghiệm thực hành thành nguyên tắc T1, có nhãn độ tin (phong cách, tham chiếu, câu chuyện, người, độ thật/candid, series, vệ sinh prompt, sửa lỗi, ghi chú generator).
- `02_KNOWLEDGE.md`: bổ sung mẹo theo trục (K1, K2, K3, K4, K5, K8).
- Nối 05 vào AGENTS, README, skill, WORKFLOW; LEARNINGS trỏ sang 05.
- Dữ liệu nguồn không đưa vào repo; chỉ có nguyên tắc viết lại bằng lời T1, không tên tác giả, không trích dẫn.

## v2.0.0 — 2026-10-03
- Viết lại toàn bộ thành hệ agent ba tầng: Mindset, Knowledge, Workflow (`system/`).
- Thêm `AGENTS.md` (Codex), `CLAUDE.md` và skill `t1-visual-prompt` (Claude Code).
- Thêm `tools/t1lint.py` kiểm luật cứng (3 phần, brand nguyên văn, một ảnh, chữ Latin, tính từ rỗng) cùng 16 test.
- 3 ví dụ đầy đủ trong `examples/`, đã áp bài học W2: ý đồ vùng tối, đích ánh nhìn, hình học máy thay câu phủ định.
- `system/LEARNINGS.md` khởi tạo từ test W2.
- Bản cũ (OS v2, Knowledge_Mindset, K/M/W, notes, SOURCE_MANIFEST) gỡ khỏi cây, giữ ở tag `legacy-v1`.
