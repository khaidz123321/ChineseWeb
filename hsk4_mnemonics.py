# -*- coding: utf-8 -*-
"""
Official Radical Breakdown & Visual Memory Mnemonics for ALL 315 core words of 《HSK标准教程 4上》 (Units 1–10).
Every entry has:
  - radicals: clear per-character component/radical breakdown
  - vi: vivid, concise Vietnamese memory tip / story
  - zh: pure-Chinese concise component & memory hint (strictly ZERO Vietnamese chars for 中文 mode)
"""

CORE_MNEMONICS = {
    # ==================== BÀI 1 (33 từ) ====================
    "法律": {
        "radicals": "法 = 氵(nước) + 去(đi) · 律 = 彳(bước chân) + 聿(cây bút)",
        "vi": "Nước chảy phẳng lặng (氵) xóa bỏ điều xấu (去) là 法; từng bước chân (彳) theo ngòi bút ghi chép (聿) thành 律 — luật pháp công bằng.",
        "zh": "法：氵如水之平，去其不平；律：彳表行止，聿为笔录规则。",
    },
    "俩": {
        "radicals": "俩 = 亻(người) + 两(hai)",
        "vi": "Bộ nhân đứng (亻) ghép số hai (两) → chỉ đúng hai người (dùng thay 两个, không thêm 个 phía sau).",
        "zh": "亻+ 两：两个人合为一字，指“两人”。",
    },
    "印象": {
        "radicals": "印 = 爪(bàn tay ấn) + 卩(con dấu) · 象 = hình chú voi lớn",
        "vi": "Ấn con dấu (印) hình chú voi khổng lồ (象) vào tâm trí → khắc ghi ấn tượng sâu đậm.",
        "zh": "印：以手按节成印；象：形如大象，铭刻于心。",
    },
    "深": {
        "radicals": "深 = 氵(nước) + 穴(hang) + 木(gỗ)",
        "vi": "Nước (氵) đọng sâu trong hang tối (穴) phía trên gốc cây (木) → sâu thẳm, sâu sắc.",
        "zh": "氵+ 罙（穴木）：深渊水深，引申为程度深厚。",
    },
    "熟悉": {
        "radicals": "熟 = 孰(chín kỹ) + 灬(lửa) · 悉 = 采(phân biệt rõ) + 心(trái tim)",
        "vi": "Đun lửa (灬) cho chín kỹ (熟), rồi dùng cả tấm lòng (心) phân biệt tường tận (采) → quen thuộc nằm lòng.",
        "zh": "熟：火煮至熟；悉：用心辨析，了然于胸。",
    },
    "不仅": {
        "radicals": "不(không) · 仅 = 亻(người) + 又(bàn tay nắm)",
        "vi": "Một người (亻) giơ tay (又) giữ lại chút xíu thôi (仅), mà phía trước có 不 → không chỉ bấy nhiêu, còn hơn thế nữa!",
        "zh": "不 + 仅（亻+又）：不止于此，常与“而且/还”搭配。",
    },
    "性格": {
        "radicals": "性 = 忄(tâm) + 生(sinh ra) · 格 = 木(gỗ) + 各(mỗi cái riêng)",
        "vi": "Bản tâm trời sinh (忄+生) kết hợp khuôn gỗ riêng từng người (木+各) → tính cách mỗi người một vẻ.",
        "zh": "性：生来之忄（心）；格：木之方格，各具风范。",
    },
    "开玩笑": {
        "radicals": "开(mở) · 玩 = 王(ngọc) + 元(đầu) · 笑 = 竹(tre) + 夭(ngả người)",
        "vi": "Mở (开) trò vui như nghịch ngọc (玩), cười nghiêng ngả như cây tre (竹) rung gió (夭) → nói đùa, trêu chọc.",
        "zh": "笑：竹随风俯仰，宛如人笑弯腰；开玩笑即打趣。",
    },
    "从来": {
        "radicals": "从 = 人(người) + 人(người đi theo) · 来(đến)",
        "vi": "Hai người nối bước nhau (从) đi thẳng đến tận nay (来) → từ trước đến nay vẫn luôn như vậy.",
        "zh": "从：二人相随；来：延续至今，多用于否定句。",
    },
    "最好": {
        "radicals": "最 = 日(mặt trời) + 取(nắm lấy) · 好 = 女(mẹ) + 子(con)",
        "vi": "Vượt lên trên cả mặt trời để nắm lấy (最) điều ấm áp như mẹ ôm con (好) → tốt nhất, hay nhất.",
        "zh": "最：冒上夺先，居于第一；好：女抱子为安好。",
    },
    "共同": {
        "radicals": "共 = 廿(hai mươi/cùng giơ tay) + 八(bát) · 同 = 冂(khung) + 一 + 口(miệng)",
        "vi": "Nhiều tay cùng nâng (共) dưới một mái nhà cùng chung tiếng nói (同) → chung, cùng nhau.",
        "zh": "共：双手齐举；同：众口齐声，齐心一致。",
    },
    "适合": {
        "radicals": "适 = 舌(lưỡi) + 辶(bước đi) · 合 = 人(mái) + 一 + 口(miệng)",
        "vi": "Bước đi (辶) ăn khớp từng lời nói (舌), nắp đậy vừa khít miệng hộp (合) → vừa vặn, phù hợp.",
        "zh": "适：辶表恰合；合：器盖相合，彼此契合。",
    },
    "幸福": {
        "radicals": "幸 = 土/干(vượt qua tai họa) · 福 = 礻(tế lễ) + 一 + 口 + 田(ruộng đất)",
        "vi": "Vượt qua gian khó (幸), lại được trời ban (礻) nhà cửa đầy đủ miệng ăn (一口) và ruộng vườn (田) → hạnh phúc trọn vẹn.",
        "zh": "幸：免祸得吉；福：礻表祈祷，一口田即衣食安康。",
    },
    "生活": {
        "radicals": "生(mầm cây mọc) · 活 = 氵(nước) + 舌(lưỡi/lưu chuyển)",
        "vi": "Cây xanh nảy mầm (生) nhờ nước mát chảy qua (氵+舌) → sinh sống, cuộc sống tươi mới mỗi ngày.",
        "zh": "生：草木破土；活：氵润舌动，生命运转不息。",
    },
    "刚": {
        "radicals": "刚 = 冈(sườn núi) + 刂(dao đứng)",
        "vi": "Con dao sắc (刂) chặt lên đỉnh núi đá (冈) vừa nghe tiếng 'cang!' → vừa mới tức thì, cũng mang nghĩa cứng cỏi.",
        "zh": "冈（声）+ 刂（形）：刀刻硬物，引申“刚刚”。",
    },
    "浪漫": {
        "radicals": "浪 = 氵(nước) + 良(lành/đẹp) · 漫 = 氵(nước) + 曼(lan rộng)",
        "vi": "Hai bên đều có nước (氵): sóng đẹp cuộn trào (浪) và tràn ngập muôn nơi (漫) → tình yêu lãng mạn dạt dào.",
        "zh": "浪与漫皆从氵：水波舒展漫溢，充满诗意。",
    },
    "够": {
        "radicals": "够 = 句(câu/khớp) + 多(nhiều)",
        "vi": "Nói đủ trọn câu (句) với số lượng thật nhiều (多) → đầy đủ, dư dả rồi.",
        "zh": "句（声）+ 多（形）：数量众多，已达足量。",
    },
    "缺点": {
        "radicals": "缺 = 缶(bình gốm) + 夬(nứt mẻ) · 点 = 占 + 灬(lấm chấm lửa)",
        "vi": "Cái bình gốm (缶) bị nứt mẻ một góc (夬) tạo thành vết chấm (点) nhỏ → khuyết điểm, điểm yếu.",
        "zh": "缺：陶器破损（缶+夬）；点：细小之处，即不足。",
    },
    "接受": {
        "radicals": "接 = 扌(tay) + 妾 · 受 = 爫(tay trên) + 冖 + 又(tay dưới)",
        "vi": "Một bàn tay chìa ra đón (扌 trong 接), hai bàn tay trên dưới (爫 và 又) cùng trân trọng đón nhận (受) → tiếp nhận, chấp nhận.",
        "zh": "接：以手相迎；受：上下两手相递，欣然接纳。",
    },
    "羡慕": {
        "radicals": "羡 = 羊(dê ngon) + 次(nhỏ dãi) · 慕 = 莫 + 心(lòng mong)",
        "vi": "Nhìn con dê béo (羊) mà thèm nhỏ dãi (次 = 氵+欠), trong lòng (心) cứ ngày đêm hướng tới (莫) → ngưỡng mộ, ghen tỵ đáng yêu.",
        "zh": "羡：见羊垂涎；慕：心（小字底）向往之。",
    },
    "爱情": {
        "radicals": "爱 = 爫 + 冖 + 友(bạn bè che chở) · 情 = 忄(tâm) + 青(xanh tươi)",
        "vi": "Che chở nhau như người bạn tri kỷ (友 dưới 爫+冖) và giữ tấm lòng (忄) luôn xanh tươi (青) → tình yêu bền lâu.",
        "zh": "爱：心怀友爱；情：忄中青翠，情感常新。",
    },
    "星星": {
        "radicals": "星 = 日(mặt trời) + 生(sinh ra)",
        "vi": "Như vô số mặt trời nhỏ (日) sinh ra (生) trên bầu trời đêm → những ngôi sao lấp lánh.",
        "zh": "日 + 生：夜空生出无数小日，闪闪发光。",
    },
    "即使": {
        "radicals": "即 = 良 + 卩(người ngồi ăn) · 使 = 亻(người) + 吏(sai khiến)",
        "vi": "Cho dù người (亻) có sai khiến hay tình huống lập tức xảy đến (即) đi nữa → cho dù, ngay cả khi.",
        "zh": "即（立即）+ 使（假使）：表假设让步，常配“也”。",
    },
    "加班": {
        "radicals": "加 = 力(sức) + 口(miệng) · 班 = 王 + 刂(chia ngọc) + 王",
        "vi": "Dùng thêm sức lực (力) và lời nói (口) vào ca kíp đã chia đều (班) → tăng ca, làm thêm giờ.",
        "zh": "加：力上添口；班：分玉成班，即增加工作时段。",
    },
    "亮": {
        "radicals": "亮 = 亠 + 口 + 冖 + 几(mái nhà cao sáng)",
        "vi": "Ngọn đèn trên lầu cao (亠+口+冖) chiếu rọi xuống dưới (几) → sáng rực, rõ nét.",
        "zh": "形似高台燃灯，光芒四照，明亮清晰。",
    },
    "感动": {
        "radicals": "感 = 咸 + 心(trái tim) · 动 = 云(mây) + 力(sức)",
        "vi": "Cả trái tim (心) bị chạm tới trọn vẹn (咸 = tất cả) khiến lòng như mây bay (云) rung động mạnh (力) → cảm động.",
        "zh": "感：咸（声）触心（形）；动：以力推云，触动心灵。",
    },
    "自然": {
        "radicals": "自(bản thân/mũi) · 然 = 月(thịt) + 犬(chó) + 灬(lửa)",
        "vi": "Cứ để mọi thứ tự nhiên như chính nó (自), nướng thịt bên bếp lửa ấm (然) → thiên nhiên; tự nhiên, tất nhiên.",
        "zh": "自：原本自身；然：如此这样，顺其本然。",
    },
    "原因": {
        "radicals": "原 = 厂(vách đá) + 白 + 小(suối nhỏ) · 因 = 囗(khung) + 大(người nằm)",
        "vi": "Lần về tận vách đá nơi dòng suối nhỏ chảy ra (原) và người nằm bên trong khung (因) → nguyên nhân gốc rễ.",
        "zh": "原：崖下泉源；因：大在口内，追溯由来。",
    },
    "互相": {
        "radicals": "互(hai móc khóa vào nhau) · 相 = 木(cây) + 目(mắt)",
        "vi": "Hai bàn tay móc chặt lấy nhau (互), đôi mắt (目) nhìn kỹ thân cây đối diện (木) → lẫn nhau, qua lại.",
        "zh": "互：上下相勾；相：目视木，彼此观照。",
    },
    "吸引": {
        "radicals": "吸 = 口(miệng) + 及(vươn tới) · 引 = 弓(cây cung) + 丨(dây kéo)",
        "vi": "Mở miệng hít mạnh vươn tới (吸) rồi kéo căng dây cung (引) → thu hút, lôi cuốn mạnh mẽ.",
        "zh": "吸：口入气息；引：拉弓伸张，牵动人心。",
    },
    "幽默": {
        "radicals": "幽 = 山(núi) + 幺 + 幺(sợi tơ ẩn) · 默 = 黑(đen) + 犬(chó)",
        "vi": "Ý tứ sâu kín trong núi nhỏ (幽) pha nét thầm lặng tinh tế như chú chó đen (默) → hài hước ý nhị (mượn âm 'humor').",
        "zh": "译自英文 humor；幽为隐微，默为沉静，含蓄风趣。",
    },
    "脾气": {
        "radicals": "脾 = 月(thịt/cơ thể) + 卑(thấp/lách) · 气(hơi thở/khí)",
        "vi": "Cơ quan trong bụng (月) sinh ra luồng khí bốc lên (气) → tính khí, nóng nảy hay hiền hòa.",
        "zh": "脾：月（肉）表脏腑；气：情绪之气，合指性情。",
    },
    "夫妻": {
        "radicals": "夫 = 大(người lớn) + 一(trâm cài tóc) · 妻 = 女(phụ nữ) + 彐(tay cầm giữ)",
        "vi": "Người đàn ông trưởng thành cài trâm (夫) sánh đôi cùng người phụ nữ đảm đang giữ nhà (妻) → vợ chồng.",
        "zh": "夫：大人加簪；妻：女持家事，结发伴侣。",
    },

    # ==================== BÀI 2 (31 từ) ====================
    "适应": {
        "radicals": "适 = 舌 + 辶(bước đi) · 应 = 广(mái nhà) + 乚/心(đáp lại)",
        "vi": "Bước chân (辶) hòa hợp lời nói (舌), lòng mở dưới mái nhà mới (广) → thích nghi dễ dàng.",
        "zh": "适：恰当合适；应：顺应回应，融入新境。",
    },
    "交": {
        "radicals": "交 = 亠 + 父(hai chân bắt chéo)",
        "vi": "Hình hai người bắt chéo tay chân trao đổi cho nhau → giao lưu, kết bạn (交朋友), nộp.",
        "zh": "象人双腿交叉之形，引申为结交、交付。",
    },
    "平时": {
        "radicals": "平(phẳng lặng) · 时 = 日(mặt trời) + 寸(thước đo)",
        "vi": "Những ngày mặt trời đi đều đặn (时) phẳng lặng không sóng gió (平) → ngày thường, bình thường.",
        "zh": "平：平稳日常；时：日升日落，指平常时候。",
    },
    "逛": {
        "radicals": "逛 = 辶(đi bộ) + 狂(thả lỏng, tự do)",
        "vi": "Rảo bước đi bộ (辶) thật tự do phóng khoáng (狂) chẳng vội vã → đi dạo, dạo phố (逛街).",
        "zh": "辶（行走）+ 狂（自在）：闲散漫步游览。",
    },
    "短信": {
        "radicals": "短 = 矢(mũi tên) + 豆(đậu) · 信 = 亻(người) + 言(lời nói)",
        "vi": "Lời nhắn của người ta (亻+言) cô đọng ngắn gọn như mũi tên nhỏ (短) → tin nhắn SMS.",
        "zh": "短：篇幅简短；信：人言成信，即短消息。",
    },
    "正好": {
        "radicals": "正(ngay thẳng) · 好 = 女 + 子(tốt đẹp)",
        "vi": "Đặt đúng ngay vị trí thẳng thớm (正) và cực kỳ tốt đẹp (好) → vừa khéo, đúng lúc!",
        "zh": "正：不偏不差；好：恰当美满，恰逢其时。",
    },
    "聚会": {
        "radicals": "聚 = 取(tụ lấy) + 众(đám đông) · 会 = 人(mái) + 云(nói)",
        "vi": "Đông người cùng gom lại (聚) dưới một mái nhà trò chuyện (会) → tụ họp, họp lớp.",
        "zh": "聚：众人汇聚；会：相逢晤谈，团聚一堂。",
    },
    "联系": {
        "radicals": "联 = 耳(tai) + 关(nối liền) · 系 = 丿 + 糸(sợi tơ)",
        "vi": "Lắng tai (耳) gắn kết bền chặt (关) như nối bằng sợi tơ dài (糸) → liên lạc, kết nối.",
        "zh": "联：耳相并接；系：丝线相连，保持往来。",
    },
    "差不多": {
        "radicals": "差 = 羊 + 工(lệch chút) · 不(không) · 多(nhiều)",
        "vi": "Độ chênh lệch (差) chẳng (不) nhiều (多) chút nào → xấp xỉ, gần giống nhau.",
        "zh": "字面即“相差不大”，表示接近或相似。",
    },
    "专门": {
        "radicals": "专(xoay tròn tập trung) · 门(cánh cửa)",
        "vi": "Tập trung toàn bộ vào duy nhất (专) một cánh cửa (门) → chuyên biệt, đặc biệt làm riêng.",
        "zh": "专：一心一意；门：专攻一门，特意为之。",
    },
    "毕业": {
        "radicals": "毕 = 比 + 十(hoàn tất) · 业(nghề nghiệp/việc học)",
        "vi": "Hoàn thành trọn vẹn (毕) một chặng đường học hành (业) → tốt nghiệp ra trường.",
        "zh": "毕：全部完毕；业：学业完成，踏入新程。",
    },
    "麻烦": {
        "radicals": "麻 = 广 + 林(cây gai rối) · 烦 = 火(lửa) + 页(cái đầu)",
        "vi": "Trong nhà chất đầy sợi gai rối bời (麻), trên đầu lại nóng như lửa đốt (烦) → phiền phức, làm phiền.",
        "zh": "麻：纷乱如麻；烦：头火躁热，劳神费事。",
    },
    "好像": {
        "radicals": "好(tốt/rất) · 像 = 亻(người) + 象(con voi/hình dáng)",
        "vi": "Trông dáng vẻ người ta (亻+象) giống hệt như thật (好) → dường như, giống như.",
        "zh": "像：亻+象，宛若形似；好像表推测或比喻。",
    },
    "重新": {
        "radicals": "重(lặp lại lần nữa) · 新 = 亲 + 斤(cái rìu chặt gỗ mới)",
        "vi": "Lặp lại từ đầu (重) cho thật mới tinh như vừa đẽo gỗ bằng rìu (新) → làm lại từ đầu.",
        "zh": "重（chóng，再一次）+ 新：从头再做一遍。",
    },
    "尽管": {
        "radicals": "尽 = 尸 + 冫(hết mực) · 管 = 竹(tre) + 官(cai quản)",
        "vi": "Dù có đi tới tận cùng (尽) để quản lý mọi thứ (管) → mặc dù (nhưng vẫn...).",
        "zh": "尽：极尽；管：即便如此，引出既成事实。",
    },
    "真正": {
        "radicals": "真(thật) · 正(ngay ngắn chuẩn xác)",
        "vi": "Vừa thật thà chân thành (真) vừa ngay thẳng chuẩn mực (正) → chân chính, thật sự.",
        "zh": "真：货真价实；正：端正不偏，真实无伪。",
    },
    "友谊": {
        "radicals": "友 = 又(tay) + 又(tay) · 谊 = 讠(lời nói) + 宜(nên/phù hợp)",
        "vi": "Hai bàn tay nắm chặt (友) trao nhau những lời nói chân tình vừa vặn (讠+宜) → tình bạn bền chặt.",
        "zh": "友：两手相交；谊：讠表言情相宜，情谊深厚。",
    },
    "丰富": {
        "radicals": "丰(cành lá sum suê) · 富 = 宀(mái nhà) + 一 + 口 + 田(ruộng)",
        "vi": "Cây cối mọc tốt tươi trĩu quả (丰), trong nhà đủ đầy lương thực ruộng vườn (富) → phong phú, dồi dào.",
        "zh": "丰：草木茂盛；富：屋内田广粮足，充实多样。",
    },
    "无聊": {
        "radicals": "无(không) · 聊 = 耳(tai) + 卯(mở rộng)",
        "vi": "Không có (无) ai ghé tai (耳) rỉ rả trò chuyện (聊) → nhàm chán, buồn tẻ.",
        "zh": "无 + 聊（耳听谈话）：无所寄托，觉得乏味。",
    },
    "讨厌": {
        "radicals": "讨 = 讠(lời) + 寸(thước) · 厌 = 厂(vách đá) + 犬(chó nằm lì)",
        "vi": "Lời nói châm chọc từng chút (讨) làm ai cũng chán ngán như chó nằm lì dưới vách đá (厌) → ghét, khó chịu.",
        "zh": "讨：惹人责求；厌：犬卧崖下，心生厌烦。",
    },
    "却": {
        "radicals": "却 = 去(đi) + 卩(con dấu/quỳ)",
        "vi": "Chân đã định quay đi (去) mà còn khựng lại đóng dấu (卩) quay ngược ý → thế mà lại (đứng sau chủ ngữ!).",
        "zh": "去 + 卩：转折副词，必放主语之后、动词之前。",
    },
    "周围": {
        "radicals": "周 = 冂 + 土 + 口(vòng tròn kín) · 围 = 囗(khung bao) + 韦(da buộc)",
        "vi": "Bao trọn một vòng chu vi (周) rồi quây khung kín bốn bề (囗+韦) → xung quanh.",
        "zh": "周：周遍四周；围：囗形环绕，周围环境。",
    },
    "交流": {
        "radicals": "交(giao thoa) · 流 = 氵(nước) + 㐬(chảy xiết)",
        "vi": "Giao thoa qua lại (交) trôi chảy như dòng nước nối liền (氵 trong 流) → giao lưu, trao đổi.",
        "zh": "交：互通；流：如水往来不息，彼此沟通。",
    },
    "理解": {
        "radicals": "理 = 王(ngọc) + 里(vân thớ) · 解 = 角(sừng) + 刀(dao) + 牛(bò)",
        "vi": "Soi rõ từng đường vân trong viên ngọc (理) rồi dùng dao tháo gỡ từng nút thắt (解) → thấu hiểu sâu sắc.",
        "zh": "理：顺玉之纹；解：以刀析角，透彻明白。",
    },
    "镜子": {
        "radicals": "镜 = 钅(kim loại) + 竟(hết/rõ) · 子(hậu tố)",
        "vi": "Tấm kim loại đồng mài bóng loáng (钅) soi rõ tường tận mọi thứ (竟) → chiếc gương.",
        "zh": "镜：钅表古铜镜，照见映像；子为名词后缀。",
    },
    "而": {
        "radicals": "而(hình chòm râu buông xuống / nối tiếp)",
        "vi": "Nét mềm nối liền hai vế như sợi râu buông tự nhiên → nối song song (简单而浪漫) hoặc đối chiếu ('còn... thì...').",
        "zh": "古象胡须形，今作连词，表并列或对比转折。",
    },
    "当": {
        "radicals": "当 = ⺌(ánh sáng) + 彐(bàn tay đón lấy)",
        "vi": "Đón lấy thời khắc trước mắt bằng cả hai tay (彐) → khi, lúc (当……时) hoặc làm/đảm nhiệm.",
        "zh": "表时间“在……时”，也可作动词“担任”。",
    },
    "困难": {
        "radicals": "困 = 囗(khung kín) + 木(cây) · 难 = 又(tay) + 隹(chim)",
        "vi": "Cái cây bị nhốt trong bốn bức tường (困), lại cố dùng tay bắt chim bay (难) → gian nan, khó khăn.",
        "zh": "困：木囚囗中；难：徒手抓鸟，处境艰辛。",
    },
    "及时": {
        "radicals": "及 = 人 + 又(tay chạm kịp) · 时 = 日 + 寸(thời điểm)",
        "vi": "Bàn tay (又) kịp nắm bắt ngay (及) đúng khoảnh khắc mặt trời (时) → kịp thời đúng lúc.",
        "zh": "及：赶上；时：时机，恰在需要时做到。",
    },
    "陪": {
        "radicals": "陪 = 阝(gò đất/bên cạnh) + 音(âm thanh/đứng nói)",
        "vi": "Luôn đứng kề bên cạnh (阝) lắng nghe và chia sẻ âm thanh (音) → đi cùng, ở bên bầu bạn.",
        "zh": "阝（形）+ 音/咅：相伴在侧，同行共处。",
    },
    "孤单": {
        "radicals": "孤 = 子(đứa trẻ) + 瓜(quả bầu lẻ) · 单(một mình)",
        "vi": "Đứa trẻ (子) ôm một quả dưa lẻ loi (瓜), chỉ có một mình (单) → cô đơn, lẻ bóng.",
        "zh": "孤：子立如瓜；单：独此一人，形单影只。",
    },

    # ==================== BÀI 3 (30 từ) ====================
    "挺": {
        "radicals": "挺 = 扌(bàn tay) + 廷(triều đình đứng thẳng)",
        "vi": "Dùng tay nâng thẳng lưng (扌) như vào chầu triều (廷) → khá là, rất (挺……的).",
        "zh": "扌（动作）+ 廷（直立）：挺立，口语表“很”。",
    },
    "紧张": {
        "radicals": "紧 = 臤 + 糸(dây kéo căng) · 张 = 弓(cung) + 长(kéo dài)",
        "vi": "Sợi dây buộc chặt cứng (糸 trong 紧) và cánh cung kéo căng hết cỡ (弓 trong 张) → hồi hộp, căng thẳng.",
        "zh": "紧：丝线绷紧；张：拉弓满弦，神经绷紧。",
    },
    "信心": {
        "radicals": "信 = 亻(người) + 言(lời) · 心(trái tim)",
        "vi": "Lời nói vững vàng đáng tin (信) đặt trọn trong trái tim (心) → lòng tự tin.",
        "zh": "信：人言可靠；心：内心笃定，相信自己。",
    },
    "能力": {
        "radicals": "能(chú gấu khỏe mạnh) · 力(sức lực)",
        "vi": "Khỏe như chú gấu (能) cộng thêm sức mạnh bền bỉ (力) → năng lực thực sự.",
        "zh": "能：古象健熊；力：筋骨之力，合指才干。",
    },
    "招聘": {
        "radicals": "招 = 扌(tay vẫy) + 召(gọi) · 聘 = 耳(lắng nghe) + 甹",
        "vi": "Vẫy tay mời gọi (招) và lắng nghe xem ai phù hợp nhất để đón về (聘) → tuyển dụng nhân sự.",
        "zh": "招：挥手延揽；聘：礼聘英才，招募员工。",
    },
    "提供": {
        "radicals": "提 = 扌(tay) + 是(nâng lên) · 供 = 亻(người) + 共(chung)",
        "vi": "Dùng tay nâng lên trao tặng (扌 trong 提) cùng nhau chia sẻ cho mọi người (亻+共) → cung cấp.",
        "zh": "提：手托举起；供：备好献上，供给资源。",
    },
    "负责": {
        "radicals": "负 = ⺈ + 贝(vác tiền/trọng trách) · 责 = 龶 + 贝(trách nhiệm)",
        "vi": "Cả hai chữ đều mang bộ 贝 (giá trị/việc hệ trọng): gánh vác trên vai (负) trách nhiệm rõ ràng (责) → phụ trách.",
        "zh": "负与责皆从贝：肩负重任，尽心担当。",
    },
    "本来": {
        "radicals": "本 = 木(cây) + 一(gốc rễ) · 来(đến)",
        "vi": "Vạch rõ ngay dưới gốc cây (本) vốn dĩ từ lúc mới tới (来) → vốn dĩ, ban đầu.",
        "zh": "本：木下根基；来：由来，表示原先打算。",
    },
    "应聘": {
        "radicals": "应 = 广 + 乚(đáp lời) · 聘 = 耳 + 甹(tuyển mời)",
        "vi": "Đáp lại (应) lời tuyển dụng mời chào (聘) của công ty → ứng tuyển xin việc.",
        "zh": "应（回应）+ 聘（招募）：主动参加面试求职。",
    },
    "材料": {
        "radicals": "材 = 木(gỗ) + 才(tài năng) · 料 = 米(gạo) + 斗(cái đấu đo)",
        "vi": "Gỗ tốt đủ tài (材) cộng thêm gạo đong đúng đấu (料) → tài liệu, hồ sơ hoặc nguyên liệu.",
        "zh": "材：有用之木；料：斗量之米，合指素材资料。",
    },
    "符合": {
        "radicals": "符 = 竹(thẻ tre) + 付(trao) · 合(vừa khít)",
        "vi": "Hai nửa thẻ tre cổ (竹) ghép lại khớp khít từng nét (合) → phù hợp, đáp ứng đúng chuẩn.",
        "zh": "符：竹契两半相合；合：严丝合缝，完全一致。",
    },
    "通知": {
        "radicals": "通 = 辶(đi suốt) + 甬(lối thông) · 知 = 矢(tên) + 口(miệng)",
        "vi": "Cho tin tức đi thông suốt mọi ngả (通) để miệng ai cũng rõ như mũi tên bắn trúng đích (知) → thông báo.",
        "zh": "通：畅达无阻；知：矢口相告，正式告知。",
    },
    "律师": {
        "radicals": "律 = 彳 + 聿(luật lệ) · 师 = 刂 + 巾(thầy cầm cờ)",
        "vi": "Người thầy tinh thông (师) từng điều khoản luật pháp (律) → luật sư.",
        "zh": "律：法令规章；师：专业之师，依法辩护。",
    },
    "专业": {
        "radicals": "专(chuyên sâu) · 业(sự nghiệp/ngành học)",
        "vi": "Tập trung chuyên sâu (专) vào một ngành học hay sự nghiệp (业) → chuyên ngành, chuyên nghiệp.",
        "zh": "专：精一不杂；业：学业职业，术业有专攻。",
    },
    "另外": {
        "radicals": "另 = 口(miệng) + 力(sức/tách ra) · 外 = 夕(đêm) + 卜(bói)",
        "vi": "Tách riêng sang một bên (另) phía ngoài nữa (外) → ngoài ra, thêm nữa.",
        "zh": "另：别外分出；外：此外其他，表补充。",
    },
    "收入": {
        "radicals": "收 = 丩 + 攵(tay thu hoạch) · 入(vào)",
        "vi": "Thu hoạch gom lại (收) rồi đưa chảy vào (入) túi → thu nhập.",
        "zh": "收：揽收汇聚；入：进账入库，指所得报酬。",
    },
    "咱们": {
        "radicals": "咱 = 口(miệng) + 自(mình) · 们 = 亻(người) + 门(cổng)",
        "vi": "Chính miệng mình (咱) gọi cả người đối diện vào cùng nhóm (们) → chúng mình (bao gồm cả người nghe!).",
        "zh": "咱：口自相称；们：复数，包含说话双方。",
    },
    "安排": {
        "radicals": "安 = 宀(mái nhà) + 女(phụ nữ) · 排 = 扌(tay) + 非(xếp hai hàng)",
        "vi": "Ổn thỏa êm ấm trong nhà (安), tay xếp đặt gọn gàng ngay hàng thẳng lối (排) → sắp xếp, bố trí.",
        "zh": "安：安顿妥当；排：手列有序，统筹规划。",
    },
    "首先": {
        "radicals": "首(cái đầu) · 先(đi trước)",
        "vi": "Đặt lên ngay vị trí cái đầu (首) bước đi trước tiên (先) → trước hết, đầu tiên.",
        "zh": "首：头居最前；先：迈步在前，列举第一。",
    },
    "正式": {
        "radicals": "正(ngay thẳng) · 式 = 弋 + 工(khuôn mẫu)",
        "vi": "Đúng chuẩn ngay thẳng (正) theo khuôn mẫu quy định (式) → chính thức, trang trọng.",
        "zh": "正：端正庄重；式：法度规式，合乎礼仪。",
    },
    "留": {
        "radicals": "留 = 卯(chốt giữ) + 田(mảnh ruộng)",
        "vi": "Đóng chốt giữ lại (卯) mảnh ruộng quen thuộc (田) → ở lại, để lại (留下印象).",
        "zh": "留：田上挽止，停驻不走或保存下来。",
    },
    "其次": {
        "radicals": "其(đại từ 'đó') · 次 = 冫(hai/lần) + 欠(xếp sau)",
        "vi": "Kế tiếp ngay sau (次) điều đầu tiên vừa nhắc (其) → thứ hai là, tiếp theo.",
        "zh": "其：前事之后；次：按顺序位列第二。",
    },
    "诚实": {
        "radicals": "诚 = 讠(lời) + 成(trọn vẹn) · 实 = 宀(nhà) + 头(đầy ắp)",
        "vi": "Lời nói luôn giữ trọn (诚), trong nhà không giả dối rỗng tuếch (实) → trung thực, chân thành.",
        "zh": "诚：言必成真；实：室内充实，表里如一。",
    },
    "改变": {
        "radicals": "改 = 己(mình) + 攵(tay sửa) · 变 = 亦 + 又(thay đổi)",
        "vi": "Tự tay sửa lại chính mình (己+攵) cho khác hẳn đi (变) → thay đổi, cải biến.",
        "zh": "改：修己纠偏；变：由旧转新，面貌焕然。",
    },
    "感觉": {
        "radicals": "感 = 咸 + 心(cảm nhận bằng tim) · 觉 = ⺌ + 冖 + 见(nhìn ra)",
        "vi": "Trái tim cảm nhận sâu sắc (感) và đôi mắt nhìn nhận rõ ràng (觉) → cảm giác, cảm thấy.",
        "zh": "感：心有所触；觉：心明眼见，切身体会。",
    },
    "判断": {
        "radicals": "判 = 半(chia đôi) + 刂(dao) · 断 = 继 + 斤(rìu chặt đứt)",
        "vi": "Dùng dao (刂) tách rạch ròi đúng sai (半), rồi lấy rìu (斤) dứt khoát quyết định (断) → phán đoán.",
        "zh": "判：以刀分半；断：斤断是非，果断裁定。",
    },
    "顾客": {
        "radicals": "顾 = 厄 + 页(quay đầu nhìn) · 客 = 宀(nhà) + 各(tới)",
        "vi": "Người khách quý từ nơi khác bước vào mái nhà (客) được ngoái nhìn chăm sóc (顾) → khách hàng.",
        "zh": "顾：回首眷顾；客：登门宾客，消费来宾。",
    },
    "准时": {
        "radicals": "准 = 冫 + 隹(chuẩn mực) · 时 = 日 + 寸(thời gian)",
        "vi": "Khớp chính xác tuyệt đối (准) với đồng hồ từng tấc thời gian (时) → đúng giờ.",
        "zh": "准：准确无误；时：约定时刻，分秒不差。",
    },
    "不管": {
        "radicals": "不(không) · 管 = 竹 + 官(bận tâm/quản)",
        "vi": "Không thèm bận tâm (不管) điều kiện thế nào, kết quả vẫn không đổi (luôn đi với 都/也!).",
        "zh": "无论何种条件皆不拘限，后句常配“都/也”。",
    },
    "与": {
        "radicals": "与(bàn tay trao đỡ nhau)",
        "vi": "Đôi tay đưa ra gắn kết hai bên (văn viết trang trọng thay cho 和 / 跟) → với, cùng.",
        "zh": "古象两手相授，书面语常代“和、跟”。",
    },

    # ==================== BÀI 4 (31 từ) ====================
    "提": {
        "radicals": "提 = 扌(bàn tay) + 是(đưa lên)",
        "vi": "Dùng bàn tay (扌) nhấc lên cao rõ ràng (是) → xách, nhắc tới (đề cập).",
        "zh": "扌（手）+ 是：向上举起，引申为提出、提及。",
    },
    "以为": {
        "radicals": "以(lấy/cho rằng) · 为(làm/là)",
        "vi": "Tự lấy ý mình cho là đúng (nhưng thực tế thường trái ngược!) → cứ tưởng là.",
        "zh": "主观认为如此，实际常与事实不符。",
    },
    "份": {
        "radicals": "份 = 亻(người) + 分(chia phần)",
        "vi": "Chia phần (分) trao tận tay từng người (亻) → bản, phần, suất (一份工作/一份材料).",
        "zh": "亻+ 分：按份划分，作工作、材料等量词。",
    },
    "完全": {
        "radicals": "完 = 宀(nhà) + 元(trọn vẹn) · 全 = 人(mái) + 王(ngọc)",
        "vi": "Mái nhà xây xong vẹn nguyên (完), bên trong giữ khối ngọc tròn đầy (全) → hoàn toàn.",
        "zh": "完：完好无缺；全：十全十美，百分之百。",
    },
    "赚": {
        "radicals": "赚 = 贝(tiền bạc) + 兼(gom thêm)",
        "vi": "Gom thêm được nhiều (兼) đồng tiền (贝) mang về → kiếm tiền (赚钱).",
        "zh": "贝（财）+ 兼（并得）：获利生财。",
    },
    "调查": {
        "radicals": "调 = 讠(lời) + 周(khắp nơi) · 查 = 木(gỗ) + 旦(mặt trời mọc)",
        "vi": "Hỏi han khắp một vòng (调) rồi kiểm tra sáng rõ từng gốc cây lúc bình minh (查) → điều tra, khảo sát.",
        "zh": "调：周遍询问；查：如木见旦，查明实情。",
    },
    "原来": {
        "radicals": "原(nguồn gốc) · 来(đến)",
        "vi": "Nhìn lại nguồn cội (原) hóa ra trước giờ vẫn là thế (来) → hóa ra là, ban đầu.",
        "zh": "原：本源；来：回溯真相，表恍然大悟。",
    },
    "计划": {
        "radicals": "计 = 讠(lời) + 十(đếm đủ) · 划 = 戈(vạch) + 刂(dao)",
        "vi": "Bàn tính đếm đủ con số (计) rồi vạch sẵn đường lối rạch ròi (划) → kế hoạch.",
        "zh": "计：计算谋划；划：以刀分界，定好方案。",
    },
    "提前": {
        "radicals": "提 = 扌(tay nâng) · 前 = 止 + 月 + 刂(tiến lên trước)",
        "vi": "Nhấc lịch lên (提) đẩy về phía trước (前) sớm hơn dự định → làm sớm hơn, trước thời hạn.",
        "zh": "将时间或安排移至原定节点之前。",
    },
    "保证": {
        "radicals": "保 = 亻(người) + 呆(ôm giữ con) · 证 = 讠(lời) + 正(chính xác)",
        "vi": "Ôm giữ chắc chắn như bảo vệ em bé (保) và lấy lời nói chuẩn xác làm bằng (证) → đảm bảo, cam đoan.",
        "zh": "保：护持守卫；证：言之确凿，立下承诺。",
    },
    "提醒": {
        "radicals": "提(nhấc lên) · 醒 = 酉(vò rượu) + 星(sao sáng)",
        "vi": "Khẽ kéo lên (提) làm người vừa say men (酉) chợt tỉnh táo như sao sáng (星) → nhắc nhở.",
        "zh": "提：拉引；醒：酒后复明，点醒他人勿忘。",
    },
    "乱": {
        "radicals": "乱 = 舌(lưỡi/cuộn tơ) + 乚(móc rối)",
        "vi": "Đầu dây rối quấn ngoằn ngoèo (乚) mà lời nói cứ chen nhau (舌) → lộn xộn, rối tung.",
        "zh": "象理丝纷乱之形，引申为杂乱、慌乱。",
    },
    "生意": {
        "radicals": "生(sinh sôi) · 意 = 立 + 日 + 心(ý tưởng)",
        "vi": "Suy nghĩ ý tưởng mới (意) để tiền bạc sinh sôi nảy nở (生) → việc kinh doanh, buôn bán.",
        "zh": "生：生财生机；意：经营之念，指买卖。",
    },
    "谈": {
        "radicals": "谈 = 讠(lời nói) + 炎(hai ngọn lửa ấm)",
        "vi": "Nói chuyện (讠) rôm rả ấm áp như ngồi quanh hai ngọn lửa hồng (炎) → trò chuyện, đàm phán.",
        "zh": "讠（言语）+ 炎（热烈）：畅叙交谈、洽谈。",
    },
    "并": {
        "radicals": "并(hai người đứng song song gắn kết)",
        "vi": "Đứng chặn ngay trước 不/没 để nhấn mạnh sự phủ định (并不容易 = thực ra CHẲNG hề dễ!).",
        "zh": "置于“不/没”前加强否定语气，纠正误解。",
    },
    "积累": {
        "radicals": "积 = 禾(lúa) + 只(gom) · 累 = 田(ruộng) + 糸(sợi tơ chồng)",
        "vi": "Gom từng bông lúa (禾) chất đầy, từng cuộn tơ trên ruộng (累) xếp chồng dần dần → tích lũy.",
        "zh": "积：禾谷堆聚；累：丝缕层叠，聚少成多。",
    },
    "经验": {
        "radicals": "经 = 纟(sợi dọc khung dệt) + 圣 · 验 = 马(ngựa) + 佥(thử)",
        "vi": "Đi qua từng sợi chỉ dài (经) và cưỡi ngựa đi thực tế kiểm chứng (验) → kinh nghiệm xương máu.",
        "zh": "经：亲身历遍；验：试马验证，实战所得。",
    },
    "一切": {
        "radicals": "一(một) · 切 = 七 + 刀(cắt gọn)",
        "vi": "Chém gọn một nhát dao (一切) bao trùm lấy tất cả chẳng sót thứ gì → mọi thứ, tất cả.",
        "zh": "一刀切尽，涵盖全部事物，无一遗漏。",
    },
    "按照": {
        "radicals": "按 = 扌(tay) + 安(đặt chắc) · 照 = 日 + 刀 + 口 + 灬(soi rọi)",
        "vi": "Đặt tay giữ vững (按) rồi soi đèn chiếu rõ từng bước (照) → dựa theo, làm đúng theo.",
        "zh": "按：依循；照：参照对照，严格依规。",
    },
    "成功": {
        "radicals": "成(đạt trọn vẹn) · 功 = 工(công sức) + 力(lực)",
        "vi": "Bỏ trọn công sức và nỗ lực (工+力 = 功) để hoàn thành viên mãn (成) → thành công.",
        "zh": "成：达成结果；功：用力做工，功成名就。",
    },
    "顺利": {
        "radicals": "顺 = 川(dòng sông) + 页(cái đầu) · 利 = 禾(lúa) + 刂(dao sắc)",
        "vi": "Xuôi dòng nước chảy (川) và cắt lúa ngọt lịm bằng liềm sắc (禾+刂) → thuận buồm xuôi gió, suôn sẻ.",
        "zh": "顺：顺水流淌；利：利刀收禾，毫无阻碍。",
    },
    "感谢": {
        "radicals": "感 = 咸 + 心(chạm tim) · 谢 = 讠(lời) + 射(bắn tới)",
        "vi": "Trái tim cảm nhận sâu (感) và gửi thẳng lời nói chân thành tới đối phương (谢) → cảm ơn.",
        "zh": "感：铭记于心；谢：以言致意，衷心道谢。",
    },
    "消息": {
        "radicals": "消 = 氵(nước) + 肖(rút/tiêu) · 息 = 自(mũi) + 心(thở)",
        "vi": "Nước lên rồi rút (消), hơi thở vào rồi ra (息) — tin tức mới nhất luôn thay đổi từng giờ → tin tức.",
        "zh": "消：退去；息：生出，盈虚动静即为信息。",
    },
    "按时": {
        "radicals": "按 = 扌 + 安(đúng chuẩn) · 时 = 日 + 寸(giờ)",
        "vi": "Bám chặt đúng khung giờ quy định (按+时) → đúng hạn, đúng giờ (按时完成).",
        "zh": "按照约定时间执行，不拖延不逾期。",
    },
    "奖金": {
        "radicals": "奖 = 将 + 大(khen thưởng) · 金(vàng/tiền)",
        "vi": "Phần thưởng lớn tôn vinh (奖) bằng hiện kim (金) → tiền thưởng.",
        "zh": "奖：嘉奖鼓励；金：金钱奖励，酬谢佳绩。",
    },
    "工资": {
        "radicals": "工(công việc) · 资 = 次 + 贝(tiền bạc)",
        "vi": "Tiền bạc (贝) trả đều theo từng lượt công sức lao động (工) → tiền lương.",
        "zh": "工：劳动付出；资：贝表钱财，按工领薪。",
    },
    "方法": {
        "radicals": "方(phương hướng vuông vức) · 法(luật/phép)",
        "vi": "Có phương hướng rõ ràng (方) và cách thức hợp quy luật (法) → phương pháp.",
        "zh": "方：方向准则；法：途径规法，处事门道。",
    },
    "知识": {
        "radicals": "知 = 矢 + 口(hiểu biết) · 识 = 讠(lời) + 只(nhận ra)",
        "vi": "Mũi tên trúng đích lời hay (知) cộng với nhận diện tường tận mọi điều (识) → tri thức, kiến thức.",
        "zh": "知：明晓；识：辨认记取，学问见识。",
    },
    "不得不": {
        "radicals": "不(không) · 得(có thể) · 不(không)",
        "vi": "Không thể nào không làm (hai lần 不 phủ định = bắt buộc phải làm vì hoàn cảnh!) → đành phải.",
        "zh": "双重否定表被迫无奈，只能这么做。",
    },
    "甚至": {
        "radicals": "甚(hết mức) · 至(chạm tới)",
        "vi": "Đi quá mức thông thường (甚) chạm tới điểm cực đoan nhất (至) → thậm chí (đến mức...).",
        "zh": "甚：过甚；至：到达极端，表递进强调。",
    },
    "责任": {
        "radicals": "责 = 龶 + 贝(bổn phận) · 任 = 亻(người) + 壬(gánh nặng)",
        "vi": "Món nợ công việc đáng giá (责) đặt trên vai người gánh vác (亻+壬 = 任) → trách nhiệm.",
        "zh": "责：应尽义务；任：人负重担，担当使命。",
    },

    # ==================== BÀI 5 (34 từ) ====================
    "家具": {
        "radicals": "家 = 宀(mái nhà) + 豕(heo) · 具 = 目 + 一 + 八(đồ dùng)",
        "vi": "Mọi đồ dùng thiết yếu (具) kê gọn bên trong mái nhà (家) → đồ nội thất.",
        "zh": "家：居室；具：器用物件，室内陈设。",
    },
    "沙发": {
        "radicals": "沙 = 氵 + 少(cát) · 发(phát/mái tóc)",
        "vi": "Phiên âm từ tiếng Anh 'sofa' — ngồi êm ái lún nhẹ như nằm trên cát mịn (沙) → ghế sofa.",
        "zh": "音译自英文 sofa，柔软舒适的客厅座椅。",
    },
    "打折": {
        "radicals": "打 = 扌(tay đánh) · 折 = 扌(tay) + 斤(rìu bẻ đôi)",
        "vi": "Dùng rìu (斤) chặt giảm bớt phần giá gốc xuống (折) → giảm giá (lưu ý: 打八折 = giảm 20%, trả 80%!).",
        "zh": "折：折扣减价；打八折即按原价 80% 付款。",
    },
    "价格": {
        "radicals": "价 = 亻 + 介(giá trị) · 格 = 木 + 各(mức chuẩn)",
        "vi": "Mức tiền người ta định ra (亻+介) rõ từng ô chuẩn mực (木+各) → giá cả.",
        "zh": "价：货值多少；格：等级标准，售卖标价。",
    },
    "质量": {
        "radicals": "质 = 厂 + 十 + 贝(bản chất thật) · 量 = 日 + 里(đo lường)",
        "vi": "Bản chất quý giá bên trong (贝 trong 质) cân đo kỹ càng (量) → chất lượng.",
        "zh": "质：内在品质；量：衡量标准，优劣程度。",
    },
    "肯定": {
        "radicals": "肯 = 止 + 月(chắc chắn) · 定 = 宀(nhà) + 正(cố định)",
        "vi": "Vững chắc gật đầu (肯) đóng khung cố định dưới mái nhà (宀+正) → chắc chắn, nhất định.",
        "zh": "肯：许可笃定；定：稳固不变，毫无疑问。",
    },
    "流行": {
        "radicals": "流 = 氵 + 㐬(chảy lan) · 行 = 彳 + 亍(ngã tư đi lại)",
        "vi": "Lan tỏa nhanh như nước chảy (流) đi khắp mọi ngã tư đường phố (行) → thịnh hành, đang mốt.",
        "zh": "流：流传扩散；行：通行大众，风靡一时。",
    },
    "顺便": {
        "radicals": "顺(thuận chiều) · 便 = 亻(người) + 更(tiện lợi)",
        "vi": "Đi thuận đường (顺) tiện tay làm luôn giúp người khác đỡ tốn công (便) → nhân tiện, tiện thể.",
        "zh": "顺：顺路；便：便利省事，附带一做。",
    },
    "台": {
        "radicals": "台 = 厶 + 口(bệ cao)",
        "vi": "Nền bệ vững chắc đặt máy móc lớn (一台冰箱、一台洗衣机) → lượng từ 'chiếc/máy' cho điện máy.",
        "zh": "底座平稳之形，作电视、冰箱、洗衣机量词。",
    },
    "光": {
        "radicals": "光 = ⺌(tia sáng) + 兀(người đội lửa)",
        "vi": "Tỏa sáng trên đầu (光), đồng thời là phó từ HSK 4 nghĩa 'chỉ riêng/chỉ mỗi' (光买沙发就花了两千多!).",
        "zh": "本义光芒；副词表示“仅、单单”。",
    },
    "实在": {
        "radicals": "实 = 宀 + 头(thật, đầy đặn) · 在(hiện hữu)",
        "vi": "Đầy đặn chân thật (实) và hiện diện rõ rệt ngay trước mắt (在) → thật sự là, quá đỗi (实在太贵了).",
        "zh": "实：真实诚恳；在：客观存在，亦表“确实”。",
    },
    "制冷": {
        "radicals": "制 = 刀(cắt tạo ra) · 冷 = 冫(băng) + 令",
        "vi": "Chế tạo (制) ra hơi lạnh mát như băng đá (冫 trong 冷) → làm lạnh (chức năng tủ lạnh/điều hòa).",
        "zh": "制：制造调节；冷：冫表寒冰，降温冷藏。",
    },
    "效果": {
        "radicals": "效 = 交 + 攵(tác động) · 果 = 田 + 木(trái ngọt)",
        "vi": "Hành động bỏ công sức (攵 trong 效) sinh ra trái ngọt trên cây (果) → hiệu quả.",
        "zh": "效：功用；果：果实成效，实际作用。",
    },
    "现金": {
        "radicals": "现 = 王 + 见(hiện ra trước mắt) · 金(tiền)",
        "vi": "Đồng tiền (金) hiện hữu ngay trong tay có thể rút ra xem (现) → tiền mặt.",
        "zh": "现：即时可见；金：货币，纸币硬币。",
    },
    "冰箱": {
        "radicals": "冰 = 冫(băng) + 水(nước) · 箱 = 竹 + 相(cái thùng)",
        "vi": "Cái thùng kín (箱) giữ nước đóng băng lạnh giá (冰) bên trong → tủ lạnh.",
        "zh": "冰：寒冰；箱：竹木盛器，保鲜冷藏柜。",
    },
    "信用卡": {
        "radicals": "信(tin tưởng) · 用(dùng) · 卡 = 上 + 下(thẻ kẹp)",
        "vi": "Chiếc thẻ (卡) dùng (用) nhờ chữ Tín ngân hàng (信) quẹt trước trả sau → thẻ tín dụng.",
        "zh": "凭个人信用先行消费的卡片，免带现金。",
    },
    "邀请": {
        "radicals": "邀 = 辶 + 敫(gọi bước lại) · 请 = 讠 + 青(lời lịch sự)",
        "vi": "Bước ra cổng đón mời (邀) bằng lời nói lịch sự ân cần (请) → trân trọng mời.",
        "zh": "邀：招迎相约；请：礼貌言请，盛情相邀。",
    },
    "葡萄": {
        "radicals": "葡/萄 đều có bộ 艹(cỏ/dây leo) bên trên",
        "vi": "Cả hai chữ đều đội mũ cỏ cây (艹) vì mọc thành từng chùm trên giàn dây leo → quả nho.",
        "zh": "二字皆从艹，藤蔓植物，果实成串。",
    },
    "葡萄酒": {
        "radicals": "葡萄(nho) · 酒 = 氵(nước) + 酉(vò ủ men)",
        "vi": "Chùm nho tươi (葡萄) đem ủ men trong bình vò (酉) thành dòng nước thơm (氵) → rượu vang.",
        "zh": "酒：氵+酉（酒器），以葡萄酿制之酒。",
    },
    "艺术": {
        "radicals": "艺 = 艹 + 乙(mầm tay khéo) · 术 = 木 + 丶(kỹ nghệ)",
        "vi": "Vun trồng mầm khéo léo (艺) rèn giũa thành kỹ xảo điêu luyện (术) → nghệ thuật.",
        "zh": "艺：才艺美学；术：技艺方法，审美品格。",
    },
    "广告": {
        "radicals": "广 = mái rộng lớn · 告 = 牛 + 口(rao lớn)",
        "vi": "Mở rộng khắp nơi (广) cất tiếng rao thông báo cho mọi người (告) → quảng cáo.",
        "zh": "广：广泛传播；告：口头告知，广而告之。",
    },
    "味道": {
        "radicals": "味 = 口(miệng) + 未(nếm chưa hết) · 道 = 首 + 辶(đường/hương)",
        "vi": "Đưa vào miệng (口) nếm kỹ (未) thấy hương vị lan tỏa dài lâu (道) → hương vị.",
        "zh": "味：口尝百味；道：余韵之道，气味口感。",
    },
    "优点": {
        "radicals": "优 = 亻(người) + 尤(vượt trội) · 点(điểm nhỏ)",
        "vi": "Điểm (点) nổi bật vượt trội hơn người thường (亻+尤 = 优) → ưu điểm.",
        "zh": "优：优异出众；点：长处特点，闪光之处。",
    },
    "实际": {
        "radicals": "实 = 宀 + 头(thực chất) · 际 = 阝 + 示(ranh giới/dịp)",
        "vi": "Chạm đúng vào thực chất (实) và ranh giới thực tế ngoài đời (际) → thực tế.",
        "zh": "实：真实不虚；际：现实境遇，客观情况。",
    },
    "考虑": {
        "radicals": "考 = 老 + 丂(suy xét già dặn) · 虑 = 虍 + 思(nghĩ sâu bằng tâm)",
        "vi": "Suy xét chín chắn như người lớn tuổi (考), trăn trở sâu xa trong lòng (心 dưới 思 trong 虑) → cân nhắc, suy nghĩ.",
        "zh": "考：仔细推敲；虑：用心（心）思量，权衡周全。",
    },
    "标准": {
        "radicals": "标 = 木(cột mốc) + 示(báo hiệu) · 准 = 冫 + 隹(chính xác)",
        "vi": "Cắm cây cột gỗ làm mốc (标) và đo mực nước thăng bằng thật chuẩn (准) → tiêu chuẩn.",
        "zh": "标：标志尺度；准：水准精确，衡量准则。",
    },
    "样子": {
        "radicals": "样 = 木(gỗ) + 羊(đẹp/mẫu) · 子(hậu tố)",
        "vi": "Đẽo mảnh gỗ (木) tạo thành khuôn mẫu đẹp như con dê (羊) → kiểu dáng, bộ dạng.",
        "zh": "样：木制范式；子：后缀，外观形态。",
    },
    "年龄": {
        "radicals": "年(mùa lúa gặt/năm) · 龄 = 齿(răng) + 令(đếm)",
        "vi": "Đếm qua từng năm mùa lúa (年) và xem hàm răng trưởng thành (齿 trong 龄) → tuổi tác.",
        "zh": "年：岁数；龄：齿表年龄（如马看牙口）。",
    },
    "浪费": {
        "radicals": "浪 = 氵(sóng nước) + 良 · 费 = 弗 + 贝(chi tiền)",
        "vi": "Tiền bạc (贝) trôi tuột ra ngoài như sóng nước chảy mất hút (浪) → lãng phí.",
        "zh": "浪：如水无节流失；费：耗损钱财（贝）。",
    },
    "购物": {
        "radicals": "购 = 贝(tiền) + 勾(móc kéo) · 物 = 牛 + 勿(đồ vật)",
        "vi": "Dùng tiền bạc (贝) rước lấy (勾) đủ thứ hàng hóa vật phẩm (物) về nhà → mua sắm.",
        "zh": "购：贝（财）买进；物：物品商品，即买东西。",
    },
    "尤其": {
        "radicals": "尤(vượt hẳn lên) · 其(trong số đó)",
        "vi": "Vượt trội nhất (尤) nằm trong nhóm ấy (其) → đặc biệt là, nhất là (phải có vế tổng thể đứng trước!).",
        "zh": "尤：格外突出；其：同类之中，更进一步。",
    },
    "受到": {
        "radicals": "受 = 爫 + 冖 + 又(đón nhận) · 到(chạm tới)",
        "vi": "Tác động đi thẳng tới nơi (到) và hứng trọn bằng cả hai tay (受) → nhận được, chịu ảnh hưởng (受到欢迎/影响).",
        "zh": "承受或获得某种影响、欢迎、表扬。",
    },
    "任何": {
        "radicals": "任 = 亻 + 壬(mặc sức) · 何 = 亻 + 可(gì/nào)",
        "vi": "Mặc sức tùy chọn (任) bất kỳ cái nào (何) → bất cứ, bất kỳ.",
        "zh": "任：随意不限；何：疑问泛指，不论哪一个。",
    },
    "寄": {
        "radicals": "寄 = 宀(mái nhà) + 奇(lạ/gửi nhờ)",
        "vi": "Đặt gói đồ dưới mái nhà (宀) nhờ người đưa tới chốn xa lạ (奇) → gửi (thư/bưu kiện).",
        "zh": "宀（屋檐）+ 奇（声）：托付邮递送往他处。",
    },

    # ==================== BÀI 6 (33 từ) ====================
    "果汁": {
        "radicals": "果 = 田 + 木(quả trên cây) · 汁 = 氵(nước) + 十(đủ đầy)",
        "vi": "Quả chín mọng (果) ép ra dòng nước ngọt đậm đà (氵 trong 汁) → nước ép trái cây.",
        "zh": "果：果实；汁：氵表液汁，即鲜榨水果汁。",
    },
    "售货员": {
        "radicals": "售 = 隹 + 口(rao bán) · 货 = 化 + 贝(hàng hóa) · 员(nhân viên)",
        "vi": "Người (员) cất tiếng rao bán (售) những món hàng trao đổi bằng tiền (货) → nhân viên bán hàng.",
        "zh": "售：口呼卖货；货：贝表商品；员：从业人员。",
    },
    "袜子": {
        "radicals": "袜 = 衤(áo/vải) + 末(đầu mút/cuối chân) · 子(hậu tố)",
        "vi": "Mảnh vải dệt (衤) bọc ở tận phần cuối cơ thể (末 = bàn chân) → đôi tất, vớ.",
        "zh": "衤（衣物）+ 末（足端）：穿在脚上的针织品。",
    },
    "打扰": {
        "radicals": "打 = 扌(tay) · 扰 = 扌(tay) + 尤(rối)",
        "vi": "Cả hai chữ đều mang bộ tay (扌): thò tay làm rối công việc người khác → làm phiền, quấy rầy.",
        "zh": "二字皆从扌：惊动干扰他人正常事务。",
    },
    "竟然": {
        "radicals": "竟 = 立 + 音/儿(kết cuộc bất ngờ) · 然(như thế)",
        "vi": "Tới phút chót (竟) thế mà lại xảy ra (然) điều ngoài sức tưởng tượng → thế mà lại, chẳng ngờ.",
        "zh": "竟：出乎意料；然：居然如此，表惊讶。",
    },
    "西红柿": {
        "radicals": "西(phương Tây) · 红(màu đỏ) · 柿 = 木(cây) + 市(chợ)",
        "vi": "Quả hồng chín đỏ (红柿) du nhập từ phương Tây (西) bán khắp chợ (市) → quả cà chua.",
        "zh": "源自西域、色红似柿之果蔬，即番茄。",
    },
    "百分之百": {
        "radicals": "百(trăm) · 分(chia phần) · 之(của) · 百(trăm)",
        "vi": "100 phần trên tổng số 100 phần → 100%, chắc chắn tuyệt đối (công thức phân số: A 分之 B = B/A!).",
        "zh": "中文分数表达“分母+分之+分子”，即 100%。",
    },
    "倍": {
        "radicals": "倍 = 亻(người) + 咅(thêm chồng lên)",
        "vi": "Người cộng thêm đúng một phần y hệt nữa → gấp bội, gấp mấy lần (两倍 = gấp đôi).",
        "zh": "亻+ 咅：加倍叠加，表示数量倍数。",
    },
    "皮肤": {
        "radicals": "皮(da) · 肤 = 月(thịt/cơ thể) + 夫",
        "vi": "Lớp màng bọc ngoài (皮) che chở phần cơ thịt (月 trong 肤) → làn da.",
        "zh": "皮：表层；肤：月（肉）表肌表，合指皮肤。",
    },
    "好处": {
        "radicals": "好 = 女 + 子(tốt đẹp) · 处 = 夂 + 卜(nơi/mặt)",
        "vi": "Những điểm tốt đẹp (好) có thể thấy rõ ở nơi này (处) → lợi ích, ưu điểm.",
        "zh": "有益之处，对身心或事情产生的正面作用。",
    },
    "尝": {
        "radicals": "尝 = ⺌ + 冖 + 云(mở miệng thử vị)",
        "vi": "Đưa một chút nhỏ xíu (⺌) vào miệng thử (尝) → nếm thử món ăn.",
        "zh": "口试滋味，也可引申为品尝、体验。",
    },
    "轻": {
        "radicals": "轻 = 车(xe) + 圣(nhẹ/gọn)",
        "vi": "Chiếc xe (车) chạy bon bon chẳng nặng nề chút nào → nhẹ (cân nặng) hoặc nhẹ nhàng.",
        "zh": "车（形）+ 圣（声）：车轻行快，重量小。",
    },
    "方面": {
        "radicals": "方(hướng/phía) · 面(gương mặt/mặt phẳng)",
        "vi": "Một hướng (方) hay một mặt (面) của vấn đề → phương diện, mặt (各方面 = các mặt).",
        "zh": "事物的某一侧面或角度，常说“各方面”。",
    },
    "值得": {
        "radicals": "值 = 亻 + 直(giá trị thẳng) · 得 = 彳 + 旦 + 寸(nhận được)",
        "vi": "Đúng với giá trị thật (值) thứ mình bỏ công nhận được (得) → đáng giá, xứng đáng (值得+V).",
        "zh": "值：价钱相当；得：有所收获，值得去做。",
    },
    "活动": {
        "radicals": "活 = 氵 + 舌(linh hoạt) · 动 = 云 + 力(vận động)",
        "vi": "Nước chảy sinh động (活) hòa cùng sức mạnh chuyển động (动) → hoạt động, sự kiện.",
        "zh": "活：灵活开展；动：行动运行，文体活动。",
    },
    "内": {
        "radicals": "内 = 冂(khung cửa) + 人(người bước vào)",
        "vi": "Một người (人) bước hẳn vào trong khung cửa (冂) → bên trong, trong vòng (三日内).",
        "zh": "人入框中，指空间里面或时间期限之内。",
    },
    "免费": {
        "radicals": "免(tránh/bỏ qua) · 费 = 弗 + 贝(tiền phí)",
        "vi": "Miễn hẳn (免) việc phải móc tiền ra chi trả (贝 trong 费) → miễn phí.",
        "zh": "免：免除；费：费用钱财，不收任何费用。",
    },
    "修理": {
        "radicals": "修 = 亻 + 攸 + 彡(chỉnh đẹp) · 理 = 王 + 里(chỉnh thớ)",
        "vi": "Dùng tay tỉ mỉ chỉnh lại cho đẹp (修) và sắp xếp chuẩn từng chi tiết (理) → sửa chữa.",
        "zh": "修：整修；理：调理复原，使器物恢复正常。",
    },
    "支持": {
        "radicals": "支 = 十 + 又(tay chống đỡ) · 持 = 扌 + 寺(nắm giữ)",
        "vi": "Tay chống đỡ vững vàng (支) và nắm giữ tiếp sức bền bỉ (扌 trong 持) → ủng hộ, nâng đỡ.",
        "zh": "支：支撑；持：扶持守住，赞同并帮助。",
    },
    "举行": {
        "radicals": "举 = 兴 + 丨(giơ cao) · 行(thi hành)",
        "vi": "Nâng cao phát động (举) và đưa vào thực hiện (行) → tổ chức (lễ hội, cuộc họp, hội nghị).",
        "zh": "举：发起；行：开展进行，用于活动或会议。",
    },
    "满": {
        "radicals": "满 = 氵(nước) + 艹 + 两(tràn hai bên)",
        "vi": "Nước (氵) dâng lên tràn đầy khắp hai bờ cỏ (艹+两) → đầy ắp, đủ hạn mức (购物满100元).",
        "zh": "氵表水满盈溢，亦指达到规定限额。",
    },
    "其中": {
        "radicals": "其(tập hợp ấy) · 中(ở chính giữa)",
        "vi": "Nằm ngay chính giữa (中) trong nhóm vừa nhắc tới (其) → trong đó, trong số đó.",
        "zh": "指代前文整体当中的一部分或中间。",
    },
    "小说": {
        "radicals": "小(nhỏ) · 说 = 讠(lời) + 兑(kể chuyện)",
        "vi": "Những câu chuyện đời nhỏ bé (小) được kể lại sống động (说) → tiểu thuyết.",
        "zh": "以虚构故事反映生活的文学体裁。",
    },
    "会员卡": {
        "radicals": "会(hội) · 员(thành viên) · 卡(thẻ)",
        "vi": "Chiếc thẻ (卡) chứng nhận bạn là thành viên (员) của hội/cửa hàng (会) → thẻ hội viên.",
        "zh": "办理成为商店会员后享受折扣的卡片。",
    },
    "所有": {
        "radicals": "所 = 户 + 斤(chốn/những) · 有(có)",
        "vi": "Gom hết thảy mọi thứ đang có (所有 + N + 都) → tất cả, toàn bộ.",
        "zh": "全部、一切，后常接名词并与“都”呼应。",
    },
    "获得": {
        "radicals": "获 = 艹 + 犭 + 又(săn bắt được) · 得(đạt được)",
        "vi": "Bỏ công tìm kiếm thu hái về (获) và nắm chắc trong tay (得) → đạt được, giành được.",
        "zh": "获：收获获取；得：得到，多配抽象成果。",
    },
    "情况": {
        "radicals": "情 = 忄 + 青(tình hình) · 况 = 冫 + 兄(cảnh ngộ)",
        "vi": "Nắm bắt cảm xúc bối cảnh (情) cùng hoàn cảnh thực tế (况) → tình hình, tình huống.",
        "zh": "情：情势；况：状况，事物的实际情形。",
    },
    "例如": {
        "radicals": "例 = 亻 + 列(kể ra làm mẫu) · 如 = 女 + 口(giống như)",
        "vi": "Đưa ra một trường hợp làm mẫu (例) giống như (如) tình huống đang bàn → ví dụ như.",
        "zh": "列举具体事例加以说明，同“比如”。",
    },
    "举办": {
        "radicals": "举(phát động) · 办 = 力 + 两点(dồn sức làm)",
        "vi": "Phát động lên (举) rồi dồn hết công sức tổ chức chu đáo (办) → tổ chức, đăng cai.",
        "zh": "举：发起；办：筹办执行，规模多较大。",
    },
    "各": {
        "radicals": "各 = 夂(bước chân) + 口(lối vào riêng)",
        "vi": "Mỗi bước chân đi vào một cửa riêng biệt → mỗi, từng (各方面 = từng mặt một).",
        "zh": "分别、每一个，表全体中的个体。",
    },
    "降低": {
        "radicals": "降 = 阝 + 夂(đi xuống dốc) · 低 = 亻 + 氐(thấp)",
        "vi": "Bước xuống bậc dốc (降) chạm tới mức thấp hơn (低) → hạ thấp, giảm xuống (giá/tiêu chuẩn).",
        "zh": "降：下降；低：低矮，使水平或价格变低。",
    },
    "行李箱": {
        "radicals": "行(đi đường) · 李(đồ đạc) · 箱 = 竹 + 相(thùng/vali)",
        "vi": "Chiếc thùng vuông (箱) đựng trọn đồ đạc hành lý (行李) khi đi xa → vali kéo.",
        "zh": "出行时用来装衣物和用品的箱子。",
    },
    "衬衫": {
        "radicals": "衬/衫 đều mang bộ 衤(áo vải)",
        "vi": "Cả hai chữ đều có bộ áo (衤): lớp áo lót bên trong phẳng phiu (衬) thành áo sơ mi lịch sự (衫) → áo sơ mi.",
        "zh": "二字皆从衤（衣），指衬穿于外套内的有领上衣。",
    },

    # ==================== BÀI 7 (33 từ) ====================
    "流血": {
        "radicals": "流 = 氵 + 㐬(chảy) · 血(chén đựng máu tế)",
        "vi": "Dòng chảy đỏ (流) trào ra từ chén huyết (血) → chảy máu.",
        "zh": "流：液体涌出；血：血液，受伤出血。",
    },
    "擦": {
        "radicals": "擦 = 扌(bàn tay) + 察(soi kỹ)",
        "vi": "Dùng bàn tay (扌) vừa lau vừa nhìn soi kỹ xem sạch chưa (察) → lau chùi, quẹt.",
        "zh": "扌（手）+ 察（细看）：反复拭抹清洁。",
    },
    "气候": {
        "radicals": "气(khí trời) · 候 = 亻 + 丨 + 矢(dõi theo mùa)",
        "vi": "Khí trời (气) thay đổi theo từng mùa trong năm chờ đón (候) → khí hậu.",
        "zh": "气：空气冷暖；候：季候，长期天气特征。",
    },
    "估计": {
        "radicals": "估 = 亻 + 古(đoán chừng) · 计 = 讠 + 十(tính toán)",
        "vi": "Đoán chừng đại khái (估) rồi nhẩm tính sơ bộ (计) → ước tính, đoán chừng.",
        "zh": "估：揣测；计：核算，根据情况大概推断。",
    },
    "咳嗽": {
        "radicals": "咳/嗽 đều mang bộ 口(cái miệng)",
        "vi": "Cả hai chữ đều mở miệng (口): bật hơi phát tiếng khụ khụ ra ngoài → ho.",
        "zh": "二字皆从口，模拟咽喉不适发出的咳声。",
    },
    "严重": {
        "radicals": "严(nghiêm ngặt) · 重(nặng nề)",
        "vi": "Vừa nghiêm trọng đáng ngại (严) vừa nặng nề khó xử lý (重) → nghiêm trọng, nặng.",
        "zh": "严：严峻；重：分量重，程度深且影响大。",
    },
    "窗户": {
        "radicals": "窗 = 穴(lỗ) + 囱(ô thông gió) · 户(cánh cửa nhỏ)",
        "vi": "Ô trống trên vách nhà (穴) đóng mở bằng cánh cửa nhỏ (户) đón gió nắng → cửa sổ.",
        "zh": "窗：穴形采光孔；户：单扇门，透光通风。",
    },
    "空气": {
        "radicals": "空 = 穴 + 工(khoảng không) · 气(hơi khí)",
        "vi": "Luồng khí trong lành (气) lấp đầy khoảng không gian (空) xung quanh ta → không khí.",
        "zh": "空：空间；气：气体，人类呼吸之气。",
    },
    "抽烟": {
        "radicals": "抽 = 扌 + 由(kéo/hút lên) · 烟 = 火 + 因(khói lửa)",
        "vi": "Cầm tay kéo hơi (抽) từ ngọn lửa tỏa khói mù mịt (火+因 = 烟) → hút thuốc lá.",
        "zh": "抽：吸取；烟：火生烟气，即吸烟。",
    },
    "动作": {
        "radicals": "动 = 云 + 力(chuyển động) · 作 = 亻 + 乍(làm)",
        "vi": "Sức lực chuyển động (动) thành từng cử chỉ của người (亻 trong 作) → động tác.",
        "zh": "动：运动；作：行为举止，身体姿态。",
    },
    "帅": {
        "radicals": "帅 = 刂 + 巾(tướng cầm cờ)",
        "vi": "Vị tướng soái oai phong cầm khăn cờ (巾) đứng hiên ngang → đẹp trai, bảnh bao, ngầu.",
        "zh": "古指统帅，今多形容仪表潇洒、动作酷。",
    },
    "出现": {
        "radicals": "出(bước ra ngoài) · 现 = 王 + 见(hiện ra mắt)",
        "vi": "Bước ra ngoài (出) để đôi mắt nhìn thấy rõ mồn một (见 trong 现) → xuất hiện.",
        "zh": "出：显现出来；现：呈现在眼前。",
    },
    "后悔": {
        "radicals": "后(về sau) · 悔 = 忄(tâm) + 每(mỗi lần)",
        "vi": "Chuyện đã qua rồi (后) mà mỗi lần nhớ lại (每) lòng lại nhói đau (忄) → hối hận.",
        "zh": "后：事后；悔：忄（心）每念痛惜，懊悔不已。",
    },
    "来不及": {
        "radicals": "来(đến) · 不(không) · 及(kịp chạm)",
        "vi": "Chạy tới (来) mà chẳng (不) kịp nắm bắt (及) vì thời gian quá ít → không kịp.",
        "zh": "因时间太短而赶不上，常接动词或单用。",
    },
    "反对": {
        "radicals": "反 = 厂 + 又(lật ngược) · 对 = 又 + 寸(đối mặt)",
        "vi": "Lật ngược tay lại (反) đứng đối đầu trực diện (对) → phản đối.",
        "zh": "反：逆向；对：对立，不赞成并抵制。",
    },
    "大夫": {
        "radicals": "大(lớn/cao quý) · 夫(bậc hiền nhân)",
        "vi": "Danh xưng tôn kính thời xưa dành cho bậc thầy giỏi chữa bệnh (đọc là dàifu!) → bác sĩ.",
        "zh": "古为官名尊称，今指医生（注意读 dài fu）。",
    },
    "植物": {
        "radicals": "植 = 木(cây) + 直(thẳng đứng) · 物(đồ vật/sinh vật)",
        "vi": "Cây cối mọc thẳng đứng (木+直 = 植) từ mặt đất tạo nên muôn loài xanh (物) → thực vật.",
        "zh": "植：栽种之木；物：生物，花草树木。",
    },
    "研究": {
        "radicals": "研 = 石(đá mài) + 开(mở) · 究 = 穴(hang) + 九(đào sâu)",
        "vi": "Mài đá thật nhẵn để mở ra (研) và đào sâu tận đáy hang (究) → nghiên cứu.",
        "zh": "研：磨石细察；究：入穴探底，深入钻研。",
    },
    "超过": {
        "radicals": "超 = 走(chạy) + 召(vọt lên) · 过 = 寸 + 辶(bước qua)",
        "vi": "Chạy vọt mạnh (超) vượt qua hẳn vạch đích (过) → vượt quá, hơn mức.",
        "zh": "超：超越；过：越过界限，数量或程度高于。",
    },
    "散步": {
        "radicals": "散 = 龷 + 月 + 攵(tản ra thảnh thơi) · 步 = 止 + 少(bước chân)",
        "vi": "Thư thái thả lỏng (散) từng bước chân chậm rãi (步) → đi dạo (động từ ly hợp: 散散步).",
        "zh": "散：悠闲舒展；步：迈步，离合词可重叠为“散散步”。",
    },
    "指": {
        "radicals": "指 = 扌(bàn tay) + 旨(ngon/mục đích)",
        "vi": "Đưa ngón tay (扌) nhắm thẳng tới ý chính mục đích (旨) → chỉ vào; ý chỉ là.",
        "zh": "扌（手）+ 旨（意图）：用手指点，亦表“意指”。",
    },
    "精神": {
        "radicals": "精 = 米 + 青(gạo tinh lọc) · 神 = 礻 + 申(linh hồn)",
        "vi": "Gạo ngon tinh túy (精) nuôi dưỡng tâm trí thần thái rạng ngời (神) → tinh thần, tỉnh táo.",
        "zh": "精：精华活力；神：心神气象，精力充沛。",
    },
    "教授": {
        "radicals": "教 = 孝 + 攵(dạy dỗ) · 授 = 扌 + 受(trao kiến thức)",
        "vi": "Người cầm phấn dạy dỗ (教) và tận tay trao truyền tri thức quý (授) → giáo sư.",
        "zh": "教：传道；授：手递学问，高校高级职称。",
    },
    "数字": {
        "radicals": "数 = 米 + 女 + 攵(đếm) · 字 = 宀 + 子(chữ viết)",
        "vi": "Các ký hiệu chữ viết (字) dùng để đếm tính chính xác (数) → con số, chữ số.",
        "zh": "数：计数；字：符号文字，表示数目的符号。",
    },
    "说明": {
        "radicals": "说 = 讠 + 兑(nói) · 明 = 日(mặt trời) + 月(mặt trăng)",
        "vi": "Nói rõ ràng (说) khiến sự việc sáng trưng như có cả mặt trời lẫn mặt trăng (明) → giải thích, chứng tỏ.",
        "zh": "说：陈述；明：日月同辉，讲解清楚或证明。",
    },
    "要是": {
        "radicals": "要(cần/nếu) · 是(là)",
        "vi": "Khẩu ngữ cực tự nhiên nghĩa 'nếu như' — thường đi cặp với (的话)……就……!",
        "zh": "口语假设连词，相当于“如果”，常配“就”。",
    },
    "既": {
        "radicals": "既 = 艮 + 旡(ăn xong xuôi/đã)",
        "vi": "Dùng trong cặp liên từ song song: 既……又/也…… (vừa... lại vừa...).",
        "zh": "古象食毕之形，常与“又/也”构成并列连词。",
    },
    "减肥": {
        "radicals": "减 = 冫 + 咸(bớt đi) · 肥 = 月(thịt) + 巴(béo)",
        "vi": "Giảm bớt dần (减) lượng mỡ thịt thừa trên cơ thể (月+巴 = 肥) → giảm cân.",
        "zh": "减：减少；肥：月（肉）表体胖，控制体重。",
    },
    "辛苦": {
        "radicals": "辛(cay/nhọc nhằn) · 苦 = 艹 + 古(cỏ đắng)",
        "vi": "Vừa cay nồng (辛) vừa đắng ngắt như vị cỏ thuốc (苦) → vất vả, cực nhọc (辛苦你了!).",
        "zh": "辛（劳苦）+ 苦（艰辛）：劳累费力，亦表慰劳。",
    },
    "肚子": {
        "radicals": "肚 = 月(thịt/cơ thể) + 土(trung tâm) · 子(hậu tố)",
        "vi": "Phần cơ thể (月) nằm ngay trung tâm vững như đất (土) → cái bụng (dùzi).",
        "zh": "月（肉）+ 土（声）：指腹部（注意读 dùzi）。",
    },
    "感情": {
        "radicals": "感 = 咸 + 心(chạm tim) · 情 = 忄 + 青(tình cảm)",
        "vi": "Cả hai chữ đều chứa bộ tâm (心 / 忄): rung động và tình cảm sâu lắng giữa người với người → tình cảm.",
        "zh": "二字皆含心/忄：内心生发的情感与情谊。",
    },
    "烦恼": {
        "radicals": "烦 = 火 + 页(đầu nóng) · 恼 = 忄 + 亠 + 凶(lòng rối)",
        "vi": "Trên đầu như lửa đốt (烦), trong lòng bực bội rối bời (忄 trong 恼) → phiền muộn, lo âu.",
        "zh": "烦：头燥；恼：心乱，心里苦闷不安。",
    },
    "掉": {
        "radicals": "掉 = 扌(tay) + 卓(buông/rơi)",
        "vi": "Bàn tay (扌) tuột ra làm rơi xuống → rơi mất; làm bổ ngữ kết quả biến mất (跑掉 = chạy mất, 忘掉 = quên sạch).",
        "zh": "本义坠落，常作结果补语表去除或消失。",
    },

    # ==================== BÀI 8 (30 từ) ====================
    "巧克力": {
        "radicals": "巧(khéo) · 克(khắc/thắng) · 力(sức)",
        "vi": "Phiên âm trực tiếp từ 'chocolate' — món ngọt nhỏ xinh tiếp thêm năng lượng (力) tức thì → sô-cô-la.",
        "zh": "音译自英文 chocolate，甜美提神的可可甜食。",
    },
    "亲戚": {
        "radicals": "亲 = 立 + 木(gần gũi) · 戚 = 戊 + 尗(họ hàng)",
        "vi": "Những người thân gần gũi cùng chung cội rễ gia đình → họ hàng, bà con.",
        "zh": "因婚姻或血缘结成关系的长辈、晚辈与家人。",
    },
    "伤心": {
        "radicals": "伤 = 亻 + 𠠲(bị thương) · 心(trái tim)",
        "vi": "Trái tim (心) bị vết cắt làm tổn thương (伤) → đau lòng, buồn bã.",
        "zh": "心受伤害，形容极其难过、悲痛。",
    },
    "使": {
        "radicals": "使 = 亻(người) + 吏(sai khiến)",
        "vi": "Cử người (亻) đi thực hiện công việc (吏) → khiến cho, làm cho (văn viết của 让!).",
        "zh": "书面语动词，相当于“让、令”，常接兼语。",
    },
    "心情": {
        "radicals": "心(trái tim) · 情 = 忄 + 青(tâm trạng)",
        "vi": "Trạng thái xanh tươi hay u ám đang diễn ra trong lòng (心 + 忄) → tâm trạng.",
        "zh": "内心情绪状态，可说心情愉快或心情放松。",
    },
    "愉快": {
        "radicals": "愉 = 忄 + 俞(lòng êm ái) · 快 = 忄 + 夬(vui sướng)",
        "vi": "Cả hai chữ đều mang bộ tâm đứng (忄): trong lòng nhẹ nhõm khoan khoái và tràn đầy niềm vui → vui vẻ, thoải mái.",
        "zh": "二字皆从忄（心）：内心舒畅快乐。",
    },
    "景色": {
        "radicals": "景 = 日(nắng) + 京(cảnh đẹp cao) · 色(màu sắc)",
        "vi": "Ánh nắng (日) rọi lên tòa lầu kinh thành (京) rực rỡ sắc màu (色) → phong cảnh.",
        "zh": "景：日光映照之景；色：色彩风貌，自然风光。",
    },
    "放松": {
        "radicals": "放 = 方 + 攵(thả ra) · 松 = 木 + 公(tùng bách/lỏng)",
        "vi": "Buông lỏng (放) không gò bó như đứng dưới tán cây thông mát lành (松) → thư giãn, thả lỏng.",
        "zh": "放：解开束缚；松：舒缓不紧，缓解紧张。",
    },
    "压力": {
        "radicals": "压 = 厂(vách đá) + 土(đất đè) · 力(lực)",
        "vi": "Khối đất đá (土) dưới vách núi (厂) đè mạnh xuống bằng một lực nặng (力) → áp lực.",
        "zh": "压：重物下压；力：力量，心理或生活重担。",
    },
    "回忆": {
        "radicals": "回(quay trở về) · 忆 = 忄(lòng) + 乙(móc kéo)",
        "vi": "Quay ngược dòng thời gian (回) dùng trái tim gợi nhớ lại (忄 trong 忆) → hồi tưởng, kỷ niệm.",
        "zh": "回：回溯；忆：心念往昔，追忆过去之事。",
    },
    "发生": {
        "radicals": "发(bật ra) · 生(nảy sinh)",
        "vi": "Từ bên trong bật phát ra (发) và nảy sinh thành sự việc trước mắt (生) → xảy ra, phát sinh.",
        "zh": "发：萌发；生：出现，指事情产生。",
    },
    "成为": {
        "radicals": "成(hoàn thành) · 为(trở thành/làm)",
        "vi": "Hoàn thiện dần (成) để biến hóa thành (为) hình hài/vai trò mới → trở thành.",
        "zh": "经过发展或努力变成某种身份或状态。",
    },
    "只要": {
        "radicals": "只 = 口 + 八(chỉ cần) · 要(điều kiện)",
        "vi": "Chỉ cần đáp ứng đúng một điều kiện nhỏ (只要) thì kết quả phía sau sẽ đến ngay (就)!",
        "zh": "充分条件连词，与“就”搭配，表条件简单。",
    },
    "师傅": {
        "radicals": "师(thầy/người lành nghề) · 傅 = 亻 + 甫 + 寸(phụ tá dạy)",
        "vi": "Cách gọi lịch sự tôn trọng người lành nghề (bác tài xế, thợ sửa chữa) → bác tài, sư phụ.",
        "zh": "对有一技之长者（如司机、厨师）的尊称。",
    },
    "大使馆": {
        "radicals": "大(lớn) · 使(sứ giả) · 馆 = 饣 + 官(nhà khách quan)",
        "vi": "Ngôi nhà chính thức (馆) nơi vị sứ giả lớn nhất (大使) của quốc gia làm việc → đại sứ quán.",
        "zh": "一国派驻他国的外交代表机构。",
    },
    "堵车": {
        "radicals": "堵 = 土(đất đắp chặn) + 者 · 车(xe)",
        "vi": "Đống đất cao (土) chặn kín luồng xe cộ (车) đứng im bất động → tắc đường, kẹt xe.",
        "zh": "堵：土阻道路；车：车辆拥挤无法通行。",
    },
    "距离": {
        "radicals": "距 = 足(bàn chân) + 巨(rộng lớn) · 离 = 离(tách xa)",
        "vi": "Khoảng sải chân (足) thật xa (巨) tách rời hai điểm ra (离) → khoảng cách.",
        "zh": "距：足所跨度；离：相隔远近，空间或时间差。",
    },
    "耐心": {
        "radicals": "耐 = 而(chòm râu chịu) + 寸(nhẫn) · 心(trái tim)",
        "vi": "Giữ trái tim (心) bình tĩnh nhẫn nại từng tấc (寸 trong 耐) chẳng vội vàng → kiên nhẫn.",
        "zh": "耐：忍耐持久；心：静心等待，不急躁。",
    },
    "生命": {
        "radicals": "生(sinh trưởng) · 命 = 人 + 一 + 口 + 卩(mệnh trời)",
        "vi": "Mầm sống vươn lên (生) gắn với vận mệnh quý giá trời ban (命) → sinh mệnh, cuộc đời.",
        "zh": "生：生长活力；命：性命，宝贵的人生。",
    },
    "缺少": {
        "radicals": "缺 = 缶 + 夬(khuyết/mẻ) · 少(ít)",
        "vi": "Vừa sứt mẻ thiếu hụt (缺) lại vừa quá ít ỏi (少) → thiếu vắng, thiếu thốn.",
        "zh": "缺：不足；少：稀少，没有达到应有数量。",
    },
    "到处": {
        "radicals": "到(tới tận) · 处 = 夂 + 卜(nơi chốn)",
        "vi": "Đi tới tận (到) mọi ngóc ngách nơi chốn (处) → khắp nơi, đâu đâu cũng có.",
        "zh": "每一个地方，相当于“处处、各地”。",
    },
    "态度": {
        "radicals": "态 = 太 + 心(tâm thái) · 度 = 广 + 廿 + 又(mực thước)",
        "vi": "Tâm thế trong lòng (心 dưới 太) thể hiện ra ngoài qua cách cư xử đúng mực (度) → thái độ.",
        "zh": "态：心神神态；度：举止分寸，待人处事方式。",
    },
    "因此": {
        "radicals": "因(nguyên nhân) · 此(điều này)",
        "vi": "Chữ ngắn gọn = 因为这个 ('vì điều này mà...') — đã có 因 thì KHÔNG thêm 因为 nữa!",
        "zh": "“因”即因为，“此”指上文，书面因果连词。",
    },
    "科学": {
        "radicals": "科 = 禾 + 斗(phân loại rõ) · 学 = ⺌ + 冖 + 子(học tập)",
        "vi": "Phân loại tỉ mỉ như đong từng loại thóc (科) để nghiên cứu học hỏi (学) → khoa học.",
        "zh": "科：分门别类；学：系统学问，尊重客观规律。",
    },
    "证明": {
        "radicals": "证 = 讠 + 正(bằng chứng chuẩn) · 明 = 日 + 月(sáng rõ)",
        "vi": "Lấy sự thật chuẩn xác (证) làm sáng tỏ như ban ngày (明) → chứng minh.",
        "zh": "证：凭据验证；明：一目了然，确凿证实。",
    },
    "往往": {
        "radicals": "往 = 彳(bước chân) + 主(đi theo quy luật)",
        "vi": "Lặp lại hai lần 往 (bước đi quen thuộc theo quy luật cũ) → thường hay (chỉ dùng cho quy luật có điều kiện!).",
        "zh": "总结过去经验规律，句中常有条件或背景。",
    },
    "阳光": {
        "radicals": "阳 = 阝 + 日(mặt trời ấm) · 光(ánh sáng)",
        "vi": "Ánh sáng rực rỡ (光) tỏa ra từ mặt trời ấm áp (日 trong 阳) → ánh nắng mặt trời.",
        "zh": "阳：日光；光：光芒，亦比喻积极开朗。",
    },
    "积极": {
        "radicals": "积 = 禾 + 只(tích góp) · 极 = 木 + 及(đỉnh cao)",
        "vi": "Luôn vun đắp năng lượng tốt (积) hướng lên đỉnh cao nhất (极) → tích cực, lạc quan.",
        "zh": "积：积累向上；极：竭力做到极致，主动乐观。",
    },
    "特点": {
        "radicals": "特 = 牛 + 寺(đặc biệt nổi trội) · 点(điểm)",
        "vi": "Điểm (点) đặc sắc nổi bật hơn hẳn số đông (特) → đặc điểm nổi bật.",
        "zh": "特：独特；点：特征，事物独有的标志。",
    },
    "可不是": {
        "radicals": "可(quả thực) · 不(chẳng) · 是(phải sao)",
        "vi": "Bẫy HSK 4! Câu hỏi ngược kiểu 'chẳng phải thế sao?!' → Đúng thế còn gì! (đồng ý 100%!).",
        "zh": "口语附和语，反问强调“确实如此！”。",
    },

    # ==================== BÀI 9 (30 từ) ====================
    "饼干": {
        "radicals": "饼 = 饣(đồ ăn) + 并(bánh dẹt) · 干(khô ráo)",
        "vi": "Chiếc bánh nướng từ bột (饣 trong 饼) sấy thật khô giòn (干) → bánh quy.",
        "zh": "饣（食）+ 并：烤干制成的酥脆小饼。",
    },
    "难道": {
        "radicals": "难(khó mà) · 道 = 首 + 辶(nói ra)",
        "vi": "Khó mà nói ngược lại được ư?! → lẽ nào, chẳng lẽ (tăng sức nhấn câu hỏi tu từ!).",
        "zh": "加强反问语气：肯定问表否定，否定问表肯定。",
    },
    "得": {
        "radicals": "得 = 彳(bước chân) + 旦(mặt trời) + 寸(tay cầm)",
        "vi": "Đọc là děi (cần phải, phủ định dùng 不用!); đọc dé (đạt được); đọc de (bổ ngữ mức độ).",
        "zh": "多音字：děi 表“必须”（否定用“不用”）；dé 表获得；de 作补语。",
    },
    "坚持": {
        "radicals": "坚 = 臤 + 土(cứng rắn như đất đá) · 持 = 扌 + 寺(giữ chặt)",
        "vi": "Ý chí vững chắc như thành lũy đất đá (坚) và bàn tay nắm giữ không buông (持) → kiên trì.",
        "zh": "坚：稳固不移；持：握守不放，持之以恒。",
    },
    "放弃": {
        "radicals": "放(buông thả) · 弃 = 亠 + 厶 + 廾(đổ bỏ đi)",
        "vi": "Buông lỏng bàn tay (放) và hất bỏ hết mục tiêu sang bên (弃) → từ bỏ, bỏ cuộc.",
        "zh": "放：松手；弃：丢掉，中途停止追求。",
    },
    "主意": {
        "radicals": "主(ý chính) · 意 = 立 + 日 + 心(ý nghĩ)",
        "vi": "Ý tưởng then chốt (主+意) lóe sáng trong tâm trí → ý kiến, sáng kiến hay (好主意!).",
        "zh": "主：核心；意：想法办法，即点子、计策。",
    },
    "网球": {
        "radicals": "网(tấm lưới đan) · 球 = 王 + 求(quả bóng)",
        "vi": "Đánh quả bóng (球) bay qua tấm lưới giăng giữa sân (网) → quần vợt (tennis).",
        "zh": "网：球网；球：圆球，隔网对击的球类运动。",
    },
    "国际": {
        "radicals": "国 = 囗 + 玉(đất nước) · 际 = 阝 + 示(ranh giới giao thoa)",
        "vi": "Ranh giới nơi các quốc gia (国) giao lưu kết nối nhau (际) → quốc tế.",
        "zh": "国：国家；际：之间往来，跨国交流合作。",
    },
    "轻松": {
        "radicals": "轻(nhẹ nhàng) · 松(thoải mái không gò bó)",
        "vi": "Gánh nặng hóa thật nhẹ (轻) và tinh thần thả lỏng êm ái (松) → nhẹ nhõm, thoải mái.",
        "zh": "轻：毫无重负；松：自在舒缓，毫不吃力。",
    },
    "赢": {
        "radicals": "赢 = 亡 + 口 + 月 + 贝 + 凡(mẹo nhớ 5 bộ!)",
        "vi": "Bí quyết người chiến thắng: 亡 (biết đề phòng) + 口 (giao tiếp giỏi) + 月 (thời gian) + 贝 (kiến thức/giá trị) + 凡 (tâm bình tĩnh) → thắng!",
        "zh": "“亡口月贝凡”五字合赢：危机意识、沟通、时间、财富、平常心。",
    },
    "随便": {
        "radicals": "随 = 阝 + 辶(đi theo) · 便(tiện lợi)",
        "vi": "Thuận theo sự tiện lợi thoải mái của mình (随+便) → tùy tiện, sao cũng được.",
        "zh": "随：听任顺从；便：方便自在，不拘束。",
    },
    "汗": {
        "radicals": "汗 = 氵(nước) + 干(khô/cơ thể nóng)",
        "vi": "Cơ thể làm việc hăng say nóng khô (干) toát ra những giọt nước (氵) → mồ hôi.",
        "zh": "氵（水液）+ 干（声）：人体排出的汗水。",
    },
    "通过": {
        "radicals": "通(thông suốt) · 过(bước qua)",
        "vi": "Đi thông suốt (通) vượt qua khỏi đích (过) → thông qua; bằng phương pháp/cách thức nào.",
        "zh": "通：畅通；过：穿过，作介词强调方法手段。",
    },
    "作家": {
        "radicals": "作 = 亻 + 乍(sáng tác) · 家(chuyên gia)",
        "vi": "Chuyên gia (家) dùng ngòi bút sáng tác nên bao tác phẩm (作) → nhà văn.",
        "zh": "作：创作；家：专门人才，文学创作者。",
    },
    "取得": {
        "radicals": "取 = 耳 + 又(tay nắm lấy) · 得(nhận được)",
        "vi": "Tự tay vươn ra nắm lấy (取) và giữ vững thành quả (得) → giành được, đạt được.",
        "zh": "取：获取；得：得到，常配“成绩、成功、效果”。",
    },
    "结果": {
        "radicals": "结 = 纟 + 吉(kết nụ) · 果 = 田 + 木(trái chín)",
        "vi": "Sợi tơ kết lại (结) đơm hoa thành trái ngọt trên cây (果) → kết quả; rốt cuộc lại.",
        "zh": "结：终局；果：果实，事情发展的最终结局。",
    },
    "过程": {
        "radicals": "过(đi qua) · 程 = 禾 + 呈(chặng đường đo)",
        "vi": "Từng chặng đường đi qua (过) được tính đo cẩn thận (程) → quá trình.",
        "zh": "过：经过；程：历程阶段，事情发展的全程。",
    },
    "至少": {
        "radicals": "至(chạm mức) · 少(ít nhất)",
        "vi": "Chạm tới (至) giới hạn tối thiểu thấp nhất (少) → ít nhất là.",
        "zh": "至：达到极限；少：最少限度，表下限。",
    },
    "总结": {
        "radicals": "总 = 丷 + 口 + 心(gom tất cả) · 结 = 纟 + 吉(buộc nút)",
        "vi": "Gom hết mọi ý trong tâm trí (总) rồi thắt nút lại thành bài học trọn vẹn (结) → tổng kết.",
        "zh": "总：汇总；结：收束归结，提炼经验。",
    },
    "失败": {
        "radicals": "失(tuột mất) · 败 = 贝 + 攵(vỡ tiền/thua)",
        "vi": "Vuột mất cơ hội (失) và chịu tổn thất thua trận (败) → thất bại.",
        "zh": "失：丧失；败：挫败，未达到预期目标。",
    },
    "经历": {
        "radicals": "经(đi dọc qua) · 历 = 厂 + 力(trải qua lịch sử)",
        "vi": "Đi suốt quãng đường dài (经) và trải hết bao năm tháng lịch sử (历) → trải nghiệm, trải qua.",
        "zh": "经：走过；历：历练，亲身遇到的往事。",
    },
    "许多": {
        "radicals": "许 = 讠 + 午(rất nhiều) · 多 = 夕 + 夕(chồng lên)",
        "vi": "Hai mặt trăng đêm chồng chất lên nhau (多) cộng lời nhấn mạnh (许) → rất nhiều.",
        "zh": "相当于“很多”，书面与口语均可修饰名词。",
    },
    "区别": {
        "radicals": "区 = 匚 + 乂(phân vùng) · 别 = 另 + 刂(tách riêng)",
        "vi": "Khoanh vùng phân chia (区) rồi dùng dao tách biệt rạch ròi (别) → sự khác biệt.",
        "zh": "区：划分；别：分开，两者之间的不同点。",
    },
    "暂时": {
        "radicals": "暂 = 斩 + 日(nhát ngắn ngày) · 时(thời gian)",
        "vi": "Chỉ thoáng chốc ngắn ngủi trong ngày (斩断之日 = 暂) → tạm thời thôi.",
        "zh": "暂：短促；时：时间，并非永久持续。",
    },
    "面对": {
        "radicals": "面(gương mặt) · 对(đối diện)",
        "vi": "Quay thẳng gương mặt (面) nhìn trực diện đối phương (对) không né tránh → đối mặt.",
        "zh": "正视前方，勇敢迎接挑战或现实。",
    },
    "勇敢": {
        "radicals": "勇 = 甬 + 力(dũng khí mạnh) · 敢(dám làm)",
        "vi": "Tràn đầy sức mạnh dũng khí (勇) và dám bước tới hành động (敢) → dũng cảm.",
        "zh": "勇：有力果毅；敢：无所畏惧，敢于尝试。",
    },
    "取": {
        "radicals": "取 = 耳(tai) + 又(bàn tay)",
        "vi": "Bàn tay (又) đưa ra lấy chắc phần mình cần (耳) → lấy, nhận (取行李/取钱).",
        "zh": "以手获取，常说“取行李、取护照、取钱”。",
    },
    "彩虹": {
        "radicals": "彩 = 采 + 彡(sắc màu rực) · 虹 = 虫(rồng rắn uốn cong) + 工",
        "vi": "Rực rỡ muôn sắc màu (彩) uốn cong vắt ngang trời sau mưa như con rồng (虹) → cầu vồng.",
        "zh": "彩：绚丽色彩；虹：雨后横跨天空的彩弧。",
    },
    "大奖": {
        "radicals": "大(to lớn) · 奖(giải thưởng)",
        "vi": "Phần thưởng giá trị lớn lao (大+奖) dành cho người kiên trì tới đích → giải thưởng lớn.",
        "zh": "丰厚重要的奖励，如“中大奖、获大奖”。",
    },
    "灰心": {
        "radicals": "灰 = 厂 + 火(lửa tắt thành tro) · 心(trái tim)",
        "vi": "Ngọn lửa nhiệt huyết trong tim (心) tắt lịm thành tro xám lạnh (灰) → nản lòng, nhụt chí.",
        "zh": "心如死灰，因受挫而失去信心与热情。",
    },

    # ==================== BÀI 10 (30 từ) ====================
    "礼拜天": {
        "radicals": "礼 = 礻 + 乚(nghi lễ) · 拜(chắp tay vái) · 天(ngày)",
        "vi": "Ngày mọi người nghỉ ngơi đi làm lễ (礼拜) cầu bình an → Chủ nhật (khẩu ngữ của 星期天).",
        "zh": "口语常指“星期天、周日”。",
    },
    "空儿": {
        "radicals": "空 = 穴 + 工(trống rỗng) · 儿(cuốn lưỡi)",
        "vi": "Khoảng thời gian trống trải chưa xếp việc gì (đọc là kòngr!) → thời gian rảnh.",
        "zh": "空闲时间，注意此处“空”读第四声 kòngr。",
    },
    "母亲": {
        "radicals": "母(hình người mẹ ôm con) · 亲(thân thiết)",
        "vi": "Người phụ nữ (母) gắn bó ruột thịt thân thiết nhất đời (亲) → mẹ (văn viết trang trọng).",
        "zh": "母：养育之母；亲：至亲，书面语称妈妈。",
    },
    "不过": {
        "radicals": "不(không) · 过(quá mức)",
        "vi": "Chuyển ý nhẹ nhàng hơn 但是 ('tuy nhiên, có điều...'); khi đứng trước con số lại nghĩa 'chỉ có'!",
        "zh": "连词表轻微转折（口语多用）；副词表“仅仅”。",
    },
    "永远": {
        "radicals": "永(dòng nước chảy dài mãi) · 远 = 元 + 辶(xa tắp)",
        "vi": "Như dòng sông chảy mãi không cạn (永) đi xa tới tận chân trời (远) → mãi mãi, vĩnh viễn.",
        "zh": "永：水流长远；远：遥远无尽，恒久不变。",
    },
    "方向": {
        "radicals": "方(bốn phương) · 向 = 宀 + 口(cửa sổ hướng)",
        "vi": "Ô cửa sổ mở ra (向) đón đúng phương hướng mình chọn (方) → phương hướng.",
        "zh": "方：方位；向：朝向，前进的目标路径。",
    },
    "优秀": {
        "radicals": "优 = 亻 + 尤(vượt trội) · 秀 = 禾 + 乃(lúa trổ bông)",
        "vi": "Người tài giỏi vượt trội (优) đẹp như bông lúa chín trĩu hạt (秀) → xuất sắc, ưu tú.",
        "zh": "优：出众；秀：禾苗吐穗，品学或表现极佳。",
    },
    "硕士": {
        "radicals": "硕 = 石 + 页(to lớn uyên bác) · 士(học sĩ)",
        "vi": "Bậc trí thức (士) có cái đầu uyên bác vững như đá tảng (硕) → thạc sĩ.",
        "zh": "硕：广博厚重；士：学者，大学毕业后的学位。",
    },
    "翻译": {
        "radicals": "翻 = 番 + 羽(lật cánh bay) · 译 = 讠 + 择(lời nói chọn lọc)",
        "vi": "Lật sang trang ngôn ngữ khác (翻) rồi chắt lọc lời nói tương đương (译) → dịch thuật, phiên dịch.",
        "zh": "翻：翻转切换；译：讠表语言转换，传达原意。",
    },
    "确实": {
        "radicals": "确 = 石 + 角(chắc như đá) · 实(thực tế)",
        "vi": "Vững chắc như đá tảng (确) và đúng sự thật mắt thấy tai nghe (实) → quả thực là.",
        "zh": "确：确凿；实：真实，确认客观情况属实。",
    },
    "兴奋": {
        "radicals": "兴(dấy lên vui sướng) · 奋 = 大 + 田(dang tay bay)",
        "vi": "Niềm vui dâng trào (兴) khiến người như dang rộng cánh bay lên (奋) → hào hứng, phấn khích.",
        "zh": "兴：情绪高涨；奋：振奋跃起，激动不已。",
    },
    "拉": {
        "radicals": "拉 = 扌(bàn tay) + 立(kéo đứng dậy)",
        "vi": "Dùng bàn tay (扌) nắm lấy kéo sát lại gần (立) → kéo, nắm tay (手拉手).",
        "zh": "扌（手）+ 立：用力牵引、牵手拉近。",
    },
    "建议": {
        "radicals": "建 = 聿 + 廴(xây dựng) · 议 = 讠 + 义(bàn luận)",
        "vi": "Đóng góp ý kiến mang tính xây dựng (建) qua lời bàn luận chân thành (议) → gợi ý, đề xuất.",
        "zh": "建：提出建设性方案；议：商议讨论。",
    },
    "职业": {
        "radicals": "职 = 耳 + 只(nghe việc chức phận) · 业(sự nghiệp)",
        "vi": "Công việc đúng bổn phận (职) gắn liền với cả chặng đường sự nghiệp (业) → nghề nghiệp.",
        "zh": "职：职责岗位；业：行业事业，谋生之业。",
    },
    "关键": {
        "radicals": "关(then cửa) · 键 = 钅 + 建(chìa khóa kim loại)",
        "vi": "Cái then cài (关) và chiếc chìa khóa bằng sắt (钅 trong 键) mở ra cánh cửa thành công → then chốt, chìa khóa.",
        "zh": "关：门闩；键：锁键，决定成败的核心。",
    },
    "将来": {
        "radicals": "将(sắp tới) · 来(đến)",
        "vi": "Khoảng thời gian sắp sửa (将) bước tới trước mắt (来) → tương lai.",
        "zh": "即将到来的时间，指未来的日子。",
    },
    "发展": {
        "radicals": "发(mở ra nảy mầm) · 展 = 尸 + 𧝞(dang rộng)",
        "vi": "Bật tung mầm mới (发) rồi trải rộng vươn xa (展) → phát triển.",
        "zh": "发：萌动；展：舒展延伸，由小到大进步。",
    },
    "躺": {
        "radicals": "躺 = 身(thân thể) + 尚(nằm thẳng)",
        "vi": "Cả tấm thân (身) ngả dài duỗi thẳng nghỉ ngơi (尚) → nằm (nằm sofa, nằm giường).",
        "zh": "身（形）+ 尚（声）：身体平卧休息。",
    },
    "困": {
        "radicals": "困 = 囗(bốn bức tường) + 木(cái cây)",
        "vi": "Mắc kẹt trong khung kín (囗) không cựa quậy nổi nên ríu mắt muốn ngủ → buồn ngủ (động từ/tính từ: 实在太困了).",
        "zh": "木困囗中，既表困境，口语亦常用作“想睡觉”。",
    },
    "经济": {
        "radicals": "经(cai quản mạch lạc) · 济 = 氵 + 齐(điều tiết cứu giúp)",
        "vi": "Tổ chức điều phối tài chính mạch lạc (经) giúp dòng tiền trôi đều khắp xã hội (济) → kinh tế.",
        "zh": "经：筹划治理；济：利济民生，指财务经济。",
    },
    "条件": {
        "radicals": "条 = 夂 + 木(nhánh cây điều khoản) · 件 = 亻 + 牛(từng món)",
        "vi": "Từng nhánh điều khoản (条) và từng mục cụ thể rõ ràng (件) → điều kiện.",
        "zh": "条：条款；件：要件，决定事态的因素。",
    },
    "富": {
        "radicals": "富 = 宀(nhà) + 一 + 口 + 田(ruộng vườn đầy)",
        "vi": "Dưới mái nhà (宀) có đủ miệng ăn (一口) và ruộng đất rộng mênh mông (田) → giàu có.",
        "zh": "屋内人口安康且良田充裕，即富有。",
    },
    "穷": {
        "radicals": "穷 = 穴(hang) + 力(dùng sức chật vật)",
        "vi": "Chui rúc trong hang tối (穴) phải gồng sức vất vả (力) → nghèo khó.",
        "zh": "穴下用力，居处窘迫，生活贫困。",
    },
    "等等": {
        "radicals": "等 = 竹(thẻ tre xếp hàng) + 寺(đợi chờ)",
        "vi": "Lặp lại hai lần 等 (liệt kê xong rồi thêm '...' phía sau) → vân vân, v.v.",
        "zh": "置于列举项末尾，表示未尽列举。",
    },
    "由于": {
        "radicals": "由(nguồn do từ) · 于(ở/tại)",
        "vi": "Chỉ nguyên nhân bắt nguồn từ (由+于) — sắc thái trang trọng hơn 因为.",
        "zh": "书面语因果连词，表示原因，常放前分句。",
    },
    "比如": {
        "radicals": "比(đem so) · 如(như là)",
        "vi": "Đem so sánh (比) giống như một ví dụ dễ hình dung (如) → ví dụ như.",
        "zh": "举例说明用语，与“例如”相近。",
    },
    "橡皮": {
        "radicals": "橡 = 木 + 象(cây cao su) · 皮(vỏ/lớp dẻo)",
        "vi": "Lấy nhựa dẻo từ thân cây cao su (橡) làm cục tẩy mềm (皮) → cục tẩy, gôm.",
        "zh": "橡胶制成的文具，用于擦除铅笔字迹。",
    },
    "糖": {
        "radicals": "糖 = 米(hạt gạo/tinh bột) + 唐(chưng nấu)",
        "vi": "Hạt lương thực (米) nấu cô lại ngọt lịm (唐) → đường, viên kẹo.",
        "zh": "米（形）+ 唐（声）：甜味食品或糖果。",
    },
    "低": {
        "radicals": "低 = 亻(người) + 氐(cúi thấp)",
        "vi": "Người (亻) cúi đầu xuống sát đáy (氐) → thấp (mức độ, giá cả, chiều cao).",
        "zh": "亻+ 氐：向下俯低，与“高”相对。",
    },
    "答案": {
        "radicals": "答 = 竹 + 合(mở lời giải) · 案 = 宀 + 女 + 木(hồ sơ bàn)",
        "vi": "Lời giải khớp khít (答) ghi rõ trên bàn làm việc (案) → đáp án (标准答案 = đáp án chuẩn).",
        "zh": "答：解答；案：定案，问题的标准解答。",
    },
    "约会": {
        "radicals": "约 = 纟(sợi dây buộc hẹn) + 勺(môi múc) · 会 = 人 + 云(gặp gỡ)",
        "vi": "Buộc sợi chỉ đỏ hẹn ước (约) rồi cùng tụ họp gặp mặt (会) → hẹn hò, cuộc hẹn.",
        "zh": "约：约定时间；会：相聚见面，指按约定见面或恋爱约会。",
    },
    "百分之": {
        "radicals": "百(một trăm) · 分(chia phần) · 之(của)",
        "vi": "Một trăm (百) chia đều thành từng phần (分) của nó (之) → phần trăm (%).",
        "zh": "以一百为分母表示比例，后接具体数字（如：百分之五十 = 50%）。",
    },
    "篇": {
        "radicals": "篇 = 竹(thẻ tre xưa) + 扁(bản phẳng)",
        "vi": "Các thẻ tre (竹) xếp gọn thành từng trang phẳng (扁) → bài văn, thiên (lượng từ cho bài viết).",
        "zh": "竹：古人刻字竹简；扁：册页，量词，用于文章、报道等。",
    },
    "当时": {
        "radicals": "当(đúng lúc) · 时 = 日 + 寸(thời khắc)",
        "vi": "Đúng ngay khoảnh khắc mặt trời (日) điểm đúng tấc thời gian (寸) đó → lúc ấy, khi đó.",
        "zh": "当：恰逢；时：时候，指过去某件事情发生的那一刻。",
    },
    "可是": {
        "radicals": "可(có thể/chuyển ý) · 是(vậy mà là)",
        "vi": "Tưởng thế nhưng mà (可) thực tế lại là (是) chiều ngược lại → nhưng, tuy nhiên.",
        "zh": "转折连词，用于口语和书面语，表示前后意思相反或相对。",
    },
    "正确": {
        "radicals": "正(ngay thẳng) · 确 = 石(vững như đá) + 角",
        "vi": "Vừa ngay thẳng không lệch (正) lại chắc chắn vững như đá (确) → chính xác, đúng đắn.",
        "zh": "正：不偏不斜；确：确凿稳固，符合事实或标准。",
    },
    "理想": {
        "radicals": "理 = 王 + 里(đạo lý mạch lạc) · 想 = 相 + 心(suy nghĩ)",
        "vi": "Viên ngọc (王) soi rõ quy luật từng dặm đường (里) cùng trái tim hướng tới (想) → lý tưởng, ước mơ.",
        "zh": "理：道理规律；想：心之所向，对未来美好事物的想象与追求。",
    },
    "等": {
        "radicals": "等 = 竹(thẻ tre) + 寺(nơi giữ phép tắc)",
        "vi": "Cầm thẻ tre (竹) ngay ngắn đứng trước cổng chùa/công đường (寺) → đợi chờ; liệt kê: vân vân.",
        "zh": "本指整齐竹简，引申为等待、等同或列举未尽（例：水果、零食等）。",
    },
}


def get_mnemonic(hanzi: str) -> dict | None:
    return CORE_MNEMONICS.get(hanzi)

