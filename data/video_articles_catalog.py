"""22 Vietnamese educational articles converted from the Video entries in WHOOP_Articles_Videos_Podcasts.xlsx.

Independently written educational guides using <Tên App/>, verified sources,
worked numerical examples, and clear limitations. Clinical sign-off has not
been recorded.
"""

NEW_SOURCES = [
    {
        'id': 'S83',
        'title': 'Age-predicted maximal heart rate revisited',
        'url': 'https://pubmed.ncbi.nlm.nih.gov/11153730/',
        'publisher': 'Tanaka et al.; Journal of the American College of Cardiology',
        'kind': 'primary_study',
        'supports': 'Phương trình ước tính HRmax theo tuổi (208 − 0,7 × tuổi) và độ phân tán đáng kể giữa từng cá nhân.',
        'verification_method': 'direct_page',
        'checked_on': '2026-11-30',
        'doi': '10.1016/s0735-1097(00)01054-8',
        'pmid': '11153730',
        'bibliographic_citation': 'Tanaka H, Monahan KD, Seals DR. J Am Coll Cardiol. 2001;37(1):153–156.',
        'display_label': 'Nghiên cứu công thức ước tính nhịp tim tối đa theo tuổi',
    },
    {
        'id': 'S84',
        'title': 'Analyzing changes in respiratory rate to predict the risk of COVID-19 infection',
        'url': 'https://pubmed.ncbi.nlm.nih.gov/33301493/',
        'publisher': 'Miller et al.; PLoS ONE',
        'kind': 'primary_study',
        'supports': 'Nhịp thở khi ngủ thường ổn định ở người khỏe mạnh và có thể tăng khi có nhiễm trùng hô hấp; theo dõi xu hướng không thay thế xét nghiệm hay chẩn đoán y khoa.',
        'verification_method': 'direct_page',
        'checked_on': '2026-11-30',
        'doi': '10.1371/journal.pone.0243693',
        'pmid': '33301493',
        'bibliographic_citation': 'Miller DJ, Capodilupo JV, Lastella M, et al. PLoS One. 2020;15(12):e0243693.',
        'display_label': 'Nghiên cứu xu hướng nhịp thở qua đêm khi nhiễm trùng hô hấp',
    },
    {
        'id': 'S85',
        'title': 'Acute Effect of Alcohol Intake on Cardiovascular Autonomic Regulation During the First Hours of Sleep in a Large Real-World Sample of Finnish Employees: Observational Study',
        'url': 'https://pubmed.ncbi.nlm.nih.gov/29549064/',
        'publisher': 'Pietilä et al.; JMIR Mental Health',
        'kind': 'primary_study',
        'supports': 'Nghiên cứu quan sát ghi nhận rượu bia trước khi ngủ liên quan đến giảm HRV và tăng nhịp tim nghỉ trong những giờ ngủ đầu theo mức sử dụng.',
        'verification_method': 'direct_page',
        'checked_on': '2026-11-30',
        'doi': '10.2196/mental.9519',
        'pmid': '29549064',
        'bibliographic_citation': 'Pietilä J, Helander E, Korhonen I, et al. JMIR Ment Health. 2018;5(1):e23.',
        'display_label': 'Nghiên cứu ảnh hưởng của rượu bia lên HRV và nhịp tim khi ngủ',
    },
    {
        'id': 'S86',
        'title': 'Circadian Rhythms',
        'url': 'https://www.nigms.nih.gov/education/fact-sheets/Pages/circadian-rhythms',
        'publisher': 'NIGMS / NIH',
        'kind': 'public_health',
        'supports': 'Định nghĩa nhịp sinh học 24 giờ, vai trò nhân trên chéo thị (SCN), ánh sáng và hormone như melatonin trong điều hòa ngủ–thức.',
        'verification_method': 'direct_page',
        'checked_on': '2026-11-30',
        'doi': '',
        'pmid': '',
        'display_label': 'NIGMS / NIH: kiến thức cơ bản về nhịp sinh học',
    },
    {
        'id': 'S87',
        'title': 'Circadian Rhythm Disorders',
        'url': 'https://www.nhlbi.nih.gov/health/circadian-rhythm-disorders',
        'publisher': 'NHLBI / NIH',
        'kind': 'medical_reference',
        'supports': 'Rối loạn nhịp sinh học khi đồng hồ sinh học lệch với lịch sinh hoạt (làm ca, lệch múi giờ) và khi nào cần đánh giá y tế.',
        'verification_method': 'direct_page',
        'checked_on': '2026-11-30',
        'doi': '',
        'pmid': '',
        'display_label': 'NHLBI: rối loạn nhịp sinh học và ảnh hưởng sức khỏe',
    },
    {
        'id': 'S88',
        'title': 'About Sleep',
        'url': 'https://www.cdc.gov/sleep/about/index.html',
        'publisher': 'CDC',
        'kind': 'public_health',
        'supports': 'Vai trò của giấc ngủ đủ và đều đặn đối với phục hồi, chú ý ban ngày và thói quen vệ sinh giấc ngủ.',
        'verification_method': 'direct_page',
        'checked_on': '2026-11-30',
        'doi': '',
        'pmid': '',
        'display_label': 'CDC: tổng quan về giấc ngủ và thói quen ngủ lành mạnh',
    },
    {
        'id': 'S89',
        'title': 'WHOOP Journal Overview',
        'url': 'https://support.whoop.com/s/article/WHOOP-Journal-Overview?language=en_US',
        'publisher': 'WHOOP Support',
        'kind': 'product',
        'supports': 'Cách ghi nhận hành vi hằng ngày trong nhật ký thói quen để đối chiếu mối liên hệ thống kê với giấc ngủ và phục hồi; tương quan không chứng minh nhân quả.',
        'verification_method': 'direct_page',
        'checked_on': '2026-11-30',
        'doi': '',
        'pmid': '',
        'display_label': 'Tài liệu hệ thống tham khảo về nhật ký thói quen hằng ngày',
    },
]


VIDEO_ARTICLES = [
    {
        'n': 30,
        'original_title': 'Understanding Strain with Kristen Holmes',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Hiểu tải tập toàn diện',
        'title_vi': 'Ngày bận rộn có làm buổi tập nặng hơn? Đọc tải tập trong bức tranh cả ngày',
        'title_en': 'Reading training strain in the context of your whole day',
        'summary_vi': 'Cùng một lịch tập có thể nặng nhẹ khác nhau tùy giấc ngủ, công việc và cảm nhận cơ thể. Bài viết giúp bạn đặt điểm tải tập cạnh những yếu tố đó để chọn cường độ phù hợp.',
        'summary_en': 'The same training plan can feel lighter or heavier depending on your sleep, your workload and how your body feels. This article helps you set your strain score alongside those factors so you can choose the right intensity.',
        'takeaway_vi': 'Trước khi tăng cường độ, hãy đặt điểm tải tập cạnh giấc ngủ, mức đi lại trong ngày và cảm nhận gắng sức của chính bạn.',
        'takeaway_en': "Before you push the intensity, look at your strain score alongside your sleep, how much you've moved around today and how hard the effort actually feels to you.",
        'read_time': '4–5 phút',
        'read_time_en': '4–5 min',
        'sources': ['S01', 'S02', 'S04', 'S60', 'S61', 'S81'],
        'hero_ref': ('DM_AC_02', 'hero'),
        'hero_caption_vi': 'Xách đồ leo cầu thang giữa phố: những việc thường ngày như vậy cũng góp vào tải cả ngày, không chỉ buổi tập.',
        'hero_caption_en': 'Carrying bags up city stairs: everyday tasks like this add to whole-day strain, not only workouts.',
        'body': '''Tuần trước, bạn chạy 40 phút và về nhà vẫn thấy khỏe. Tuần này vẫn bài chạy ấy, nhưng sau một ngày họp liên tục, chạy việc ngoài đường và đêm trước chỉ ngủ được năm tiếng, đôi chân nặng trĩu ngay từ phút thứ mười.

Bài tập không đổi, nhưng cơ thể bạn hôm đó đã khác. Bài viết này giúp bạn đọc điểm tải tập trên <Tên App/> trong bối cảnh cả ngày, để chọn cường độ hợp lý thay vì cố đạt một con số.

## Vì sao cùng một bài tập mà hôm nay thấy nặng hơn?

Khoa học thể thao phân biệt hai loại tải. **Tải bên ngoài** là phần việc bạn làm: số phút, quãng đường, số hiệp tạ. **Tải bên trong** là cách cơ thể phản ứng với phần việc đó, thể hiện qua nhịp tim và cảm nhận gắng sức. [S60]

Hai loại tải này không phải lúc nào cũng đi cùng nhau. Tuyên bố đồng thuận về phục hồi trong thể thao nhấn mạnh rằng áp lực ngoài tập luyện cũng ảnh hưởng đến cân bằng giữa tải và hồi phục. Phản ứng còn khác nhau giữa người này với người kia, và ở chính một người qua từng giai đoạn. [S61]

## Điểm tải tập có tính cả lúc bạn không tập?

Có. Theo tài liệu của nhà sản xuất thang tải 0–21, điểm tải được ghi liên tục trong ngày, còn mỗi buổi tập có điểm riêng. [S01] [S02] Vì vậy, đi bộ nhiều, leo cầu thang hay bế con cũng có thể góp vào điểm tải cả ngày dù bạn chưa bấm ghi buổi tập nào. [S01]

Tuy vậy, con số không cho bạn biết *vì sao* hôm nay mình mệt: do thiếu ngủ, áp lực công việc hay sắp ốm. Phần đó bạn cần tự ghi nhận. Đây cũng là ước tính của thiết bị, không phải phép đo y khoa.

## Ví dụ: hai tuần, cùng một lịch tập

Số liệu dưới đây chỉ để minh họa, không phải kết quả đo thực tế:

| | Tuần nhẹ nhàng | Tuần bận rộn |
|---|---|---|
| Lịch tập | 3 buổi chạy 40 phút | 3 buổi chạy 40 phút |
| Giấc ngủ | Khoảng 7,5 giờ/đêm | Khoảng 5,5 giờ/đêm |
| Ngoài giờ tập | Làm văn phòng, ít đi lại | Chạy việc ngoài đường cả ngày |
| Cảm nhận gắng sức (0–10) | Khoảng 5 | Khoảng 8 |

Nhìn quãng đường, hai tuần giống hệt nhau. Nhưng nếu tính tải theo cảm nhận, tức số phút nhân điểm gắng sức 0–10 [S60], mỗi buổi tuần đầu là 40 × 5 = 200 đơn vị, còn tuần sau là 40 × 8 = 320 đơn vị. Cùng lịch tập, tải bên trong tăng khoảng 60%.

Trong tình huống như tuần thứ hai, giảm cường độ hoặc thêm một ngày nghỉ thường hợp lý hơn cố giữ tốc độ cũ, vì tiến bộ cần sự cân bằng giữa tải và hồi phục. [S61]

## Làm gì tiếp để cân bằng tải và hồi phục?

- **Hỏi nhanh trước khi tập:** Đêm qua ngủ thế nào? Hôm nay đã đi lại nhiều chưa? Cơ thể đang thấy ra sao?
- **Ghi điểm gắng sức sau buổi tập:** Đặt điểm 0–10 của bạn cạnh điểm tải trên <Tên App/>. Hai con số lệch nhau nhiều là tín hiệu đáng để ý.
- **Giữ ngày nhẹ cho thật nhẹ:** Đi bộ thư giãn, giãn cơ hoặc nghỉ hẳn sau ngày nặng hay đêm ngủ ngắn.
- **Đa dạng hình thức vận động:** WHO khuyến nghị người trưởng thành vận động aerobic đều đặn và tập tăng cường các nhóm cơ lớn ít nhất 2 ngày mỗi tuần. [S04]
- **Nhìn xu hướng theo tuần:** Một ngày điểm cao hay thấp chưa nói lên nhiều; chuỗi nhiều ngày mới cho bạn bức tranh rõ hơn.

## Khi nào cần dừng tập hoặc đi khám?

Thiết bị đeo không đo được tổn thương ở gân, cơ hay tình trạng tinh thần của bạn. Nếu một chỗ đau tăng dần qua nhiều buổi, hoặc mệt kéo dài dù đã giảm tải, hãy gặp nhân viên y tế.

Dừng tập ngay nếu bạn bị đau ngực, choáng, khó thở bất thường hoặc tim đập loạn khi gắng sức, bất kể điểm tải đang ở mức nào. Đau ngực dữ dội có thể là dấu hiệu cấp cứu, cần gọi hỗ trợ y tế ngay. [S81]''',
        'body_en': '''Last week you ran for 40 minutes and got home feeling great. This week it's the same run, but after a day of back-to-back meetings, errands all over town and only five hours of sleep the night before, your legs feel like lead from the tenth minute.

The workout hasn't changed, but your body that day has. This article helps you read the strain score on <Tên App/> in the context of your whole day, so you can choose a sensible intensity instead of chasing a number.

## Why does the same workout feel harder today?

Sports science separates two kinds of load. **External load** is the work you do: minutes, distance, sets. **Internal load** is how your body responds to that work, as shown by your heart rate and how hard the effort feels. [S60]

The two don't always move together. A consensus statement on recovery in sport stresses that stress outside training also affects the balance between load and recovery. Responses also vary from person to person, and within the same person over time. [S61]

## Does your strain score count time when you're not training?

Yes. According to the device maker's documentation for the 0–21 strain scale, strain is recorded continuously throughout the day, and each workout also gets its own score. [S01] [S02] So lots of walking, climbing stairs or carrying your child can all add to your day's strain, even if you haven't logged a single workout. [S01]

Still, the number can't tell you *why* you're tired today: lack of sleep, work stress or a cold coming on. That part is up to you to notice. It's also the device's estimate, not a medical measurement.

## Example: two weeks, same training plan

The figures below are for illustration only, not real measurements:

| | Easy week | Busy week |
|---|---|---|
| Training plan | 3 runs of 40 minutes | 3 runs of 40 minutes |
| Sleep | About 7.5 hours a night | About 5.5 hours a night |
| Outside training | Office work, little moving around | Running errands all day |
| Perceived exertion (0–10) | About 5 | About 8 |

On distance alone, the two weeks look identical. But if you calculate load from perceived effort, that is, minutes multiplied by a 0–10 exertion rating [S60], each session in the first week comes to 40 × 5 = 200 units, while in the second week it's 40 × 8 = 320 units. Same plan, but internal load rises by about 60%.

In a week like the second one, easing the intensity or adding a rest day usually makes more sense than forcing your usual pace, because progress depends on a balance between load and recovery. [S61]

## What to do next to balance load and recovery

- **Run a quick check before training:** How did you sleep last night? Have you been on your feet a lot today? How does your body feel right now?
- **Rate your effort after each workout:** Put your own 0–10 rating next to the strain score on <Tên App/>. A big gap between the two is worth paying attention to.
- **Keep easy days truly easy:** Go for a relaxed walk, stretch or take a full rest after a hard day or a short night.
- **Mix up how you move:** The WHO recommends that adults do regular aerobic activity and strengthen the major muscle groups on at least 2 days a week. [S04]
- **Look at weekly trends:** One high or low day doesn't say much; a run of several days gives you a clearer picture.

## When should you stop training or see a doctor?

A wearable can't measure damage to your tendons or muscles, or your mental state. If a sore spot gets steadily worse over several sessions, or you stay tired even after cutting back, see a health professional.

Stop exercising immediately if you get chest pain, dizziness, unusual shortness of breath or an irregular heartbeat during exertion, whatever your strain score says. Severe chest pain can be a sign of an emergency and needs immediate medical help. [S81]''',
    },
    {
        'n': 31,
        'original_title': 'Understanding Strain',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Khái niệm tải tập',
        'title_vi': 'Tải tập (Strain) là gì? Đọc đúng điểm cả ngày và điểm từng buổi',
        'title_en': 'What training strain measures: day strain versus activity strain',
        'summary_vi': 'Điểm tải tập cho biết cơ thể đã phải gắng sức đến đâu so với mức nền của chính bạn, không phải số calo hay độ đau cơ. Bài viết giải thích thang 0–21, khác biệt giữa điểm cả ngày và điểm từng buổi, và cách dùng chỉ số đúng vai trò.',
        'summary_en': "Your strain score shows how hard your body has had to work relative to your own baseline, not how many calories you burned or how sore your muscles are. This article explains the 0–21 scale, the difference between your whole-day score and your per-workout score, and how to use the metric for what it's meant for.",
        'takeaway_vi': 'Điểm tải tập đo mức gắng sức tương đối của riêng bạn; hãy dùng nó để nhìn xu hướng, không phải để chấm điểm buổi tập.',
        'takeaway_en': 'Your strain score measures your own relative effort; use it to spot trends, not to grade your workouts.',
        'read_time': '4–5 phút',
        'read_time_en': '4–5 min',
        'sources': ['S01', 'S02', 'S48', 'S58', 'S63', 'S71', 'S81'],
        'hero_ref': ('WH_17', 'hero'),
        'hero_caption_vi': 'Chạy bộ trên cầu trong thành phố; điểm tải tập tóm tắt mức gắng sức của từng buổi và của cả ngày.',
        'hero_caption_en': 'Jogging across a city bridge; strain summarises effort for each session and for the whole day.',
        'body': '''Hôm nay bạn đi bộ khá nhiều, tối tập thêm 45 phút yoga, nhưng điểm tải trên <Tên App/> vẫn ở mức thấp. Đồng nghiệp chạy 30 phút thì điểm cao hơn hẳn. Vậy ai đã tập "tốt" hơn?

Câu hỏi này không có đáp án, vì điểm tải không chấm điểm buổi tập. Nó cho biết cơ thể bạn đã phải gắng sức đến đâu. Hiểu đúng điều đó, bạn sẽ đọc biểu đồ nhẹ nhõm hơn nhiều.

## Điểm tải tập đo cái gì?

Theo tài liệu của nhà sản xuất, điểm tải (Strain) nằm trên thang 0–21, dựa trên thang cảm nhận gắng sức Borg, và được tính theo mức nền của từng người. [S02] Điểm phản ánh cả tải lên tim mạch lẫn tải lên cơ bắp. [S01]

Thang được chia thành bốn nhóm: nhẹ (0–9), vừa (10–13), cao (14–17) và hết sức (18–21). [S02] Đây là cách nhà sản xuất mô tả thiết bị, không phải tiêu chuẩn y khoa.

Điểm tải *không* phải số calo đã đốt, quãng đường đã đi hay mức độ đau mỏi cơ ngày hôm sau.

## Điểm cả ngày khác điểm từng buổi thế nào?

| | Điểm từng buổi (Activity Strain) | Điểm cả ngày (Day Strain) |
|---|---|---|
| Ghi khi nào | Trong một buổi tập được ghi lại | Liên tục suốt ngày [S02] |
| Gồm những gì | Gắng sức của riêng buổi đó | Cả buổi tập lẫn đi lại, việc nhà, leo cầu thang [S01] |
| Dùng để | Xem buổi tập đã nặng đến đâu | Xem cả ngày đòi hỏi cơ thể nhiều hay ít |

Lưu ý: điểm cả ngày không phải phép cộng thẳng các buổi tập. Lý do nằm ở cách thang đo được xây dựng, được giải thích trong bài về cách tính tải tập.

## Vì sao hai người cùng bài tập lại có điểm khác nhau?

CDC gợi ý tự chấm cường độ trên thang 0–10, trong đó mức vừa khoảng 5–6 và mức mạnh bắt đầu từ 7–8. [S58] Đây là cường độ *tương đối*: cùng một tốc độ, người này thấy nhẹ, người kia thấy nặng.

Ví dụ minh họa: Lan và Minh cùng chạy 5 km trong 35 phút. Lan chạy bộ nhiều năm, thấy buổi chạy khá nhẹ. Minh mới tập được hai tháng, gần như phải gắng hết sức. Vì điểm tải tính theo mức nền của từng người [S02], điểm của Minh nhiều khả năng cao hơn Lan, dù hai người đi cùng quãng đường.

## Điểm cao hơn có phải là buổi tập tốt hơn?

Không nhất thiết. Một buổi tập kỹ thuật, giãn cơ hay đi bộ phục hồi vẫn có giá trị dù điểm thấp.

Khuyến nghị của CDC cho người trưởng thành tính theo phút và cường độ trong cả tuần: ít nhất 150 phút mức vừa hoặc 75 phút mức mạnh, cùng 2 ngày tập tăng cường cơ bắp. [S63] Không có khuyến nghị nào yêu cầu bạn đạt một điểm tải cố định mỗi ngày.

## Làm gì tiếp?

- **Xem xu hướng theo tuần:** Tuần của bạn có xen kẽ ngày nặng và ngày nhẹ không?
- **Đặt mục tiêu theo mục đích buổi tập:** Buổi phục hồi mà điểm thấp nghĩa là bạn đã làm đúng.
- **Ghi đúng loại hoạt động:** Giúp bạn đọc lại lịch sử rõ ràng hơn.
- **Kiểm tra cách đeo khi số liệu bất thường:** Độ vừa của dây, vị trí đeo và chuyển động mạnh đều có thể ảnh hưởng dữ liệu. [S48]

## Khi nào cần dừng tập hoặc đi khám?

Điểm tải không thay thế việc đánh giá chấn thương hay tình trạng tim mạch. Nếu đau khớp tăng dần qua nhiều buổi, hãy trao đổi với nhân viên y tế.

Dừng tập ngay nếu bạn đau ngực, choáng váng, buồn nôn khi gắng sức hoặc khó thở nặng. Đau ngực dữ dội và khó thở nặng đột ngột là những tình huống cần gọi cấp cứu. [S71] [S81]''',
        'body_en': '''Today you walked quite a lot and added 45 minutes of yoga in the evening, yet your strain score on <Tên App/> is still low. A colleague ran for 30 minutes and scored much higher. So who had the "better" workout?

There's no answer, because a strain score doesn't grade workouts. It tells you how hard your body had to work. Once you understand that, reading your charts becomes a lot more relaxed.

## What does a strain score measure?

According to the device maker's documentation, strain sits on a 0–21 scale, is based on the Borg scale of perceived exertion, and is calculated relative to each person's own baseline. [S02] The score reflects both cardiovascular load and muscular load. [S01]

The scale is divided into four bands: light (0–9), moderate (10–13), high (14–17) and all out (18–21). [S02] This is how the device maker describes its product, not a medical standard.

A strain score is *not* the calories you burned, the distance you covered or how sore your muscles feel the next day.

## How is the whole-day score different from the per-workout score?

| | Per-workout score (Activity Strain) | Whole-day score (Day Strain) |
|---|---|---|
| When it's recorded | During a logged workout | Continuously throughout the day [S02] |
| What it includes | The effort of that workout alone | Workouts plus walking, housework, climbing stairs [S01] |
| Use it to | See how hard a workout was | See how much the whole day asked of your body |

Note: the whole-day score isn't simply the workouts added together. The reason lies in how the scale is built, which is explained in the article on how strain is calculated.

## Why do two people doing the same workout get different scores?

The CDC suggests rating your intensity on a 0–10 scale, where moderate is around 5–6 and vigorous starts at 7–8. [S58] This is *relative* intensity: at the same pace, one person finds it easy and another finds it hard.

An illustrative example: Lan and Minh both run 5 km in 35 minutes. Lan has been running for years and finds the run fairly easy. Minh started training just two months ago and has to give nearly everything. Because strain is calculated relative to each person's baseline [S02], Minh's score is likely to be higher than Lan's, even though they covered the same distance.

## Does a higher score mean a better workout?

Not necessarily. A technique session, a stretching session or a recovery walk is still valuable even with a low score.

The CDC's recommendations for adults are counted in minutes and intensity across the whole week: at least 150 minutes of moderate or 75 minutes of vigorous activity, plus 2 days of muscle-strengthening. [S63] No recommendation asks you to hit a fixed strain score every day.

## What to do next

- **Look at your weekly trend:** Does your week mix hard days with easy ones?
- **Set targets by the purpose of the workout:** A low score on a recovery day means you did it right.
- **Log the right activity type:** It makes your history clearer when you look back.
- **Check how you're wearing the device when the data looks odd:** Strap fit, wearing position and vigorous movement can all affect the data. [S48]

## When should you stop training or see a doctor?

A strain score is no substitute for assessing an injury or your heart health. If joint pain gets steadily worse over several sessions, talk to a health professional.

Stop exercising immediately if you have chest pain, light-headedness, nausea during exertion or severe shortness of breath. Severe chest pain and sudden severe breathlessness are situations that call for emergency help. [S71] [S81]''',
    },
    {
        'n': 32,
        'original_title': 'How is Strain calculated?',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Cách tính tải tập',
        'title_vi': 'Tải tập được tính thế nào? Vì sao hai buổi 8 điểm không thành 16',
        'title_en': 'How strain is calculated: heart rate, muscular load and a non-linear scale',
        'summary_vi': 'Điểm tải tập dựa trên nhịp tim so với mức nền cá nhân và ước tính tải cơ, trên một thang 0–21 càng lên cao càng khó tăng. Bài viết giải thích vì sao điểm không cộng thẳng và cách bổ sung dữ liệu cho buổi tập sức mạnh.',
        'summary_en': "Your strain score is based on your heart rate relative to your personal baseline plus an estimate of muscular load, on a 0–21 scale that gets harder to climb the higher you go. This article explains why scores don't simply add up and how to add extra data for strength sessions.",
        'takeaway_vi': 'Thang tải tập không tuyến tính: lên thêm một điểm ở mức cao đòi hỏi nhiều hơn ở mức thấp, nên đừng cộng hay quy đổi điểm như phép tính thông thường.',
        'takeaway_en': "The strain scale isn't linear: gaining one point near the top takes more than gaining one near the bottom, so don't add up or convert scores like ordinary numbers.",
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S01', 'S02', 'S07', 'S40', 'S48', 'S50', 'S60'],
        'hero_ref': ('WH_30', 'inline'),
        'hero_caption_vi': 'Nâng tạ đòn: nhịp tim hạ xuống khi nghỉ giữa hiệp, nên tải cơ cần được ghi thêm bằng số hiệp, số lần lặp và mức tạ.',
        'hero_caption_en': 'Barbell training: heart rate drops between sets, so muscular load is best logged with sets, reps and weight.',
        'body': '''Buổi sáng bạn chạy, <Tên App/> báo điểm tải buổi đó là 8. Buổi chiều bạn đạp xe thêm một buổi tương tự, cũng khoảng 8 điểm. Tối mở app, điểm cả ngày không phải 16, mà thấp hơn.

App không tính sai. Thang đo được thiết kế như vậy. Hiểu cách nó hoạt động sẽ giúp bạn không đọc nhầm các con số.

## Thang 0–21 "khó dần" ở phía trên nghĩa là gì?

Theo tài liệu của nhà sản xuất, thang tải không tuyến tính: để lên từ 16 lên 17 cần nhiều gắng sức hơn so với lên từ 4 lên 5. [S02]

Hãy hình dung một con dốc càng lên càng dựng đứng. Ở chân dốc, vài bước đã lên thêm một nấc. Gần đỉnh, bạn phải đi rất lâu mới lên thêm được một nấc. Vì vậy, một buổi 8 điểm thứ hai không đẩy điểm cả ngày lên gấp đôi.

Nhà sản xuất không công bố công thức đầy đủ, nên bạn không thể tự tính chính xác điểm cả ngày từ điểm các buổi. Điều chắc chắn duy nhất là phép cộng thẳng không áp dụng.

## Thiết bị dựa vào những thông tin nào?

1. **Nhịp tim so với mức nền của bạn:** Điểm tải được tính theo mức nền từng người [S02], dựa trên nhịp tim dự trữ (HRR), tức khoảng giữa nhịp tim nghỉ và nhịp tim tối đa của bạn. [S07]
2. **Mức và thời gian tim làm việc:** Điểm phản ánh tải tim mạch tích lũy trong buổi tập và suốt ngày. [S01]
3. **Tải cơ bắp:** Với một số hoạt động, tải cơ được ước tính tự động theo loại và thời lượng hoạt động; bạn cũng có thể ghi số hiệp, số lần lặp và mức tạ. [S40] Không phải hoạt động nào cũng có ước tính tải cơ tự động. [S50]

## Vì sao không nên quy đổi sang các cách tính khác?

Một cách tính tải phổ biến trong thể thao là **session-RPE**: lấy số phút nhân với điểm cảm nhận gắng sức 0–10. [S60]

Ví dụ minh họa: hai buổi, mỗi buổi 40 phút, điểm cảm nhận 6. Mỗi buổi được 40 × 6 = 240 đơn vị, hai buổi là 480 đơn vị. Cách này cộng thẳng, rất dễ tính tay.

Thang 0–21 thì không cộng thẳng. Hai hệ thống có đơn vị và cấu trúc khác nhau, nên đừng chia tỷ lệ để đổi điểm từ thang này sang thang kia. Điểm cảm nhận và điểm dựa trên nhịp tim cũng không mang cùng giá trị tuyệt đối. [S60]

## Vì sao nâng tạ nặng mà điểm tải lại thấp?

Khi tập tạ, bạn thường nghỉ vài phút giữa các hiệp. Nhịp tim tăng lên trong hiệp tập rồi hạ xuống lúc nghỉ, nên phần gắng sức tim mạch có thể trông thấp, dù cơ bắp đã làm việc rất nặng.

Gập cổ tay mạnh khi chống đẩy, kéo xà hay cầm tạ cũng có thể gây nhiễu tín hiệu. Độ vừa của dây và vị trí đeo đều ảnh hưởng đến dữ liệu. [S48]

Vì vậy, ghi lại số hiệp, số lần lặp và mức tạ là cách bổ sung dữ liệu hữu ích cho buổi tập sức mạnh. [S40]

## Làm gì tiếp?

- **Đọc điểm cả ngày như một tổng thể,** đừng cộng điểm các buổi để kiểm tra app.
- **Ghi nhật ký buổi tạ** (hiệp, lần lặp, mức tạ) ngay sau khi tập.
- **Ghi thêm điểm cảm nhận 0–10** cho mỗi buổi để có góc nhìn thứ hai.
- **Đeo đúng theo hướng dẫn của thiết bị,** nhất là khi tập các bài gập cổ tay nhiều.
- **So sánh điểm của bạn với chính bạn** theo thời gian, không so với người khác.

## Khi nào cần dừng tập hoặc đi khám?

Điểm tải là ước tính tham khảo, không cho biết cơ hay khớp có bị tổn thương. Đau tăng dần qua nhiều buổi tập là lý do nên gặp nhân viên y tế.

Dừng tập ngay nếu có đau ngực, choáng, khó thở bất thường hoặc mệt kiệt bất thường, dù điểm tải trên màn hình đang thấp.''',
        'body_en': '''You go for a run in the morning and <Tên App/> gives that session a strain score of 8. In the afternoon you add a similar bike ride, also around 8. When you open the app that evening, your whole-day score isn't 16. It's lower.

The app hasn't made a mistake. The scale is designed that way. Understanding how it works will stop you misreading the numbers.

## What does it mean that the 0–21 scale gets "harder" at the top?

According to the device maker's documentation, the strain scale is non-linear: going from 16 to 17 takes more effort than going from 4 to 5. [S02]

Picture a hill that gets steeper the higher you climb. At the bottom, a few steps take you up a level. Near the top, you have to keep going for a long time to gain one more level. That's why a second session scoring 8 doesn't double your whole-day score.

The device maker doesn't publish the full formula, so you can't work out your whole-day score exactly from your session scores. The only certainty is that simple addition doesn't apply.

## What information does the device rely on?

1. **Your heart rate relative to your baseline:** Strain is calculated relative to each person's baseline [S02], based on heart rate reserve (HRR), the range between your resting heart rate and your maximum heart rate. [S07]
2. **How hard and how long your heart works:** The score reflects cardiovascular load accumulated during workouts and throughout the day. [S01]
3. **Muscular load:** For some activities, muscular load is estimated automatically from the activity type and duration; you can also log your sets, reps and weights. [S40] Not every activity gets an automatic muscular load estimate. [S50]

## Why shouldn't you convert to other methods?

A common way of calculating training load in sport is **session-RPE**: multiply the number of minutes by a 0–10 perceived exertion rating. [S60]

An illustrative example: two sessions, each 40 minutes with an effort rating of 6. Each session comes to 40 × 6 = 240 units, so the two together make 480 units. This method adds up in a straight line and is easy to work out by hand.

The 0–21 scale doesn't add up in a straight line. The two systems have different units and structures, so don't scale scores proportionally to convert from one to the other. Perceived-effort scores and heart-rate-based scores don't carry the same absolute value either. [S60]

## Why is your strain score low after lifting heavy weights?

In strength training you usually rest a few minutes between sets. Your heart rate rises during the set and drops during the rest, so the cardiovascular part of the effort can look low even though your muscles have worked very hard.

Bending your wrist sharply during push-ups, pull-ups or while gripping weights can also disrupt the signal. Strap fit and wearing position both affect the data. [S48]

That's why logging your sets, reps and weights is a useful way to add data for strength sessions. [S40]

## What to do next

- **Read your whole-day score as a whole,** and don't add up your session scores to check the app.
- **Log your strength sessions** (sets, reps, weights) right after training.
- **Add a 0–10 effort rating** for each session for a second point of view.
- **Wear the device as its instructions describe,** especially for exercises with a lot of wrist bending.
- **Compare your scores with your own** over time, not with other people's.

## When should you stop training or see a doctor?

A strain score is a rough estimate for reference and can't tell you whether a muscle or joint has been injured. Pain that gets steadily worse over several sessions is a reason to see a health professional.

Stop exercising immediately if you have chest pain, dizziness, unusual shortness of breath or unusual exhaustion, even if the strain score on screen is low.''',
    },
    {
        'n': 33,
        'original_title': 'What is Zone 1?',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Vùng nhịp tim 1',
        'title_vi': 'Zone 1 là gì? Vùng nhịp tim nhẹ cho khởi động, hạ nhịp và ngày phục hồi',
        'title_en': 'Heart Rate Zone 1: warm-ups, cool-downs and active recovery',
        'summary_vi': 'Zone 1 là khoảng 40% đến dưới 60% nhịp tim dự trữ. Bài viết hướng dẫn tính mốc Zone 1 của riêng bạn, giải thích vì sao vùng nhẹ vẫn có giá trị và cách dùng nó trước, sau buổi tập và vào ngày nghỉ.',
        'summary_en': 'Zone 1 runs from about 40% to just under 60% of your heart rate reserve. This article shows you how to work out your own Zone 1 range, explains why an easy zone still has value, and how to use it before and after workouts and on rest days.',
        'takeaway_vi': 'Thời gian ở Zone 1 không phải tập "chưa đủ": đó là phần khởi động, hạ nhịp và phục hồi giúp bạn tập đều được lâu dài.',
        'takeaway_en': 'Time in Zone 1 isn\'t training that\'s "not enough": it\'s the warm-up, cool-down and recovery that help you keep training consistently for the long run.',
        'read_time': '4 phút',
        'read_time_en': '4 min',
        'sources': ['S04', 'S06', 'S07', 'S59', 'S81'],
        'hero_ref': ('WH_27', 'hero'),
        'hero_caption_vi': 'Hai người đi bộ thong thả trong công viên; vận động nhẹ kiểu này thường dùng để khởi động, hạ nhịp hoặc phục hồi chủ động.',
        'hero_caption_en': 'A couple walking in a park; easy movement like this is used for warm-ups, cool-downs and active recovery.',
        'body': '''Bạn đi bộ nhanh 20 phút sau bữa tối, mở <Tên App/> và thấy biểu đồ gần như toàn màu Zone 1. Câu hỏi đầu tiên thường là: "Vậy có tính là tập không?"

Có. Và Zone 1 còn làm được nhiều việc hơn bạn nghĩ, nhất là khi bạn biết dùng nó đúng lúc.

## Zone 1 là bao nhiêu nhịp tim với bạn?

Các vùng trên <Tên App/> được tính theo **nhịp tim dự trữ (HRR)**, tức khoảng giữa nhịp tim nghỉ (RHR) và nhịp tim tối đa (HRmax). Zone 1 là từ 40% đến dưới 60% HRR. [S06] [S07]

Công thức: **Nhịp tim tại mốc = RHR + tỷ lệ × (HRmax − RHR).**

Ví dụ với RHR 60 và HRmax 190 lần/phút, HRR là 190 − 60 = 130:

- Mốc 40%: 60 + 0,40 × 130 = **112 lần/phút**
- Mốc 60%: 60 + 0,60 × 130 = **138 lần/phút**

Vậy Zone 1 của người này là **112 đến dưới 138 lần/phút**. Dưới 112 là Zone 0, gồm lúc nghỉ hoặc vận động rất nhẹ.

Nếu bạn đọc tài liệu khác dùng % nhịp tim tối đa, con số sẽ thấp hơn nhiều: 60% của 190 chỉ là 114. Hai cách tính khác nhau, nên luôn kiểm tra nguồn đang nói %HRR hay %HRmax. [S07]

## Zone 1 cảm thấy như thế nào?

Thường bạn thở đều, nói chuyện thoải mái thành câu dài. Đi bộ thong thả, đạp xe nhẹ trên đường bằng, bơi chậm hay giãn cơ động thường rơi vào vùng này. Đây chỉ là mô tả tham khảo; cảm nhận của mỗi người có thể khác.

## Ba thời điểm Zone 1 hữu ích nhất

1. **Khởi động đầu buổi:** Vài phút ở Zone 1 giúp bạn chuyển từ trạng thái nghỉ sang vận động từ từ, trước khi lên các vùng cao hơn.
2. **Hạ nhịp cuối buổi:** Thay vì dừng đột ngột sau đoạn chạy nhanh, đi bộ chậm vài phút để nhịp tim hạ xuống dần.
3. **Ngày phục hồi chủ động:** Sau một buổi nặng, đi bộ nhẹ hay đạp xe chậm giúp bạn vẫn vận động mà không cộng thêm nhiều gánh nặng.

Ngay cả khi chỉ ở vùng nhẹ, vận động vẫn tốt hơn không vận động. [S04]

## Ví dụ một buổi phục hồi

Ví dụ minh họa cho ngày sau buổi chạy nặng: 30 phút đi bộ ngoài công viên, nhịp tim chủ yếu quanh 115–130 lần/phút với người có RHR 60, HRmax 190. Biểu đồ phần lớn là Zone 1, có thể lẫn một ít Zone 0 khi bạn dừng chờ đèn đỏ. Với mục đích phục hồi, đó là kết quả đúng.

## Vì sao đi bộ chậm mà vẫn lên Zone 1?

Trời nóng, mệt mỏi hay một số loại thuốc có thể làm nhịp tim khác ngày thường. [S59] Nhịp tim nghỉ và nhịp tim tối đa trên thiết bị cũng được cập nhật từ dữ liệu của bạn, nên các mốc vùng có thể dịch chuyển theo thời gian. [S07]

## Làm gì tiếp?

- **Tính mốc Zone 1 của bạn** từ RHR và HRmax đang hiển thị trên <Tên App/>.
- **Thêm 5–10 phút đầu và cuối buổi** ở Zone 1 (gợi ý thực hành, có thể điều chỉnh).
- **Lên lịch một ngày phục hồi chủ động** sau buổi nặng nhất tuần.
- **Kết hợp con số với cảm giác hơi thở;** khi hai thứ mâu thuẫn, ưu tiên cảm giác.

## Khi nào cần dừng tập hoặc đi khám?

Nếu bạn có bệnh tim hoặc dùng thuốc ảnh hưởng nhịp tim, hãy hỏi nhân viên y tế về khoảng nhịp tim phù hợp. [S59]

Dừng ngay nếu bạn choáng, khó thở bất thường hoặc đau ngực, dù chỉ đang ở Zone 1. Đau ngực dữ dội cần được xử trí cấp cứu. [S81]''',
        'body_en': '''You take a 20-minute brisk walk after dinner, open <Tên App/> and see a chart that's almost entirely Zone 1. The first question is usually: "So does that even count as exercise?"

It does. And Zone 1 can do more than you might think, especially when you know when to use it.

## What heart rate is Zone 1 for you?

The zones on <Tên App/> are based on **heart rate reserve (HRR)**, the range between your resting heart rate (RHR) and your maximum heart rate (HRmax). Zone 1 is 40% to just under 60% of HRR. [S06] [S07]

The formula: **Heart rate at a threshold = RHR + percentage × (HRmax − RHR).**

For example, with an RHR of 60 and an HRmax of 190 bpm, HRR is 190 − 60 = 130:

- 40% threshold: 60 + 0.40 × 130 = **112 bpm**
- 60% threshold: 60 + 0.60 × 130 = **138 bpm**

So this person's Zone 1 is **112 to just under 138 bpm**. Below 112 is Zone 0, which covers resting and very light movement.

If you read other material that uses % of maximum heart rate, the numbers will be much lower: 60% of 190 is only 114. The two methods differ, so always check whether a source is talking about %HRR or %HRmax. [S07]

## What does Zone 1 feel like?

You usually breathe steadily and can chat comfortably in long sentences. A leisurely walk, easy cycling on flat ground, slow swimming or dynamic stretching usually fall into this zone. This is only a rough description; everyone's sense of effort can differ.

## Three times when Zone 1 is most useful

1. **Warming up at the start:** A few minutes in Zone 1 helps you ease from rest into movement before moving up to higher zones.
2. **Cooling down at the end:** Instead of stopping abruptly after a fast stretch, walk slowly for a few minutes so your heart rate comes down gradually.
3. **Active recovery days:** After a hard session, an easy walk or a slow bike ride keeps you moving without adding much extra load.

Even if it's only in the easy zone, moving is still better than not moving. [S04]

## Example of a recovery session

An illustrative example for the day after a hard run: 30 minutes walking in the park, with heart rate mostly around 115–130 bpm for someone with an RHR of 60 and HRmax of 190. The chart is mostly Zone 1, perhaps with a little Zone 0 while you wait at red lights. For a recovery session, that's exactly the right result.

## Why does a slow walk still put you in Zone 1?

Hot weather, fatigue or some medications can make your heart rate differ from usual. [S59] Your resting and maximum heart rates on the device are also updated from your data, so your zone thresholds can shift over time. [S07]

## What to do next

- **Work out your Zone 1 range** from the RHR and HRmax shown on <Tên App/>.
- **Add 5–10 minutes at the start and end of a session** in Zone 1 (a practical suggestion you can adjust).
- **Schedule an active recovery day** after your hardest session of the week.
- **Combine the numbers with how your breathing feels;** when the two disagree, go with how you feel.

## When should you stop training or see a doctor?

If you have a heart condition or take medication that affects your heart rate, ask a health professional what heart rate range is right for you. [S59]

Stop immediately if you feel dizzy, unusually short of breath or have chest pain, even if you're only in Zone 1. Severe chest pain needs emergency care. [S81]''',
    },
    {
        'n': 34,
        'original_title': 'What is Zone 2?',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Vùng nhịp tim 2',
        'title_vi': 'Zone 2 là gì? Vì sao chạy "nhẹ" đúng vùng lại khó hơn bạn nghĩ',
        'title_en': 'Heart Rate Zone 2: steady endurance work and why easy is hard',
        'summary_vi': 'Zone 2 là khoảng 60% đến dưới 70% nhịp tim dự trữ. Bài viết giúp bạn tính mốc Zone 2, hiểu vì sao các nguồn khác nhau gọi tên vùng này khác nhau và cách giữ nhịp khi nhịp tim cứ trôi lên.',
        'summary_en': 'Zone 2 runs from about 60% to just under 70% of your heart rate reserve. This article helps you work out your Zone 2 range, understand why different sources label this zone differently, and keep it steady when your heart rate keeps drifting up.',
        'takeaway_vi': 'Giữ Zone 2 thường nghĩa là chạy chậm hơn bạn muốn; hãy để nhịp tim và hơi thở dẫn đường thay vì tốc độ quen thuộc.',
        'takeaway_en': "Staying in Zone 2 usually means going slower than you'd like; let your heart rate and breathing lead the way instead of your usual pace.",
        'read_time': '4–5 phút',
        'read_time_en': '4–5 min',
        'sources': ['S06', 'S07', 'S58', 'S59', 'S63', 'S81'],
        'hero_ref': ('LM_AC_01', 'inline'),
        'hero_caption_vi': 'Đạp xe đều nhịp trên đường quê; buổi tập ổn định, duy trì được lâu là kiểu buổi thường gắn với Zone 2.',
        'hero_caption_en': 'Steady cycling on a country road; long, even sessions are the typical Zone 2 workout.',
        'body': '''Bạn quyết định thử chạy Zone 2 vì nghe nói đó là cách xây sức bền. Năm phút đầu ổn, nhưng nhịp tim nhảy lên Zone 3 rất nhanh, và để giữ được Zone 2, bạn phải chạy chậm đến mức thấy ngại.

Nếu bạn từng gặp cảnh này, bạn không đơn độc. Bài viết giúp bạn hiểu Zone 2 của mình và vì sao giữ đúng vùng lại khó đến vậy.

## Zone 2 của bạn là bao nhiêu?

Trên <Tên App/>, Zone 2 là từ 60% đến dưới 70% nhịp tim dự trữ (HRR). [S06] [S07]

Ví dụ với nhịp tim nghỉ 60 và nhịp tim tối đa 190 lần/phút (HRR = 130):

- Mốc 60%: 60 + 0,60 × 130 = **138 lần/phút**
- Mốc 70%: 60 + 0,70 × 130 = **151 lần/phút**

Zone 2 của người này là **138 đến dưới 151 lần/phút**.

## Zone 2 có phải "cường độ vừa" theo khuyến nghị?

Không hẳn, và đây là chỗ dễ nhầm. Mỗi hệ thống phân loại cường độ theo một cách khác nhau.

AHA mô tả mức vừa vào khoảng 50–70% nhịp tim tối đa, mức mạnh khoảng 70–85%. [S59] Trong ví dụ trên, 138 ÷ 190 ≈ 73% và 151 ÷ 190 ≈ 79%. Như vậy, cùng một khoảng nhịp tim được gọi là Zone 2 theo %HRR nhưng lại rơi vào mức "mạnh" nếu tính theo bảng %HRmax của AHA.

CDC thì dùng cảm nhận: mức vừa là khi bạn nói chuyện được nhưng không hát được, tương đương 5–6 trên thang 0–10. [S58] CDC cũng lưu ý cường độ là tương đối với từng người.

Bài học: đừng mặc định "Zone 2 = mức vừa". Khi đọc tài liệu bên ngoài, kiểm tra họ dùng %HRR, %HRmax hay cảm nhận. [S07]

## Vì sao nhịp tim cứ trôi lên dù bạn chạy đều?

Bạn có thể thấy trên biểu đồ: tốc độ không đổi, nhưng nửa sau buổi chạy nhịp tim cao dần. Trời nóng, mệt mỏi hoặc thuốc đều có thể ảnh hưởng đến nhịp tim. [S59] Ở người mới tập, tốc độ chạy "nhẹ" quen thuộc cũng có thể đã quá sức để giữ Zone 2.

Cách xử lý đơn giản: giảm tốc, đi bộ nhanh xen kẽ vài phút, hoặc chọn cung đường bằng phẳng hơn.

## Ví dụ một buổi Zone 2

Ví dụ minh họa cho buổi 40 phút:

- 10 phút đi bộ nhanh rồi chạy rất chậm để khởi động.
- 25 phút chạy chậm, xen kẽ 1 phút đi bộ mỗi khi nhịp tim chạm khoảng 150.
- 5 phút đi bộ thả lỏng.

Sau buổi tập, xem biểu đồ phân bố vùng trên <Tên App/>. Nếu phần lớn 25 phút giữa nằm ở Zone 2, bạn đã làm đúng, dù tốc độ chậm hơn mong muốn.

## Zone 2 đóng góp gì cho mục tiêu sức khỏe?

CDC khuyến nghị người trưởng thành có ít nhất 150 phút vận động mức vừa hoặc 75 phút mức mạnh mỗi tuần, có thể chia nhỏ, ví dụ 30 phút trong 5 ngày. [S63] Các buổi Zone 2 đều đặn là một cách dễ duy trì để tích lũy số phút này. Hãy tự xếp loại theo cảm nhận của CDC thay vì chỉ dựa vào tên vùng.

## Làm gì tiếp?

- **Tính mốc Zone 2** từ RHR và HRmax trên <Tên App/>.
- **Chạy theo nhịp tim, không theo tốc độ** trong 2–3 tuần đầu.
- **Chấp nhận đi bộ xen kẽ;** đó không phải thất bại.
- **Kiểm tra cảm giác:** nói được thành câu nhưng không hát được.

## Khi nào cần dừng tập hoặc đi khám?

Nếu bạn có bệnh tim hoặc dùng thuốc ảnh hưởng nhịp tim, hãy hỏi nhân viên y tế về khoảng nhịp tim nên tập. [S59]

Dừng ngay nếu bạn đau tức ngực, chóng mặt hoặc khó thở bất thường. Đau ngực dữ dội cần được xử trí cấp cứu. [S81]''',
        'body_en': '''You decide to try Zone 2 running because you've heard it builds endurance. The first five minutes go fine, but your heart rate jumps into Zone 3 very quickly, and to stay in Zone 2 you have to run so slowly it feels a little embarrassing.

If this sounds familiar, you're not alone. This article helps you understand your own Zone 2 and why staying in it is so hard.

## What is your Zone 2?

On <Tên App/>, Zone 2 is 60% to just under 70% of heart rate reserve (HRR). [S06] [S07]

For example, with a resting heart rate of 60 and a maximum heart rate of 190 bpm (HRR = 130):

- 60% threshold: 60 + 0.60 × 130 = **138 bpm**
- 70% threshold: 60 + 0.70 × 130 = **151 bpm**

This person's Zone 2 is **138 to just under 151 bpm**.

## Is Zone 2 the "moderate intensity" in the guidelines?

Not exactly, and this is where it's easy to get confused. Each system classifies intensity differently.

The AHA describes moderate intensity as roughly 50–70% of maximum heart rate and vigorous as about 70–85%. [S59] In the example above, 138 ÷ 190 ≈ 73% and 151 ÷ 190 ≈ 79%. So the same heart rate range that counts as Zone 2 by %HRR falls into the "vigorous" band on the AHA's %HRmax chart.

The CDC uses how the effort feels: moderate is when you can talk but not sing, equivalent to 5–6 on a 0–10 scale. [S58] The CDC also notes that intensity is relative to each person.

The lesson: don't assume "Zone 2 = moderate". When you read outside material, check whether it uses %HRR, %HRmax or perceived effort. [S07]

## Why does your heart rate keep drifting up when you're running steadily?

You may see it on your chart: your pace stays the same, but in the second half of the run your heart rate creeps higher. Heat, fatigue or medication can all affect heart rate. [S59] For beginners, the "easy" pace you're used to may already be too hard to stay in Zone 2.

A simple fix: slow down, mix in a few minutes of brisk walking, or pick a flatter route.

## Example of a Zone 2 session

An illustrative example for a 40-minute session:

- 10 minutes of brisk walking, then very slow running to warm up.
- 25 minutes of slow running, with a 1-minute walk whenever your heart rate reaches about 150.
- 5 minutes of relaxed walking.

After the session, check the zone breakdown chart on <Tên App/>. If most of the middle 25 minutes is in Zone 2, you did it right, even if your pace was slower than you hoped.

## How does Zone 2 help your health goals?

The CDC recommends that adults get at least 150 minutes of moderate activity or 75 minutes of vigorous activity a week, which can be split up, for example 30 minutes on 5 days. [S63] Regular Zone 2 sessions are an easy-to-sustain way to build up those minutes. Classify your sessions using the CDC's effort-based approach rather than relying on the zone name alone.

## What to do next

- **Work out your Zone 2 range** from the RHR and HRmax on <Tên App/>.
- **Run by heart rate, not by pace** for the first 2–3 weeks.
- **Accept walk breaks;** they're not a failure.
- **Check how it feels:** you can speak in sentences but can't sing.

## When should you stop training or see a doctor?

If you have a heart condition or take medication that affects your heart rate, ask a health professional what heart rate range you should train in. [S59]

Stop immediately if you have chest pain or tightness, dizziness or unusual shortness of breath. Severe chest pain needs emergency care. [S81]''',
    },
    {
        'n': 35,
        'original_title': 'What is Zone 3?',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Vùng nhịp tim 3',
        'title_vi': 'Zone 3 là gì? Khi "vừa đủ mệt" mỗi buổi lại khiến bạn chững lại',
        'title_en': 'Heart Rate Zone 3: purposeful tempo work without the grey-zone trap',
        'summary_vi': 'Zone 3 là khoảng 70% đến dưới 80% nhịp tim dự trữ. Bài viết giúp bạn tính mốc Zone 3, nhận ra thói quen tập mọi buổi ở mức lưng chừng và cách dùng Zone 3 có chủ đích trong tuần.',
        'summary_en': 'Zone 3 runs from about 70% to just under 80% of your heart rate reserve. This article helps you work out your Zone 3 range, recognise the habit of doing every session at a middling effort, and use Zone 3 on purpose within your week.',
        'takeaway_vi': 'Zone 3 hữu ích khi được dùng có chủ đích; nếu buổi nào cũng rơi vào đây, bạn mất cả ngày thật nhẹ để hồi phục lẫn buổi thật nặng có mục tiêu.',
        'takeaway_en': 'Zone 3 is useful when you use it on purpose; if every session ends up here, you lose both the truly easy days you need to recover and the truly hard sessions with a clear goal.',
        'read_time': '4–5 phút',
        'read_time_en': '4–5 min',
        'sources': ['S06', 'S07', 'S58', 'S59', 'S61', 'S63', 'S81'],
        'hero_ref': ('MW_SXH_06', 'hero'),
        'hero_caption_vi': 'Nhóm chạy đường dài lúc sáng sớm; nhịp chạy tempo đều và hơi nhanh thường đưa nhịp tim vào Zone 3.',
        'hero_caption_en': 'Distance runners at dawn; a steady, slightly fast tempo pace often places heart rate in Zone 3.',
        'body': '''Bạn chạy bốn buổi một tuần, buổi nào cũng ở tốc độ "vừa đủ thấy mệt". Không quá sức, cũng không nhẹ nhàng. Vài tháng trôi qua, bạn vẫn thấy mệt đều đều nhưng tốc độ không khá hơn.

Mở biểu đồ trên <Tên App/>, phần lớn thời gian thường nằm ở Zone 3. Đây không phải vùng xấu, nhưng nó cần được dùng có chủ đích.

## Zone 3 của bạn là bao nhiêu?

Zone 3 là từ 70% đến dưới 80% nhịp tim dự trữ (HRR). [S06] [S07]

Với ví dụ nhịp tim nghỉ 60, nhịp tim tối đa 190 lần/phút (HRR = 130):

- Mốc 70%: 60 + 0,70 × 130 = **151 lần/phút**
- Mốc 80%: 60 + 0,80 × 130 = **164 lần/phút**

Zone 3 của người này là **151 đến dưới 164 lần/phút**.

## Zone 3 cảm thấy thế nào?

Hơi thở rõ ràng nặng hơn, nói chuyện được nhưng hay phải ngắt câu. Theo thang tự chấm 0–10 của CDC, mức mạnh bắt đầu từ khoảng 7–8. [S58] Nhiều người thấy Zone 3 nằm quanh ranh giới giữa vừa và mạnh, nhưng không có quy đổi chính xác giữa vùng nhịp tim và thang cảm nhận.

## Vì sao tập mọi buổi ở Zone 3 dễ làm bạn chững lại?

Tuyên bố đồng thuận về phục hồi trong thể thao nhấn mạnh tiến bộ đến từ sự cân bằng giữa tải tập và hồi phục. [S61] Khi buổi nào cũng ở mức lưng chừng, bạn hiếm có ngày đủ nhẹ để cơ thể hồi phục, cũng hiếm có buổi nặng được lên kế hoạch rõ ràng.

Kết quả thường gặp là cảm giác mệt kéo dài mà không biết vì sao. Phản ứng này khác nhau ở mỗi người, nên hãy quan sát chính mình. [S61]

## Ví dụ một tuần có Zone 3 đúng chỗ

Ví dụ minh họa cho người tập 4 buổi/tuần:

| Ngày | Buổi tập | Vùng chủ yếu |
|---|---|---|
| Thứ Hai | Chạy nhẹ 40 phút | Zone 1–2 |
| Thứ Tư | Khởi động 10 phút, chạy đều 20 phút, thả lỏng 10 phút | Zone 3 ở đoạn giữa |
| Thứ Sáu | Tập tạ toàn thân | Tùy bài |
| Chủ Nhật | Chạy dài chậm 60 phút | Zone 2 |

Trong ví dụ này, Zone 3 chỉ xuất hiện ở một đoạn 20 phút có mục tiêu rõ ràng, thay vì kéo dài cả tuần.

## Tính phút theo khuyến nghị thế nào?

CDC khuyến nghị ít nhất 150 phút mức vừa hoặc 75 phút mức mạnh mỗi tuần, hoặc kết hợp tương đương. [S63] Một phút mức mạnh tính tương đương hai phút mức vừa. Nếu một buổi Zone 3 khiến bạn thấy rất nặng theo cảm nhận, có thể tính phần đó là mức mạnh.

## Làm gì tiếp?

- **Đếm số buổi "lưng chừng"** trong 2 tuần gần nhất trên <Tên App/>.
- **Chọn 1 buổi** làm buổi Zone 3 có chủ đích, có khởi động và thả lỏng.
- **Hạ các buổi còn lại** xuống Zone 1–2 hoặc thay bằng tập sức mạnh.
- **Ghi lại cảm giác** sau 3–4 tuần để so sánh.

## Khi nào cần dừng tập hoặc đi khám?

Nếu bạn có bệnh tim, tăng huyết áp hoặc dùng thuốc ảnh hưởng nhịp tim, hãy hỏi nhân viên y tế trước khi tăng cường độ. [S59]

Dừng ngay nếu đau ngực, choáng váng hoặc khó thở bất thường khi tăng tốc. Đau ngực dữ dội cần gọi cấp cứu. [S81]''',
        'body_en': '''You run four times a week, every run at a pace that's "just tiring enough". Not too hard, not easy either. A few months go by, and you still feel steadily tired, yet you're no faster.

Open the chart on <Tên App/> and most of your time is usually in Zone 3. It isn't a bad zone, but it needs to be used on purpose.

## What is your Zone 3?

Zone 3 is 70% to just under 80% of heart rate reserve (HRR). [S06] [S07]

Using the example of a resting heart rate of 60 and a maximum heart rate of 190 bpm (HRR = 130):

- 70% threshold: 60 + 0.70 × 130 = **151 bpm**
- 80% threshold: 60 + 0.80 × 130 = **164 bpm**

This person's Zone 3 is **151 to just under 164 bpm**.

## What does Zone 3 feel like?

Your breathing is noticeably heavier; you can talk but often have to break up your sentences. On the CDC's 0–10 self-rating scale, vigorous starts at around 7–8. [S58] Many people find Zone 3 sits around the boundary between moderate and vigorous, but there's no exact conversion between heart rate zones and the effort scale.

## Why can doing every session in Zone 3 leave you stuck?

A consensus statement on recovery in sport stresses that progress comes from balancing training load with recovery. [S61] When every session is at a middling effort, you rarely get a day easy enough for your body to recover, and rarely a clearly planned hard session either.

A common result is lingering tiredness without knowing why. This response varies from person to person, so pay attention to your own. [S61]

## Example of a week with Zone 3 in the right place

An illustrative example for someone training 4 times a week:

| Day | Session | Main zone |
|---|---|---|
| Monday | Easy 40-minute run | Zone 1–2 |
| Wednesday | 10-minute warm-up, 20 minutes of steady running, 10-minute cool-down | Zone 3 in the middle section |
| Friday | Full-body strength training | Depends on the exercise |
| Sunday | Slow 60-minute long run | Zone 2 |

In this example, Zone 3 appears only in one 20-minute block with a clear goal, instead of stretching across the whole week.

## How do you count minutes toward the guidelines?

The CDC recommends at least 150 minutes of moderate activity or 75 minutes of vigorous activity a week, or an equivalent combination. [S63] One minute of vigorous activity counts as two minutes of moderate activity. If a Zone 3 session feels very hard to you, you can count that part as vigorous.

## What to do next

- **Count your "middling" sessions** over the last 2 weeks on <Tên App/>.
- **Pick 1 session** to be your purposeful Zone 3 session, with a warm-up and cool-down.
- **Bring the remaining sessions down** to Zone 1–2, or swap them for strength training.
- **Note how you feel** after 3–4 weeks so you can compare.

## When should you stop training or see a doctor?

If you have a heart condition or high blood pressure, or take medication that affects your heart rate, ask a health professional before increasing your intensity. [S59]

Stop immediately if you have chest pain, light-headedness or unusual shortness of breath when you speed up. Severe chest pain calls for emergency help. [S81]''',
    },
    {
        'n': 36,
        'original_title': 'What is Zone 4?',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Vùng nhịp tim 4',
        'title_vi': 'Zone 4 là gì? Tập ngắt quãng cường độ cao và đọc biểu đồ cho đúng',
        'title_en': 'Heart Rate Zone 4: hard intervals and the recovery they demand',
        'summary_vi': 'Zone 4 là khoảng 80% đến dưới 90% nhịp tim dự trữ. Bài viết giúp bạn tính mốc Zone 4, hiểu vì sao biểu đồ thường ghi ít phút Zone 4 hơn số phút bạn chạy nhanh, và cách xếp buổi nặng trong tuần.',
        'summary_en': 'Zone 4 runs from about 80% to just under 90% of your heart rate reserve. This article helps you work out your Zone 4 range, understand why your chart often logs fewer Zone 4 minutes than the minutes you spent running fast, and how to schedule hard sessions in your week.',
        'takeaway_vi': 'Zone 4 là vùng nặng có chủ đích: khởi động kỹ, chia thành hiệp ngắn và để đủ thời gian hồi phục giữa các buổi.',
        'takeaway_en': 'Zone 4 is a purposefully hard zone: warm up thoroughly, break it into short intervals and allow enough recovery time between sessions.',
        'read_time': '4–5 phút',
        'read_time_en': '4–5 min',
        'sources': ['S06', 'S07', 'S48', 'S58', 'S59', 'S61', 'S63', 'S81'],
        'hero_ref': ('MW_NUT_08', 'hero'),
        'hero_caption_vi': 'Tập máy chèo thuyền: các đoạn ngắt quãng nặng thường đẩy nhịp tim lên Zone 4 và cần thời gian phục hồi tương xứng.',
        'hero_caption_en': 'Rowing-machine intervals: hard repeats often push heart rate into Zone 4 and need matching recovery.',
        'body': '''Bạn vừa chạy 4 hiệp nhanh, mỗi hiệp 3 phút, thở dốc đến mức chỉ nói được vài từ. Về nhà mở <Tên App/>, biểu đồ lại ghi số phút Zone 4 ít hơn 12 phút bạn đã chạy nhanh. Thiết bị sai, hay bạn chưa đủ cố gắng?

Thường thì không phải cả hai. Bài viết giúp bạn đọc Zone 4 đúng cách và tập ở vùng này an toàn.

## Zone 4 của bạn là bao nhiêu?

Zone 4 là từ 80% đến dưới 90% nhịp tim dự trữ (HRR). [S06] [S07]

Với ví dụ nhịp tim nghỉ 60, nhịp tim tối đa 190 lần/phút (HRR = 130):

- Mốc 80%: 60 + 0,80 × 130 = **164 lần/phút**
- Mốc 90%: 60 + 0,90 × 130 = **177 lần/phút**

Zone 4 của người này là **164 đến dưới 177 lần/phút**.

Cảm giác thường gặp ở vùng này khớp với cách CDC mô tả mức mạnh: bạn không nói được quá vài từ mà không phải dừng lấy hơi. [S58] Đây là mô tả để tham khảo, không phải phép quy đổi chính xác.

## Vì sao biểu đồ ghi ít phút Zone 4 hơn bạn nghĩ?

Nhìn đường nhịp tim của một bài ngắt quãng, bạn thường thấy nó tăng dần trong mỗi hiệp chứ không bật thẳng lên. Nửa đầu hiệp có thể vẫn nằm ở Zone 3, chỉ phần sau mới vào Zone 4. Khi bạn chuyển sang nghỉ, nhịp tim cũng hạ xuống từ từ.

Ngoài ra, dây đeo lỏng, vị trí đeo và chuyển động mạnh có thể gây nhiễu tín hiệu. [S48] Vì vậy, hãy đọc Zone 4 cùng cảm nhận gắng sức của bạn, đừng chỉ dựa vào con số.

## Ví dụ một buổi ngắt quãng

Ví dụ minh họa, không phải giáo án cho mọi người:

- 10–15 phút khởi động, đi từ Zone 1 lên Zone 2.
- 4 hiệp chạy nhanh, mỗi hiệp 3 phút.
- Giữa các hiệp nghỉ 3 phút bằng đi bộ hoặc chạy rất chậm (3 quãng nghỉ).
- 10 phút thả lỏng.

Phần chính kéo dài 4 × 3 + 3 × 3 = 21 phút; cả buổi khoảng 41–46 phút. Trong 12 phút chạy nhanh, số phút được ghi ở Zone 4 có thể ít hơn vì nhịp tim cần thời gian để lên.

## Bao nhiêu Zone 4 mỗi tuần là đủ?

CDC cho biết 75 phút vận động mạnh mỗi tuần (hoặc kết hợp tương đương với mức vừa) đã đạt khuyến nghị cho người trưởng thành; nhiều hơn có thể mang thêm lợi ích. [S63] Bạn không cần dồn toàn bộ vào Zone 4.

Điều quan trọng hơn là xen kẽ ngày nhẹ hoặc nghỉ sau buổi nặng. Tiến bộ đến từ sự cân bằng giữa tải và hồi phục, và mức chịu đựng khác nhau ở mỗi người. [S61]

## Làm gì tiếp?

- **Tính mốc Zone 4** từ RHR và HRmax trên <Tên App/>.
- **Luôn khởi động trước** khi vào hiệp nhanh đầu tiên.
- **Không xếp hai buổi Zone 4 vào hai ngày liền nhau** khi mới bắt đầu.
- **Ghi cảm nhận 0–10** sau mỗi hiệp để đối chiếu với biểu đồ.

## Khi nào cần dừng tập hoặc đi khám?

Nếu bạn mới bắt đầu tập, có bệnh tim, tăng huyết áp hoặc dùng thuốc ảnh hưởng nhịp tim, hãy hỏi nhân viên y tế trước khi tập ở vùng cao. Một số thuốc có thể làm nhịp tim tối đa và vùng mục tiêu thấp hơn. [S59]

Dừng ngay nếu đau thắt ngực, hoa mắt hoặc khó thở cấp. Đau ngực dữ dội cần gọi cấp cứu. [S81]''',
        'body_en': '''You've just run 4 fast intervals of 3 minutes each, breathing so hard you could only get out a few words. At home you open <Tên App/>, and the chart shows fewer Zone 4 minutes than the 12 minutes you spent running fast. Is the device wrong, or did you not push hard enough?

Usually, neither. This article helps you read Zone 4 correctly and train in this zone safely.

## What is your Zone 4?

Zone 4 is 80% to just under 90% of heart rate reserve (HRR). [S06] [S07]

Using the example of a resting heart rate of 60 and a maximum heart rate of 190 bpm (HRR = 130):

- 80% threshold: 60 + 0.80 × 130 = **164 bpm**
- 90% threshold: 60 + 0.90 × 130 = **177 bpm**

This person's Zone 4 is **164 to just under 177 bpm**.

The way this zone usually feels matches the CDC's description of vigorous activity: you can't say more than a few words without pausing for breath. [S58] This is a description for reference, not an exact conversion.

## Why does the chart log fewer Zone 4 minutes than you expect?

Look at the heart rate line for an interval session and you'll usually see it climb gradually during each interval rather than jumping straight up. The first half of an interval may still be in Zone 3, with only the later part reaching Zone 4. When you switch to recovery, your heart rate also comes down gradually.

On top of that, a loose strap, wearing position and vigorous movement can disrupt the signal. [S48] So read Zone 4 together with how hard the effort feels, rather than relying on the number alone.

## Example of an interval session

An illustrative example, not a training plan for everyone:

- 10–15 minutes of warm-up, moving from Zone 1 up to Zone 2.
- 4 fast intervals of 3 minutes each.
- 3 minutes of recovery between intervals, walking or jogging very slowly (3 recovery periods).
- 10 minutes of cool-down.

The main set lasts 4 × 3 + 3 × 3 = 21 minutes; the whole session takes about 41–46 minutes. Of the 12 minutes of fast running, fewer minutes may be logged in Zone 4 because your heart rate needs time to climb.

## How much Zone 4 a week is enough?

The CDC says 75 minutes of vigorous activity a week (or an equivalent combination with moderate activity) meets the guidelines for adults; more may bring additional benefits. [S63] You don't need to put all of it into Zone 4.

What matters more is following hard sessions with easy days or rest. Progress comes from balancing load with recovery, and how much people can handle varies from person to person. [S61]

## What to do next

- **Work out your Zone 4 range** from the RHR and HRmax on <Tên App/>.
- **Always warm up** before your first fast interval.
- **Don't schedule Zone 4 sessions on two days in a row** when you're just starting out.
- **Rate your effort 0–10** after each interval to compare with your chart.

## When should you stop training or see a doctor?

If you're new to exercise, have a heart condition or high blood pressure, or take medication that affects your heart rate, ask a health professional before training in the higher zones. Some medications can lower your maximum heart rate and target zones. [S59]

Stop immediately if you have crushing chest pain, blurred vision or sudden shortness of breath. Severe chest pain calls for emergency help. [S81]''',
    },
    {
        'n': 37,
        'original_title': 'What is Zone 5?',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Vùng nhịp tim 5',
        'title_vi': 'Zone 5 là gì? Khi biểu đồ báo quá nhiều phút gắng sức tối đa',
        'title_en': 'Heart Rate Zone 5: near-maximal effort and checking your max heart rate',
        'summary_vi': 'Zone 5 là khoảng 90% đến 100% nhịp tim dự trữ, mức gắng sức gần tối đa và thường chỉ giữ được ngắn. Bài viết giải thích cách tính, vì sao Zone 5 đôi khi xuất hiện quá dễ và cách kiểm tra lại nhịp tim tối đa.',
        'summary_en': 'Zone 5 runs from about 90% to 100% of your heart rate reserve, a near-maximal effort you can usually hold only briefly. This article explains how to calculate it, why Zone 5 sometimes shows up too easily, and how to double-check your maximum heart rate.',
        'takeaway_vi': 'Nếu Zone 5 xuất hiện nhiều trong buổi tập bạn thấy chỉ hơi mệt, hãy kiểm tra nhịp tim tối đa và cách đeo trước khi kết luận về tim mình.',
        'takeaway_en': "If Zone 5 shows up a lot in a workout that felt only a little tiring, check your maximum heart rate setting and how you're wearing the device before drawing conclusions about your heart.",
        'read_time': '4–5 phút',
        'read_time_en': '4–5 min',
        'sources': ['S06', 'S07', 'S48', 'S58', 'S59', 'S81', 'S83'],
        'hero_ref': ('LM_AC_02', 'hero'),
        'hero_caption_vi': 'Các vận động viên bật xuất phát chạy nước rút; Zone 5 là mức gắng sức gần tối đa, chỉ giữ được trong thời gian ngắn.',
        'hero_caption_en': 'Sprinters driving out of the blocks; Zone 5 is near-maximal effort that can only be held briefly.',
        'body': '''Bạn chạy một buổi bình thường, thấy hơi mệt nhưng vẫn kiểm soát được. Mở <Tên App/>, biểu đồ báo 20 phút ở Zone 5, vùng gắng sức gần tối đa. Bạn bắt đầu lo: tim mình có vấn đề gì không?

Trước khi lo lắng, hãy kiểm tra hai thứ đơn giản: nhịp tim tối đa đang được đặt là bao nhiêu, và dây có được đeo đúng không.

## Zone 5 của bạn là bao nhiêu?

Zone 5 là từ 90% đến 100% nhịp tim dự trữ (HRR). [S06] [S07]

Với ví dụ nhịp tim nghỉ 60, nhịp tim tối đa 190 lần/phút (HRR = 130):

- Mốc 90%: 60 + 0,90 × 130 = **177 lần/phút**
- Mốc 100%: **190 lần/phút**

Zone 5 của người này là **177 đến 190 lần/phút**.

Ở vùng này, bạn gần như không nói được, chỉ vài từ là phải lấy hơi. [S58] Zone 5 thường chỉ duy trì được ngắn, trong các đoạn bứt tốc, không phải mục tiêu cho cả buổi.

## Vì sao Zone 5 có thể xuất hiện quá dễ?

**Lý do 1: nhịp tim tối đa đặt thấp hơn thực tế.** Công thức theo tuổi chỉ là ước tính trung bình. AHA dùng 220 trừ tuổi [S59]; một nghiên cứu khác đề xuất 208 − 0,7 × tuổi, và ghi nhận độ chênh giữa từng người là đáng kể. [S83]

Ví dụ minh họa: bạn 40 tuổi, nhịp tim nghỉ 60. Cả hai công thức đều cho khoảng 180 (220 − 40 = 180; 208 − 0,7 × 40 = 180). Giả sử nhịp tim tối đa thật của bạn là 194.

| | HRmax đặt 180 | HRmax thật 194 |
|---|---|---|
| HRR | 120 | 134 |
| Zone 4 | 156 đến dưới 168 | 167 đến dưới 181 |
| Zone 5 | Từ 168 | Từ 181 |

Khi chạy ở 170–180 lần/phút, thiết bị sẽ ghi Zone 5, dù thực ra bạn đang ở Zone 4. Không phải toàn bộ Zone 4 bị gán nhầm, nhưng phần trên của nó thì có, và đủ để biểu đồ trông đáng sợ hơn thực tế.

Thiết bị có thể ước tính và cập nhật nhịp tim tối đa từ dữ liệu của bạn, và cho phép tùy chỉnh. [S07] Nếu bạn từng ghi được nhịp tim cao hơn mức đang đặt trong một buổi gắng sức thật sự, hãy cân nhắc kiểm tra lại cài đặt.

**Lý do 2: tín hiệu bị nhiễu.** Dây đeo lỏng, vị trí đeo không phù hợp hoặc chuyển động mạnh có thể khiến cảm biến đọc sai, đôi khi bắt nhầm nhịp bước chân thành nhịp tim. [S48] Dấu hiệu dễ nhận: nhịp tim nhảy vọt lên đột ngột rồi giữ phẳng ở mức gần với tần số bước chạy.

## Dùng Zone 5 an toàn thế nào?

- Chỉ dùng trong đoạn bứt tốc ngắn khi nền thể lực đã vững.
- Luôn khởi động trước và thả lỏng sau bằng đi bộ chậm, không dừng khựng lại.
- Không cố "chạm trần" khi mệt hoặc thiếu ngủ; đó là lúc kỹ thuật dễ xuống và chấn thương dễ xảy ra.

## Làm gì tiếp?

- **Xem HRmax đang đặt** trên <Tên App/> và so với các buổi gắng sức gần đây.
- **Siết lại dây và đổi vị trí đeo** nếu đường nhịp tim có những đoạn nhảy vọt bất thường.
- **So sánh với cảm nhận:** nếu chỉ thấy 5–6/10 mà biểu đồ báo Zone 5, nhiều khả năng là vấn đề cài đặt hoặc tín hiệu.

## Khi nào cần dừng tập hoặc đi khám?

AHA lưu ý bảng nhịp tim mục tiêu chỉ là hướng dẫn trung bình; người có bệnh tim hoặc dùng thuốc nên hỏi nhân viên y tế về mức nhịp tim phù hợp. [S59] Nếu nhịp tim cao bất thường kèm cảm giác tim đập loạn, kể cả khi nghỉ, hãy đi khám.

Dừng tập ngay và tìm hỗ trợ y tế nếu đau ngực, ngất hoặc gần ngất, hay khó thở dữ dội. Đau ngực dữ dội cần gọi cấp cứu. [S81]''',
        'body_en': '''You go for an ordinary run and feel a bit tired but still in control. You open <Tên App/> and the chart shows 20 minutes in Zone 5, the near-maximal effort zone. You start to worry: is something wrong with my heart?

Before you worry, check two simple things: what your maximum heart rate is set to, and whether you're wearing the strap correctly.

## What is your Zone 5?

Zone 5 is 90% to 100% of heart rate reserve (HRR). [S06] [S07]

Using the example of a resting heart rate of 60 and a maximum heart rate of 190 bpm (HRR = 130):

- 90% threshold: 60 + 0.90 × 130 = **177 bpm**
- 100% threshold: **190 bpm**

This person's Zone 5 is **177 to 190 bpm**.

In this zone you can barely talk; a few words and you have to catch your breath. [S58] Zone 5 can usually be sustained only briefly, in short bursts of speed, and isn't a target for a whole session.

## Why can Zone 5 show up too easily?

**Reason 1: your maximum heart rate is set lower than it really is.** Age-based formulas are only average estimates. The AHA uses 220 minus your age [S59]; another study proposes 208 − 0.7 × age and notes that the variation between individuals is considerable. [S83]

An illustrative example: you're 40 with a resting heart rate of 60. Both formulas give about 180 (220 − 40 = 180; 208 − 0.7 × 40 = 180). Suppose your true maximum heart rate is 194.

| | HRmax set at 180 | True HRmax 194 |
|---|---|---|
| HRR | 120 | 134 |
| Zone 4 | 156 to just under 168 | 167 to just under 181 |
| Zone 5 | From 168 | From 181 |

When you run at 170–180 bpm, the device will log Zone 5 even though you're actually in Zone 4. Not all of Zone 4 gets mislabelled, but the upper part does, and that's enough to make the chart look scarier than reality.

The device can estimate and update your maximum heart rate from your data, and lets you customise it. [S07] If you've ever recorded a heart rate higher than your current setting during a genuinely all-out session, consider checking the setting again.

**Reason 2: signal interference.** A loose strap, an unsuitable wearing position or vigorous movement can make the sensor misread, sometimes picking up your running cadence as your heart rate. [S48] An easy giveaway: heart rate suddenly leaps up and then stays flat at a level close to your step rate.

## How do you use Zone 5 safely?

- Use it only for short bursts of speed once you have a solid fitness base.
- Always warm up first and cool down afterwards with a slow walk, rather than stopping dead.
- Don't try to "hit the ceiling" when you're tired or short on sleep; that's when technique slips and injuries happen more easily.

## What to do next

- **Check the HRmax that's set** on <Tên App/> and compare it with your recent all-out sessions.
- **Tighten the strap and change your wearing position** if your heart rate line has unusual sudden spikes.
- **Compare with how it feels:** if it only feels like 5–6/10 but the chart says Zone 5, it's most likely a settings or signal problem.

## When should you stop training or see a doctor?

The AHA notes that target heart rate charts are only average guidelines; people with heart conditions or who take medication should ask a health professional what heart rate level is right for them. [S59] If you have an unusually high heart rate along with a feeling that your heart is racing irregularly, even at rest, see a doctor.

Stop exercising immediately and seek medical help if you have chest pain, faint or nearly faint, or have severe shortness of breath. Severe chest pain calls for emergency help. [S81]''',
    },
    {
        'n': 38,
        'original_title': 'What is Max Heart Rate?',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Khái niệm nhịp tim tối đa',
        'title_vi': 'Nhịp tim tối đa (HRmax) là gì? Vì sao công thức theo tuổi chỉ là điểm xuất phát',
        'title_en': 'What is maximum heart rate, and why age formulas are only a starting point',
        'summary_vi': 'HRmax là mốc trên để chia vùng nhịp tim, không phải thước đo thể lực. Bài so sánh công thức 220 − tuổi và 208 − 0,7 × tuổi, kèm ví dụ cho thấy lệch vài nhịp làm vùng tập dịch chuyển ra sao.',
        'summary_en': "Max heart rate is the upper anchor for your heart rate zones, not a measure of fitness. This article compares the 220 − age and 208 − 0.7 × age formulas, with an example showing how a few beats' difference shifts your training zones.",
        'takeaway_vi': 'HRmax chủ yếu đi theo tuổi và khác nhau giữa từng người; công thức chỉ cho con số trung bình, hãy dùng làm điểm khởi đầu và cập nhật khi có kết quả kiểm tra đáng tin cậy.',
        'takeaway_en': 'Max heart rate mostly tracks age and varies from person to person; formulas only give an average, so use one as a starting point and update it when you have a reliable test result.',
        'read_time': '4 phút',
        'read_time_en': '4 min',
        'sources': ['S06', 'S07', 'S48', 'S59', 'S81', 'S83'],
        'hero_ref': ('LM_RC_02', 'hero'),
        'hero_caption_vi': 'Người chạy xem đồng hồ sau buổi tập; nhịp tim tối đa của từng người có thể lệch khá xa con số tính theo tuổi.',
        'hero_caption_en': 'A runner checks her watch after training; individual maximum heart rate can differ widely from age formulas.',
        'body': '''Bạn vừa cài <Tên App/>, nhập tuổi 35 và thấy nhịp tim tối đa được ước tính khoảng 185 nhịp/phút. Anh bạn cùng tuổi lại khoe đồng hồ ghi được 196 nhịp/phút trong một buổi chạy dốc. Vậy ai đúng?

Có thể cả hai. Con số tính theo tuổi chỉ là điểm xuất phát.

## HRmax là gì, và có phải càng cao càng khỏe?

HRmax (Maximum Heart Rate) là nhịp tim cao nhất cơ thể đạt được khi gắng sức đến mức tối đa. App dùng giá trị này làm mốc trên, cùng với nhịp tim nghỉ, để chia các vùng nhịp tim cho riêng bạn. [S07]

Khác với nhịp tim nghỉ, HRmax không phải thước đo thể lực. Một phân tích tổng hợp lớn cho thấy HRmax chủ yếu đi theo tuổi, giảm dần khi ta lớn tuổi, và hầu như không khác nhau giữa nam với nữ hay giữa người vận động nhiều với người ít vận động. [S83]

Vì vậy, HRmax 195 không có nghĩa là "khỏe hơn" người cùng tuổi có HRmax 178.

## Hai công thức phổ biến cho ra con số nào?

Công thức quen thuộc nhất là **220 − tuổi**. Hiệp hội Tim mạch Hoa Kỳ (AHA) coi các con số này là mức trung bình, chỉ nên dùng làm hướng dẫn chung. [S59]

Năm 2001, nhóm nghiên cứu của Tanaka gộp dữ liệu từ 351 nghiên cứu với hơn 18.000 người, rồi kiểm tra lại trong phòng thí nghiệm, và đề xuất công thức **208 − 0,7 × tuổi**. Nhóm này cũng nhận xét công thức 220 − tuổi cho số thấp hơn thực tế ở người lớn tuổi. [S83]

| Tuổi | 220 − tuổi | 208 − 0,7 × tuổi |
|---|---|---|
| 25 | 195 | 190,5 |
| 40 | 180 | 180 |
| 65 | 155 | 162,5 |

Ở tuổi 40, hai công thức cho cùng kết quả. Dưới 40 tuổi, chúng chênh nhau vài nhịp; trên 40 tuổi, khoảng cách tăng dần, đến 65 tuổi đã lệch khoảng 7–8 nhịp.

## Vì sao HRmax thật của bạn có thể lệch xa công thức?

Cả hai công thức đều là đường trung bình vẽ qua dữ liệu của rất nhiều người. Từng cá nhân vẫn phân tán quanh đường đó, nên hai người cùng tuổi có thể có HRmax thật khác nhau đáng kể. [S83] Ví dụ minh họa: hai người 35 tuổi, một người đo được 175, người kia 195, đều không có gì bất thường.

Một số loại thuốc cũng làm nhịp tim tối đa và vùng nhịp mục tiêu thấp hơn. [S59]

Ngoài ra, đỉnh mà đồng hồ ghi được chưa chắc là HRmax. Dây đeo lỏng hay cổ tay vung mạnh có thể tạo gai nhịp giả. [S48] Ngược lại, nếu bạn chưa từng tập thật nặng thì đỉnh đã ghi chỉ là đỉnh của những buổi đó, chưa phải trần của cơ thể.

## HRmax lệch vài nhịp thì vùng tập thay đổi bao nhiêu?

App tính vùng theo nhịp tim dự trữ (HRR): **mốc vùng = nhịp nghỉ + tỷ lệ % × (HRmax − nhịp nghỉ)**. Zone 2 bắt đầu từ 60% HRR, Zone 4 từ 80% HRR. [S06] [S07]

Ví dụ minh họa: một người 65 tuổi, nhịp nghỉ 60.

- Dùng 220 − tuổi (HRmax 155): HRR = 95. Zone 2 bắt đầu từ 60 + 0,6 × 95 = **117**; Zone 4 từ 60 + 0,8 × 95 = **136**.
- Dùng Tanaka (HRmax làm tròn 162): HRR = 102. Zone 2 bắt đầu từ khoảng **121**; Zone 4 từ khoảng **142**.

Chênh 7 nhịp ở HRmax kéo các mốc vùng dịch lên 4–6 nhịp. Một buổi đạp xe ở 138 nhịp/phút sẽ được tính là Zone 4 theo cách thứ nhất, nhưng chỉ là Zone 3 theo cách thứ hai.

## Làm gì tiếp?

- Cứ tập với giá trị ước tính ban đầu; không cần tự làm bài kiểm tra tối đa chỉ để "hoàn thiện hồ sơ".
- Nếu đã có kết quả từ một bài kiểm tra gắng sức có người giám sát, hãy nhập giá trị đó vào <Tên App/>. [S07]
- Thấy một đỉnh cao bất thường? Mở biểu đồ xem đó là một gai nhọn đơn lẻ hay một đoạn tăng dần khi bạn thật sự tăng tốc.
- Nếu đang dùng thuốc tim mạch hoặc thuốc ảnh hưởng nhịp tim, hỏi bác sĩ nên tập ở mức nhịp nào. [S59]

## Khi nào cần đi khám?

Nếu bạn có bệnh tim hoặc đang dùng thuốc, hãy hỏi nhân viên y tế về mức nhịp tim phù hợp trước khi tăng cường độ. [S59] Đừng tự thử gắng sức tối đa một mình nếu đã lâu không vận động.

Dừng tập ngay và gọi cấp cứu nếu xuất hiện đau hoặc tức ngực, khó thở bất thường, choáng váng hay ngất. Đây có thể là dấu hiệu của cơn đau tim. [S81]''',
        'body_en': '''You've just installed <Tên App/>, entered your age as 35, and see your max heart rate estimated at about 185 bpm. Then a friend the same age boasts that his watch logged 196 bpm on a hill run. So who's right?

Possibly both. The age-based number is only a starting point.

## What is max heart rate, and is higher better?

Max heart rate (HRmax) is the highest heart rate your body reaches at all-out effort. The app uses it as the upper anchor, together with your resting heart rate, to set heart rate zones that are personal to you. [S07]

Unlike resting heart rate, HRmax is not a measure of fitness. A large meta-analysis found that HRmax mostly tracks age, falling gradually as we get older, and barely differs between men and women or between active and sedentary people. [S83]

So an HRmax of 195 doesn't make you "fitter" than someone your age whose HRmax is 178.

## What numbers do the two common formulas give?

The best-known formula is **220 − age**. The American Heart Association (AHA) treats these figures as averages, to be used only as a general guide. [S59]

In 2001, Tanaka's research group pooled data from 351 studies covering more than 18,000 people, checked it again in the lab, and proposed the formula **208 − 0.7 × age**. The group also noted that 220 − age underestimates HRmax in older adults. [S83]

| Age | 220 − age | 208 − 0.7 × age |
|---|---|---|
| 25 | 195 | 190.5 |
| 40 | 180 | 180 |
| 65 | 155 | 162.5 |

At 40, the two formulas agree. Below 40 they differ by a few beats; above 40 the gap widens, reaching about 7–8 beats by age 65.

## Why might your real HRmax be far from the formula?

Both formulas are average lines drawn through data from a great many people. Individuals still scatter around that line, so two people of the same age can have quite different true HRmax values. [S83] To illustrate: two 35-year-olds, one measured at 175 and the other at 195, and neither is anything unusual.

Some medications also lower your maximum heart rate and target zones. [S59]

On top of that, the peak your watch records isn't necessarily your HRmax. A loose strap or a hard-swinging wrist can create false spikes. [S48] On the other hand, if you've never trained really hard, your recorded peak is just the peak of those sessions, not your body's ceiling.

## How much do your zones change if HRmax is off by a few beats?

The app sets zones using heart rate reserve (HRR): **zone threshold = resting HR + % × (HRmax − resting HR)**. Zone 2 starts at 60% HRR and Zone 4 at 80% HRR. [S06] [S07]

An illustrative example: a 65-year-old with a resting heart rate of 60.

- Using 220 − age (HRmax 155): HRR = 95. Zone 2 starts at 60 + 0.6 × 95 = **117**; Zone 4 at 60 + 0.8 × 95 = **136**.
- Using Tanaka (HRmax rounded to 162): HRR = 102. Zone 2 starts at about **121**; Zone 4 at about **142**.

A 7-beat difference in HRmax pushes the zone thresholds up by 4–6 beats. A bike ride at 138 bpm counts as Zone 4 under the first method, but only Zone 3 under the second.

## What to do next

- Just train with the initial estimate; there's no need to do a max test yourself only to "complete your profile".
- If you already have a result from a supervised exercise stress test, enter that value in <Tên App/>. [S07]
- Spotted an unusually high peak? Open the chart and check whether it's a single sharp spike or a gradual climb from when you genuinely picked up the pace.
- If you take heart medication or medicines that affect heart rate, ask your doctor what heart rate range to train in. [S59]

## When should you see a doctor?

If you have heart disease or take medication, ask a health professional about a suitable heart rate range before stepping up the intensity. [S59] Don't try an all-out effort on your own if you haven't been active for a long time.

Stop exercising immediately and call emergency services if you get chest pain or tightness, unusual shortness of breath, dizziness or fainting. These can be signs of a heart attack. [S81]''',
    },
    {
        'n': 39,
        'original_title': 'Understanding Average Heart Rate',
        'category': 'Activity',
        'sub_topic': 'Vận động',
        'metric': 'Nhịp tim trung bình',
        'title_vi': 'Nhịp tim trung bình: vì sao hai buổi cùng 135 nhịp/phút lại mệt khác hẳn nhau',
        'title_en': 'Average heart rate: why two sessions at 135 bpm can feel completely different',
        'summary_vi': 'Nhịp tim trung bình gộp cả khởi động, nghỉ và hạ nhiệt vào một con số. Ví dụ hai buổi 40 phút có cùng trung bình 135 cho thấy vì sao cần đọc kèm thời gian theo vùng và cảm nhận gắng sức.',
        'summary_en': 'Average heart rate folds your warm-up, rest breaks and cool-down into a single number. An example of two 40-minute sessions with the same 135 bpm average shows why you should read it alongside time in zones and how hard the session felt.',
        'takeaway_vi': 'Nhịp tim trung bình hữu ích để so các buổi cùng kiểu bài, nhưng che mất các đỉnh gắng sức; hãy đọc cùng thời gian theo vùng, nhịp cao nhất và cảm nhận của bạn.',
        'takeaway_en': 'Average heart rate is useful for comparing sessions of the same type, but it hides your hardest efforts; read it alongside time in zones, your peak heart rate and how you felt.',
        'read_time': '4 phút',
        'read_time_en': '4 min',
        'sources': ['S06', 'S48', 'S58', 'S59', 'S60', 'S80'],
        'hero_ref': ('LM_RC_01', 'inline'),
        'hero_caption_vi': 'Nhóm đạp xe trên đường; hai buổi có cùng nhịp tim trung bình vẫn có thể khác nhau nhiều về cách phân bố gắng sức.',
        'hero_caption_en': 'Cyclists on the road; two rides with the same average heart rate can distribute effort very differently.',
        'body': '''Hai buổi tối liền, bạn tập 40 phút và <Tên App/> đều báo nhịp tim trung bình 135 nhịp/phút. Buổi đầu bạn chạy đều, vừa chạy vừa nói chuyện được. Buổi sau chạy biến tốc, về nhà mệt rã rời.

Cùng một con số mà cảm giác khác hẳn. Lý do nằm ở chính cách tính trung bình.

## Nhịp tim trung bình thực ra cho bạn biết gì?

Nhịp tim trung bình (Average Heart Rate, Avg HR) là mức chung của mọi nhịp tim ghi được trong một khoảng thời gian: một buổi tập, một đêm ngủ hay cả ngày. Nó gộp tất cả vào một con số, kể cả lúc khởi động, lúc nghỉ giữa hiệp và lúc hạ nhiệt.

Con số này hữu ích để so những buổi cùng kiểu bài. Nhưng nó không cho biết nhịp tim đã dao động lên xuống thế nào, và cũng không cho biết bạn đã ở vùng cao bao lâu.

## Ví dụ: hai buổi 40 phút, cùng 135 nhịp/phút

Giả sử một người có nhịp nghỉ 60 và HRmax 190. Theo cách chia vùng bằng nhịp tim dự trữ, Zone 2 của họ là khoảng 138–151 và Zone 4 khoảng 164–177 nhịp/phút. [S06] Các số dưới đây là ví dụ minh họa.

| | Buổi A: chạy đều | Buổi B: chạy biến tốc |
|---|---|---|
| Cấu trúc | 5 phút khởi động (~115) + 30 phút chạy đều (~141) + 5 phút đi bộ (~120) | 10 phút khởi động (~115) + 8 lần × [1 phút chạy nhanh (~170) + 2 phút chạy chậm (~140)] + 6 phút hạ nhiệt (~110) |
| Vùng của phần chính | Zone 2 | 8 phút ở Zone 4 |
| Avg HR | (5×115 + 30×141 + 5×120) ÷ 40 ≈ **135** | (10×115 + 8×170 + 16×140 + 6×110) ÷ 40 ≈ **135** |

Cùng trung bình 135, nhưng buổi B có 8 phút ở Zone 4, trong khi buổi A không có phút nào. Trong các đoạn chạy nhanh, bạn khó nói được hết một câu. Ở buổi A, bạn vẫn trò chuyện thoải mái. Bài kiểm tra "nói chuyện" này là cách đơn giản để cảm nhận cường độ. [S58]

## Vì sao cảm giác mệt lại khác nhau đến vậy?

Cơ thể phản ứng với những đoạn gắng sức cao, chứ không chỉ với mức trung bình. Các đỉnh ngắn ở buổi B bị các đoạn khởi động và hồi phục "pha loãng" khi tính trung bình.

Vì thế, hãy ghi thêm mức gắng sức bạn cảm nhận sau mỗi buổi, ví dụ trên thang 0–10. Cách ghi cảm nhận gắng sức theo buổi tập đã được dùng trong nghiên cứu để theo dõi tải tập ở nhiều hình thức khác nhau. [S60]

## Nhịp tim trung bình cả ngày nói gì?

Với người lớn, nhịp tim nghỉ từ 60 đến 100 nhịp/phút được coi là bình thường; người tập luyện nhiều có thể thấp tới khoảng 40. [S59] Nhịp tim trong ngày còn thay đổi theo stress, lo âu, nội tiết, thuốc và mức vận động. [S59]

Vì vậy, một ngày đi lại nhiều hay một ngày căng thẳng có thể làm Avg HR cả ngày cao hơn dù bạn không tập nặng hơn. Hãy so con số này với những ngày tương tự của chính bạn, đừng so với người khác.

## Làm gì tiếp?

- Đọc Avg HR cùng nhịp cao nhất của buổi và thời gian ở từng vùng trên <Tên App/>. [S06]
- Chỉ so Avg HR giữa các buổi cùng kiểu bài, cùng quãng đường hoặc thời lượng.
- Kết thúc ghi buổi tập đúng lúc. Ngồi nghỉ thêm 15 phút mới bấm dừng sẽ kéo trung bình xuống.
- Ghi một điểm cảm nhận gắng sức sau mỗi buổi. [S60]
- Đeo dây vừa khít, đúng vị trí để hạn chế đoạn dữ liệu nhiễu hoặc bị mất. [S48]

## Khi nào cần đi khám?

Nếu nhịp tim lúc nghỉ thường xuyên trên 100, hoặc thấp bất thường kèm mệt lả, choáng váng, hãy đi khám. Người có bệnh tim hoặc đang dùng thuốc nên hỏi bác sĩ về mức nhịp tim phù hợp khi tập. [S59]

Cảm giác tim đập không đều, hồi hộp, khó thở hoặc chóng mặt cũng cần được bác sĩ đánh giá, vì đó có thể là dấu hiệu rối loạn nhịp như rung nhĩ. [S80]''',
        'body_en': '''Two evenings in a row, you train for 40 minutes and <Tên App/> reports an average heart rate of 135 bpm both times. The first session was a steady run where you could chat along the way. The second was an interval run, and you got home completely wiped out.

Same number, very different feeling. The reason lies in how an average is calculated.

## What does average heart rate actually tell you?

Average heart rate (Avg HR) is the overall level of every heartbeat recorded over a period of time: a workout, a night's sleep or a whole day. It rolls everything into one number, including your warm-up, the rests between sets and your cool-down.

That number is useful for comparing sessions of the same type. But it doesn't show how your heart rate rose and fell, or how long you spent in the higher zones.

## Example: two 40-minute sessions, both at 135 bpm

Say someone has a resting heart rate of 60 and an HRmax of 190. Using heart rate reserve to set zones, their Zone 2 is about 138–151 and Zone 4 about 164–177 bpm. [S06] The figures below are illustrative.

| | Session A: steady run | Session B: interval run |
|---|---|---|
| Structure | 5 min warm-up (~115) + 30 min steady running (~141) + 5 min walking (~120) | 10 min warm-up (~115) + 8 × [1 min fast (~170) + 2 min easy (~140)] + 6 min cool-down (~110) |
| Zone of the main set | Zone 2 | 8 min in Zone 4 |
| Avg HR | (5×115 + 30×141 + 5×120) ÷ 40 ≈ **135** | (10×115 + 8×170 + 16×140 + 6×110) ÷ 40 ≈ **135** |

Both average 135, but session B includes 8 minutes in Zone 4, while session A has none. During the fast reps, you'd struggle to finish a sentence. In session A, you could chat comfortably. This "talk test" is a simple way to sense intensity. [S58]

## Why does the fatigue feel so different?

Your body responds to the hard stretches, not just to the average. The short peaks in session B get "diluted" by the warm-up and recovery segments when everything is averaged.

So after each session, also note how hard it felt, for example on a 0–10 scale. Rating perceived effort per session has been used in research to track training load across many types of exercise. [S60]

## What does your all-day average heart rate say?

For adults, a resting heart rate of 60 to 100 bpm is considered normal; people who train a lot may be as low as about 40. [S59] Heart rate during the day also shifts with stress, anxiety, hormones, medication and how active you are. [S59]

So a day with lots of walking around, or a stressful day, can push your all-day Avg HR higher even if you didn't train harder. Compare this number with similar days of your own, not with other people.

## What to do next

- Read Avg HR together with the session's peak heart rate and time in each zone on <Tên App/>. [S06]
- Only compare Avg HR between sessions of the same type, distance or duration.
- Stop recording the workout at the right moment. Sitting around for another 15 minutes before hitting stop will drag the average down.
- Log a perceived-effort score after each session. [S60]
- Wear the strap snugly and in the right position to limit noisy or missing data. [S48]

## When should you see a doctor?

If your resting heart rate is regularly above 100, or unusually low along with exhaustion or dizziness, see a doctor. People with heart disease or who take medication should ask their doctor what heart rate is appropriate during exercise. [S59]

A feeling of an irregular heartbeat, palpitations, shortness of breath or dizziness should also be checked by a doctor, as these may be signs of an arrhythmia such as atrial fibrillation. [S80]''',
    },
    {
        'n': 40,
        'original_title': 'Understanding Recovery with Kristen Holmes',
        'category': 'Recovery',
        'sub_topic': 'Phục hồi và stress',
        'metric': 'Phục hồi và lối sống',
        'title_vi': 'Phục hồi không chỉ ở phòng tập: giấc ngủ, ánh sáng và stress trong 24 giờ',
        'title_en': 'Recovery beyond the gym: sleep, light and stress across your 24 hours',
        'summary_vi': 'Vì sao không tập nặng mà điểm phục hồi vẫn thấp? Bài giải thích cách giờ ngủ, ánh sáng, caffeine, rượu bia và stress cùng tác động lên phục hồi, kèm bản đồ thói quen theo thời điểm trong ngày.',
        'summary_en': "Why is your recovery score low even though you haven't trained hard? This article explains how sleep timing, light, caffeine, alcohol and stress combine to affect recovery, with a map of habits by time of day.",
        'takeaway_vi': 'Phục hồi phụ thuộc vào tổng áp lực trong cả ngày, không riêng buổi tập; ngủ đều giờ, hạn chế rượu bia và caffeine muộn, giảm stress buổi tối là những điểm bắt đầu dễ làm.',
        'takeaway_en': 'Recovery depends on your total load across the whole day, not just your workouts; regular sleep times, cutting back on alcohol and late caffeine, and easing evening stress are easy places to start.',
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S12', 'S34', 'S47', 'S61', 'S67', 'S72', 'S73', 'S74', 'S85'],
        'hero_ref': ('WH_26', 'hero'),
        'hero_caption_vi': 'Vươn vai trong phòng ngủ ngập nắng sớm; giấc ngủ, ánh sáng ban ngày và nhịp sinh hoạt đều góp phần vào phục hồi.',
        'hero_caption_en': 'A morning stretch in a sunlit bedroom; sleep, daylight and daily rhythm all shape recovery.',
        'body': '''Tuần này bạn không tập nặng hơn tuần trước, vậy mà điểm phục hồi trên <Tên App/> cứ thấp ba sáng liền. Nhìn lại mới thấy: hai đêm thức đến 1 giờ vì hạn nộp báo cáo, một bữa tiệc sinh nhật có bia, sáng nào cũng dậy vội.

Phục hồi không chỉ diễn ra trong phòng tập. Nó được quyết định bởi cả 24 giờ của bạn.

## Vì sao không tập nặng mà vẫn hồi phục kém?

Các chuyên gia thể thao trong một tuyên bố đồng thuận nhấn mạnh rằng để giữ phong độ, cần cân bằng giữa hồi phục và tổng áp lực, bao gồm cả tải tập lẫn các yêu cầu khác của cuộc sống. [S61] Công việc dồn dập, ngủ muộn hay đi lại nhiều đều cùng rút từ một "ngân sách" hồi phục.

Phản ứng với cùng một mức áp lực cũng khác nhau giữa người này với người kia, và khác cả ở chính bạn qua từng giai đoạn. [S61] Vì thế, so sánh với tuần trước của chính mình có ý nghĩa hơn so với lịch tập của người khác.

## Giấc ngủ giúp phục hồi theo cách nào?

Khi bạn chìm vào giấc ngủ không REM, huyết áp và nhịp tim giảm xuống. Giấc ngủ cũng tham gia vào hoạt động của hệ miễn dịch; người ngủ quá ít dễ bị cảm lạnh và nhiễm trùng hơn. [S67]

Người lớn thường cần khoảng 7–9 giờ ngủ mỗi đêm. [S72] Nhưng đủ giờ thôi chưa đủ: đồng hồ sinh học vận hành theo ánh sáng và lịch sinh hoạt, nên giờ ngủ và giờ thức ổn định giúp cơ thể dễ vào giấc hơn. [S73] [S74]

## Ánh sáng, caffeine và rượu bia ảnh hưởng thế nào?

**Ánh sáng** là tín hiệu chính chỉnh đồng hồ sinh học. Ánh sáng ban ngày giúp bạn tỉnh táo; ánh sáng mạnh buổi tối có thể đẩy giờ buồn ngủ muộn hơn. [S73]

**Caffeine** ngăn tác dụng của adenosine, chất tích tụ dần trong ngày và tạo cảm giác buồn ngủ. Một ly cà phê buổi chiều có thể làm bạn khó ngủ đúng giờ. [S73]

**Rượu bia**: một nghiên cứu trên hơn 4.000 người đi làm ở Phần Lan ghi nhận rượu bia làm giảm khả năng thư giãn của hệ tim mạch trong ba giờ ngủ đầu, theo mức tăng dần với lượng uống, kể cả khi chỉ uống ít. [S85]

## Stress tâm lý có làm giảm phục hồi không?

Có. Stress là một phần của tổng áp lực mà cơ thể phải xử lý. [S61] Những cách giảm stress được khuyến nghị khá giản dị: vận động đều, ngủ đủ, dành thời gian thư giãn, sắp xếp việc ưu tiên và giữ kết nối với người thân. [S34]

| Thời điểm | Việc nhỏ hỗ trợ phục hồi |
|---|---|
| Sáng | Dậy vào giờ tương đối cố định, ra ngoài đón ánh sáng tự nhiên [S73] [S74] |
| Chiều | Tránh caffeine quá muộn trong ngày [S73] |
| Tối | Hạn chế rượu bia, dành một khoảng thư giãn tách khỏi công việc [S85] [S34] |
| Đêm | Tạo cơ hội ngủ đủ khoảng 7–9 giờ [S72] |

## Đọc điểm phục hồi trên app thế nào cho hữu ích?

Theo tài liệu của nhà sản xuất thiết bị, điểm phục hồi buổi sáng được tóm tắt từ dữ liệu qua đêm như HRV, nhịp tim nghỉ và giấc ngủ, rồi so với mức nền gần đây của chính bạn. [S12] Đây là cách mô tả của hãng, không phải công cụ chẩn đoán.

Khi điểm giảm vài ngày liền mà lịch tập không đổi, hãy tự hỏi ba câu:

1. Giờ ngủ của mình có bị đẩy muộn hoặc thất thường không?
2. Tuần này có căng thẳng hơn, có uống rượu bia nhiều hơn không?
3. Mình có dấu hiệu sắp ốm như đau họng, mệt toàn thân không?

## Làm gì tiếp?

- Giữ giờ thức dậy ổn định trong 2 tuần, kể cả cuối tuần.
- Chọn một "điểm dừng" buổi tối: tắt việc, giảm ánh sáng mạnh.
- Ghi lại những tối có rượu bia, ngủ muộn hoặc căng thẳng để đối chiếu với điểm phục hồi trên <Tên App/>.
- Vào tuần nhiều áp lực công việc, cân nhắc giảm bớt một buổi tập nặng.

## Khi nào cần đi khám?

Nếu mất ngủ kéo dài, khó vào giấc hoặc hay thức giấc nhiều tuần liền, hãy gặp bác sĩ. Liệu pháp nhận thức hành vi cho mất ngủ (CBT-I) thường là lựa chọn đầu tiên. [S47]

Nếu stress khiến bạn không thể sinh hoạt bình thường, hoặc có ý nghĩ tự làm hại bản thân, hãy tìm hỗ trợ chuyên môn ngay. [S34] Mệt kiệt sức kéo dài dù đã nghỉ ngơi cũng là lý do cần đi khám.''',
        'body_en': '''You haven't trained any harder than last week, yet your recovery score on <Tên App/> has been low three mornings running. Looking back, it adds up: two nights up until 1 a.m. for a report deadline, a birthday party with beer, and a rushed start every morning.

Recovery doesn't just happen in the gym. It's shaped by all 24 hours of your day.

## Why is recovery poor when you haven't trained hard?

In a consensus statement, sports experts stress that sustaining performance means balancing recovery against your total load, which includes both training and the other demands of life. [S61] A crushing workload, late nights and lots of travel all draw on the same recovery "budget".

People also respond differently to the same amount of stress, and so do you at different stages of life. [S61] That's why comparing yourself with your own previous week means more than comparing with someone else's training plan.

## How does sleep help you recover?

As you drift into non-REM sleep, your blood pressure and heart rate drop. Sleep also plays a part in how your immune system works; people who sleep too little catch colds and infections more easily. [S67]

Adults generally need about 7–9 hours of sleep a night. [S72] But enough hours isn't the whole story: your body clock runs on light and daily routine, so steady bedtimes and wake times make it easier to fall asleep. [S73] [S74]

## How do light, caffeine and alcohol play in?

**Light** is the main signal that sets your body clock. Daylight helps you stay alert; bright light in the evening can push back the time you feel sleepy. [S73]

**Caffeine** blocks the effect of adenosine, a substance that builds up through the day and makes you feel sleepy. An afternoon coffee can make it hard to fall asleep on time. [S73]

**Alcohol**: a study of more than 4,000 working adults in Finland found that alcohol reduced the cardiovascular system's ability to relax during the first three hours of sleep, in step with how much was drunk, even at low amounts. [S85]

## Does psychological stress reduce recovery?

Yes. Stress is part of the total load your body has to handle. [S61] The recommended ways to ease stress are fairly simple: stay regularly active, get enough sleep, make time to relax, prioritise your tasks and stay connected with the people close to you. [S34]

| Time of day | Small habits that support recovery |
|---|---|
| Morning | Get up at a fairly consistent time and step outside into natural light [S73] [S74] |
| Afternoon | Avoid caffeine too late in the day [S73] |
| Evening | Cut back on alcohol and set aside some time to unwind away from work [S85] [S34] |
| Night | Give yourself the chance to sleep about 7–9 hours [S72] |

## How can you read the app's recovery score usefully?

According to the device maker's documentation, the morning recovery score is summarised from overnight data such as HRV, resting heart rate and sleep, then compared with your own recent baseline. [S12] That's the company's description, not a diagnostic tool.

When your score drops for several days while your training hasn't changed, ask yourself three questions:

1. Has my bedtime been pushed later or become irregular?
2. Has this week been more stressful, or have I been drinking more?
3. Do I have signs of getting sick, like a sore throat or feeling run-down all over?

## What to do next

- Keep a steady wake-up time for 2 weeks, weekends included.
- Pick an evening "cut-off point": stop working and dim bright lights.
- Note the evenings with alcohol, late nights or stress so you can compare them with your recovery score on <Tên App/>.
- In weeks with heavy work pressure, consider dropping one hard workout.

## When should you see a doctor?

If insomnia drags on, or you struggle to fall asleep or wake up often for weeks on end, see a doctor. Cognitive behavioural therapy for insomnia (CBT-I) is usually the first option. [S47]

If stress keeps you from functioning normally, or you have thoughts of harming yourself, seek professional help right away. [S34] Exhaustion that persists despite rest is also a reason to see a doctor.''',
    },
    {
        'n': 41,
        'original_title': "Will's Favorite Feature",
        'category': 'Recovery',
        'sub_topic': 'Phục hồi và stress',
        'metric': 'Nhật ký thói quen hằng ngày',
        'title_vi': 'Nhật ký thói quen: cách tìm ra điều gì thật sự ảnh hưởng đến phục hồi của bạn',
        'title_en': 'Habit journal: finding out what really affects your recovery',
        'summary_vi': 'Nhật ký thói quen giúp đối chiếu caffeine, rượu bia, stress hay giờ ăn tối với giấc ngủ và điểm phục hồi. Bài hướng dẫn chọn thói quen để ghi, đọc kết quả mà không nhầm tương quan với nhân quả, và tự làm thử nghiệm nhỏ.',
        'summary_en': 'A habit journal lets you compare caffeine, alcohol, stress or dinner timing against your sleep and recovery score. This article shows how to choose which habits to log, how to read the results without confusing correlation with causation, and how to run a small experiment of your own.',
        'takeaway_vi': 'Ghi đều vài thói quen trong vài tuần giúp bạn thấy mô hình của riêng mình; kết quả cho thấy mối liên quan, nên hãy kiểm chứng bằng cách thay đổi từng điều một.',
        'takeaway_en': 'Logging a few habits consistently for a few weeks helps you see your own patterns; the results show associations, so test them by changing one thing at a time.',
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S12', 'S27', 'S34', 'S47', 'S73', 'S85', 'S89'],
        'hero_ref': ('WH_10', 'hero'),
        'hero_caption_vi': 'Ghi nhật ký cạnh tách cà phê buổi sáng; ghi đều vài thói quen mỗi ngày giúp bạn thấy điều gì đi cùng những ngày phục hồi tốt.',
        'hero_caption_en': 'Journalling beside a morning coffee; logging a few habits daily shows what accompanies better recovery days.',
        'body': '''Sáng nay điểm phục hồi thấp, và bạn nghĩ ngay: "Chắc tại ly cà phê lúc 4 giờ chiều." Nhưng hôm qua bạn còn họp căng thẳng và đi ngủ lúc gần 1 giờ sáng. Rốt cuộc là do đâu?

Nhật ký thói quen hằng ngày ra đời để bạn bớt phải đoán. Ghi đều vài thói quen trong vài tuần, bạn sẽ thấy những mô hình lặp lại của riêng mình.

## Nhật ký thói quen hoạt động thế nào?

Theo tài liệu hướng dẫn của nhà sản xuất, bạn chọn một số hành vi muốn theo dõi, như uống caffeine, uống rượu bia hay mức căng thẳng. Mỗi sáng, bạn trả lời nhanh "có" hoặc "không" cho ngày hôm trước. Khi đã có đủ câu trả lời ở cả hai phía, hệ thống so sánh xem những ngày "có" thường đi kèm giấc ngủ và điểm phục hồi cao hơn hay thấp hơn. [S89]

Điểm phục hồi được tóm tắt từ dữ liệu qua đêm như HRV, nhịp tim nghỉ và giấc ngủ. [S12] Nhật ký bổ sung phần cảm biến không biết: hôm qua bạn đã sống thế nào.

## Nên ghi những thói quen nào?

Thay đổi hành vi bền vững thường bắt đầu từ mục tiêu nhỏ, cụ thể và việc tự theo dõi đều đặn. [S27] Áp dụng vào nhật ký: thay vì bật hàng chục mục rồi bỏ dở sau vài ngày, hãy bắt đầu với vài thói quen bạn thật sự nghi ngờ hoặc muốn thay đổi (gợi ý: 3–5 mục).

| Thói quen nên cân nhắc | Vì sao đáng theo dõi |
|---|---|
| Caffeine vào buổi chiều | Caffeine ngăn tác dụng của adenosine, chất tạo cảm giác buồn ngủ [S73] |
| Rượu bia buổi tối | Liên quan đến giảm thư giãn tim mạch trong những giờ ngủ đầu [S85] |
| Ngày căng thẳng | Stress ảnh hưởng giấc ngủ và sức khỏe nói chung [S34] |

## Ví dụ: đọc kết quả nhật ký thế nào cho đúng?

Ví dụ minh họa: sau 6 tuần, bạn có 10 ngày ghi "có uống rượu bia" và 32 ngày "không". Nhật ký cho thấy sáng sau những ngày có rượu bia, điểm phục hồi thường thấp hơn.

Kết quả này khớp với nghiên cứu trên hơn 4.000 người : những ngày có uống rượu bia, HRV trong các giờ ngủ đầu thấp hơn, và uống càng nhiều thì mức giảm càng rõ. [S85] Đây là tín hiệu đáng để bạn thử thay đổi.

Còn với cà phê lúc 4 giờ chiều, hãy cẩn thận. Nếu những ngày đó cũng là ngày tăng ca và ngủ muộn, nhật ký không tách được đâu là nguyên nhân chính.

## Vì sao "đi cùng nhau" chưa chắc là "gây ra"?

Nhật ký cho thấy mối liên quan thống kê, không chứng minh nguyên nhân. [S89] Có hai cái bẫy thường gặp:

- **Yếu tố gây nhiễu:** hai việc cùng xảy ra vì một nguyên nhân thứ ba. Cà phê muộn và điểm thấp có thể đều do ngày làm việc kéo dài.
- **Nhân quả ngược:** bạn uống thêm viên vitamin vì thấy sắp ốm. Điểm thấp hôm sau là do sắp ốm, không phải do vitamin.

## Biến nhật ký thành một thử nghiệm nhỏ

Chọn một câu hỏi cụ thể cho 2 tuần tới. Ví dụ: "Nếu ăn tối xong trước 20 giờ thay vì 22 giờ, mình có ngủ ngon hơn không?" Giữ các thói quen khác ổn định nhất có thể, chỉ thay đổi một điều.

Cuối 2 tuần, xem cả dữ liệu trên <Tên App/> lẫn cảm nhận của bạn: dễ vào giấc hơn không, sáng dậy có tỉnh hơn không. Nếu không thấy khác biệt, đó cũng là thông tin có ích.

## Làm gì tiếp?

- Chọn 3–5 thói quen bạn quan tâm nhất và bật trong nhật ký.
- Trả lời mỗi sáng, cùng một thời điểm, để không quên.
- Ghi trung thực cả ngày "không", vì app cần cả hai phía để so sánh.
- Sau vài tuần, chọn một thói quen có tín hiệu rõ nhất để thử thay đổi.

## Khi nào cần đi khám?

Nhật ký là công cụ tự quan sát, không phải công cụ chẩn đoán. Đừng tự ngưng hay đổi thuốc dựa trên kết quả nhật ký.

Nếu mất ngủ kéo dài nhiều tuần, hãy gặp bác sĩ; liệu pháp nhận thức hành vi cho mất ngủ (CBT-I) thường được dùng đầu tiên. [S47] Nếu stress làm bạn không thể sinh hoạt bình thường, hãy tìm hỗ trợ chuyên môn. [S34]''',
        'body_en': '''Your recovery score is low this morning, and your first thought is: "It must be that 4 p.m. coffee." But yesterday you also had a stressful meeting and went to bed close to 1 a.m. So what was it, really?

A daily habit journal exists so you have to guess less. Log a few habits consistently for a few weeks and you'll start to see patterns that repeat for you.

## How does the habit journal work?

According to the maker's guide, you choose a few behaviours you want to track, such as caffeine, alcohol or stress level. Each morning you give a quick "yes" or "no" for the previous day. Once there are enough answers on both sides, the system compares whether the "yes" days tend to come with better or worse sleep and recovery scores. [S89]

The recovery score is summarised from overnight data such as HRV, resting heart rate and sleep. [S12] The journal fills in what the sensors can't know: how you actually lived yesterday.

## Which habits should you log?

Lasting behaviour change usually starts with small, specific goals and regular self-monitoring. [S27] Applied to the journal: instead of switching on dozens of items and giving up after a few days, start with a few habits you genuinely suspect or want to change (suggestion: 3–5 items).

| Habits worth considering | Why they're worth tracking |
|---|---|
| Afternoon caffeine | Caffeine blocks the effect of adenosine, the substance that makes you feel sleepy [S73] |
| Evening alcohol | Linked to less cardiovascular relaxation in the first hours of sleep [S85] |
| Stressful days | Stress affects sleep and overall health [S34] |

## Example: how to read your journal results correctly

An illustrative example: after 6 weeks, you have 10 days logged as "had alcohol" and 32 days as "no". The journal shows that on mornings after drinking days, your recovery score tends to be lower.

This matches a study of more than 4,000 people: on days when they drank, HRV in the first hours of sleep was lower, and the more they drank, the bigger the drop. [S85] That's a signal worth acting on.

As for the 4 p.m. coffee, be careful. If those were also the days you worked late and went to bed late, the journal can't separate out which one was the main cause.

## Why "goes together" doesn't necessarily mean "causes"

The journal shows statistical associations; it doesn't prove cause. [S89] There are two common traps:

- **Confounding factors:** two things happen together because of a third cause. Late coffee and a low score could both stem from a long workday.
- **Reverse causation:** you take an extra vitamin because you feel something coming on. The low score the next day is because you're getting sick, not because of the vitamin.

## Turn your journal into a small experiment

Pick one specific question for the next 2 weeks. For example: "If I finish dinner before 20:00 instead of 22:00, do I sleep better?" Keep your other habits as steady as you can and change just one thing.

At the end of the 2 weeks, look at both your data on <Tên App/> and how you feel: is it easier to fall asleep, do you wake up more alert? If you see no difference, that's useful information too.

## What to do next

- Pick the 3–5 habits you care about most and switch them on in the journal.
- Answer every morning at the same time so you don't forget.
- Log the "no" days honestly too, because the app needs both sides to compare.
- After a few weeks, choose the habit with the clearest signal and try changing it.

## When should you see a doctor?

The journal is a self-observation tool, not a diagnostic tool. Don't stop or change any medication based on your journal results.

If insomnia goes on for weeks, see a doctor; cognitive behavioural therapy for insomnia (CBT-I) is usually the first approach. [S47] If stress keeps you from functioning normally, seek professional help. [S34]''',
    },
    {
        'n': 42,
        'original_title': 'What is Recovery?',
        'category': 'Recovery',
        'sub_topic': 'Phục hồi và stress',
        'metric': 'Khái niệm phục hồi',
        'title_vi': 'Phục hồi là gì? Vì sao cơ thể mạnh lên trong lúc bạn nghỉ',
        'title_en': 'What is recovery, and why your body gets stronger while you rest',
        'summary_vi': 'Buổi tập tạo kích thích, còn cơ thể thích nghi trong giai đoạn phục hồi. Bài giải thích phục hồi gồm những gì, khi nào nên nghỉ hẳn hay vận động nhẹ, và app nhìn phục hồi qua tín hiệu gián tiếp nào.',
        'summary_en': 'A workout provides the stimulus; your body adapts during recovery. This article explains what recovery involves, when to rest completely or keep moving lightly, and which indirect signals the app uses to gauge recovery.',
        'takeaway_vi': 'Phục hồi là sự cân bằng giữa áp lực và nghỉ ngơi; ngày nghỉ, giấc ngủ và bữa ăn sau tập là một phần của kế hoạch, còn điểm phục hồi chỉ là gợi ý về xu hướng.',
        'takeaway_en': 'Recovery is a balance between stress and rest; rest days, sleep and post-workout meals are part of the plan, and your recovery score is only a hint about the trend.',
        'read_time': '4–5 phút',
        'read_time_en': '4–5 min',
        'sources': ['S06', 'S12', 'S30', 'S59', 'S61', 'S67', 'S71', 'S72', 'S81'],
        'hero_ref': ('DM_RC_02', 'inline'),
        'hero_caption_vi': 'Ngồi nghỉ và uống nước sau buổi tập; cơ thể thích nghi và mạnh lên trong khoảng nghỉ giữa các buổi.',
        'hero_caption_en': 'Resting and drinking water after a workout; the body adapts during the rest between sessions.',
        'body': '''Sáng thứ Hai bạn tập squat nặng, đến thứ Tư chân vẫn còn ê ẩm, leo cầu thang cũng ngại. Bạn tự hỏi: mình đang yếu đi hay đang mạnh lên?

Câu trả lời nằm ở giai đoạn phục hồi. Buổi tập tạo ra kích thích; cơ thể thích nghi và khỏe lên khi được nghỉ đủ sau đó.

## Phục hồi là gì?

Phục hồi là quá trình cơ thể và tinh thần lấy lại trạng thái cân bằng sau tập luyện và các áp lực khác trong cuộc sống. Tuyên bố đồng thuận của các chuyên gia thể thao coi sự cân bằng giữa áp lực và phục hồi là điều kiện cốt lõi để duy trì phong độ. [S61]

Khi phục hồi không theo kịp áp lực, nguy cơ là hồi phục không đủ, quá tải kéo dài, hội chứng tập quá sức, chấn thương hoặc ốm. Theo dõi phục hồi có hệ thống chính là để phòng những điều đó. [S61]

Nói đơn giản: ngày nghỉ và giấc ngủ là một phần của kế hoạch tập, không phải sự lười biếng.

## Trong lúc bạn nghỉ, cơ thể làm những gì?

**Nạp lại năng lượng.** Carbohydrate giúp bù lượng glycogen đã dùng trong buổi tập, còn protein hỗ trợ cơ thích nghi sau vận động. [S30]

**Cho tim mạch dịu xuống.** Khi bạn vào giấc ngủ không REM, nhịp tim và huyết áp giảm xuống. [S67]

**Hỗ trợ miễn dịch.** Giấc ngủ tham gia điều hòa hệ miễn dịch; người ngủ quá ít dễ bị cảm lạnh và nhiễm trùng hơn. [S67]

**Hồi phục tinh thần.** Phục hồi gồm cả mặt tâm lý, không chỉ thể chất. Một tuần căng thẳng có thể làm bạn chưa sẵn sàng dù cơ bắp đã hết mỏi. [S61]

## Phục hồi thụ động hay chủ động: chọn thế nào?

| Hình thức | Phù hợp khi | Ví dụ |
|---|---|---|
| Thụ động | Sau buổi rất nặng, thiếu ngủ nhiều, đang đau hoặc có dấu hiệu ốm | Nghỉ tập, ưu tiên ngủ và ăn đủ |
| Chủ động | Cơ hơi mỏi sau buổi vừa, tinh thần vẫn tỉnh táo | Đi bộ nhẹ, đạp xe rất nhẹ ở Zone 1 (40–60% nhịp tim dự trữ) [S06] |

Ví dụ minh họa: với nhịp nghỉ 60 và HRmax 190, Zone 1 nằm khoảng 112–138 nhịp/phút (60 + 0,4 × 130 = 112; 60 + 0,6 × 130 = 138). [S06] Bạn có thể dùng vùng này để giữ buổi phục hồi chủ động thật sự nhẹ.

## App nhìn phục hồi qua những tín hiệu nào?

Thiết bị đeo không thể xét nghiệm máu hay nhìn thấy sợi cơ. Theo tài liệu của nhà sản xuất, điểm phục hồi được tóm tắt từ các tín hiệu gián tiếp qua đêm như HRV, nhịp tim nghỉ và giấc ngủ, so với mức nền của chính bạn. [S12]

Mỗi tín hiệu đều chịu nhiều tác động. Ví dụ, nhịp tim có thể thay đổi theo stress, lo âu, nội tiết và thuốc. [S59] Vì vậy, điểm phục hồi là gợi ý về xu hướng, cần đọc cùng cảm nhận của bạn.

## Làm gì tiếp?

- Xếp lịch có ngày nặng, ngày nhẹ và ngày nghỉ xen kẽ, thay vì dồn các buổi nặng liên tiếp. [S61]
- Tạo cơ hội ngủ khoảng 7–9 giờ mỗi đêm. [S72]
- Ăn bữa có carbohydrate và protein sau buổi tập dài hoặc nặng. [S30]
- Mỗi sáng, ghi thêm một dòng cảm nhận (mỏi chân, buồn ngủ, hào hứng) cạnh điểm phục hồi trên <Tên App/>.
- Không coi điểm cao là "giấy phép" tập quá sức, cũng không coi điểm thấp là "án phạt".

## Khi nào cần đi khám?

Đau khu trú ở khớp hay cơ kèm sưng, hoặc đau không giảm sau vài ngày nghỉ, cần được kiểm tra thay vì chờ điểm phục hồi tăng. Mệt kéo dài nhiều tuần dù đã nghỉ cũng nên đi khám.

Khó thở nặng hoặc xuất hiện đột ngột cần chăm sóc y tế khẩn cấp. [S71] Đau hoặc tức ngực, nhất là khi lan ra tay, hàm hoặc kèm vã mồ hôi, cần gọi cấp cứu ngay. [S81]''',
        'body_en': '''You did heavy squats on Monday morning, and by Wednesday your legs are still sore enough that even the stairs feel like a chore. You wonder: am I getting weaker or stronger?

The answer lies in recovery. Training provides the stimulus; your body adapts and gets stronger when it gets enough rest afterwards.

## What is recovery?

Recovery is the process by which your body and mind regain their balance after training and the other stresses of life. A consensus statement from sports experts treats the balance between stress and recovery as a core condition for sustaining performance. [S61]

When recovery can't keep up with stress, the risks are under-recovery, prolonged overreaching, overtraining syndrome, injury or illness. Tracking recovery systematically is meant to prevent exactly that. [S61]

Put simply: rest days and sleep are part of your training plan, not laziness.

## What does your body do while you rest?

**Refuels.** Carbohydrate helps replace the glycogen used during your workout, while protein supports your muscles in adapting to exercise. [S30]

**Lets your heart and circulation settle.** As you enter non-REM sleep, your heart rate and blood pressure drop. [S67]

**Supports immunity.** Sleep helps regulate the immune system; people who sleep too little catch colds and infections more easily. [S67]

**Restores the mind.** Recovery has a psychological side, not just a physical one. A stressful week can leave you not ready to go even when your muscles are no longer sore. [S61]

## Passive or active recovery: how to choose?

| Type | Suits you when | Examples |
|---|---|---|
| Passive | After a very hard session, after a lot of lost sleep, when you're in pain or showing signs of illness | Skip training, prioritise sleep and eating enough |
| Active | Muscles slightly tired after a moderate session, mind still alert | Easy walking, very light cycling in Zone 1 (40–60% of heart rate reserve) [S06] |

An illustrative example: with a resting heart rate of 60 and an HRmax of 190, Zone 1 is about 112–138 bpm (60 + 0.4 × 130 = 112; 60 + 0.6 × 130 = 138). [S06] You can use this zone to keep an active recovery session genuinely easy.

## Which signals does the app use to gauge recovery?

A wearable can't run a blood test or see your muscle fibres. According to the maker's documentation, the recovery score is summarised from indirect overnight signals such as HRV, resting heart rate and sleep, compared with your own baseline. [S12]

Each signal is affected by many things. For example, heart rate can shift with stress, anxiety, hormones and medication. [S59] So the recovery score is a hint about the trend, to be read alongside how you feel.

## What to do next

- Plan a mix of hard days, easy days and rest days, rather than stacking hard sessions back to back. [S61]
- Give yourself the chance to sleep about 7–9 hours a night. [S72]
- Have a meal with carbohydrate and protein after long or hard sessions. [S30]
- Each morning, jot down a line about how you feel (heavy legs, sleepy, raring to go) next to your recovery score on <Tên App/>.
- Don't treat a high score as a "licence" to overdo it, or a low score as a "punishment".

## When should you see a doctor?

Localised pain in a joint or muscle with swelling, or pain that doesn't ease after a few days of rest, should be checked rather than waiting for your recovery score to climb. Fatigue that lasts for weeks despite rest is also worth seeing a doctor about.

Severe or sudden shortness of breath needs urgent medical care. [S71] Chest pain or tightness, especially if it spreads to your arm or jaw or comes with sweating, means you should call emergency services right away. [S81]''',
    },
    {
        'n': 43,
        'original_title': 'What is HRV?',
        'category': 'Recovery',
        'sub_topic': 'Phục hồi và stress',
        'metric': 'Khái niệm HRV',
        'title_vi': 'HRV là gì? Vì sao trái tim khỏe không đập đều như máy đếm nhịp',
        'title_en': "What is HRV, and why a healthy heart doesn't beat like a metronome",
        'summary_vi': 'Giải thích HRV từ khoảng cách giữa các nhịp tim, vai trò của dây thần kinh phế vị và hơi thở, những yếu tố làm HRV thay đổi theo ngày, và vì sao nên so với chính mình thay vì người khác.',
        'summary_en': 'An explanation of HRV based on the gaps between heartbeats, the role of the vagus nerve and your breathing, the factors that make HRV change from day to day, and why you should compare it with yourself rather than with others.',
        'takeaway_vi': 'HRV phản ánh khả năng điều chỉnh linh hoạt của nhịp tim; nó thay đổi theo hơi thở, giấc ngủ, rượu bia và tải tập, nên chỉ có ý nghĩa khi so xu hướng của chính bạn trong cùng điều kiện đo.',
        'takeaway_en': "HRV reflects how flexibly your heart rate adjusts; it changes with breathing, sleep, alcohol and training load, so it's only meaningful when you compare your own trend under the same measuring conditions.",
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S12', 'S14', 'S48', 'S61', 'S68', 'S69', 'S80', 'S81', 'S85'],
        'hero_ref': ('LM_HW_01', 'inline'),
        'hero_caption_vi': 'Sơ đồ khoảng R–R giữa hai nhịp tim trên điện tâm đồ; HRV đo mức chênh lệch nhỏ, tính bằng mili giây, giữa các khoảng này.',
        'hero_caption_en': 'Diagram of the R–R interval on an ECG; HRV quantifies millisecond-level variation between consecutive beats.',
        'body': '''Bạn đặt hai ngón tay lên cổ tay, đếm được 60 nhịp trong một phút và nghĩ tim đập đều như máy đếm nhịp, cứ đúng một giây một nhịp. Thật ra không phải vậy.

Nếu đo thật kỹ, khoảng cách giữa các nhịp luôn xê dịch: nhịp này cách nhịp trước 0,95 giây, nhịp sau lại cách 1,05 giây. Sự "lệch nhịp" nhỏ và bình thường đó chính là HRV.

## HRV đo cái gì?

HRV (Heart Rate Variability, biến thiên nhịp tim) mô tả mức thay đổi của khoảng thời gian giữa các nhịp tim liên tiếp. Trên điện tim, khoảng này được đo giữa hai đỉnh R liên tiếp và tính bằng mili giây (ms). [S14]

Nhịp tim trung bình chỉ cho biết tim đập bao nhiêu lần mỗi phút. HRV cho biết các nhịp ấy có được điều chỉnh linh hoạt hay không. Có nhiều cách tính HRV, như SDNN hay RMSSD, và con số từ các cách tính khác nhau không so trực tiếp được với nhau. [S68] [S69]

## Vì sao trái tim khỏe lại không đập đều tăm tắp?

Nhịp tim được điều chỉnh liên tục bởi hai nhánh của hệ thần kinh tự chủ. Nhánh giao cảm làm tim đập nhanh hơn khi bạn vận động hay căng thẳng. Nhánh phó giao cảm, chủ yếu qua dây thần kinh phế vị, làm tim chậm lại khi bạn nghỉ ngơi. [S68]

Tác động của dây phế vị diễn ra rất nhanh, có thể thay đổi từ nhịp này sang nhịp kế tiếp. Vì vậy, khi cơ thể thư thái và nhánh phó giao cảm hoạt động tốt, các khoảng giữa nhịp thường dao động nhiều hơn. [S68]

Một trái tim đập đều tăm tắp lúc nghỉ không phải dấu hiệu "khỏe hơn". Sự linh hoạt mới là điều đáng chú ý.

## Hơi thở "nắn" nhịp tim như thế nào?

Khi bạn hít vào, nhịp tim tăng nhẹ; khi thở ra, nhịp tim chậm lại. Hiện tượng này gọi là loạn nhịp xoang hô hấp, một phần bình thường của HRV. [S68]

Bạn có thể tự cảm nhận: ngồi yên, đặt tay lên mạch cổ tay, hít vào chậm khoảng 4 giây rồi thở ra chậm khoảng 6 giây. Nhiều người thấy mạch nhanh lên một chút khi hít vào và chậm lại khi thở ra. Đây chỉ là cách trải nghiệm khái niệm, không phải phép đo hay kiểm tra sức khỏe.

Cũng vì hơi thở ảnh hưởng mạnh đến HRV, một phép đo ngay sau khi tập thở có thể khác hẳn phép đo lúc ngủ. [S68]

## Vì sao HRV hôm nay khác hôm qua?

HRV thay đổi theo tư thế, nhịp thở, độ dài phép đo, tuổi và nhiều yếu tố sức khỏe. [S14] [S68] Trong đời sống, một số yếu tố đã được ghi nhận:

- **Rượu bia:** những ngày có uống, HRV trong các giờ ngủ đầu thấp hơn, uống càng nhiều càng rõ. [S85]
- **Tải tập và áp lực cuộc sống:** cùng tác động lên trạng thái hồi phục; phản ứng khác nhau giữa từng người. [S61]

Để giảm bớt các yếu tố gây nhiễu này, app tính HRV từ dữ liệu trong lúc ngủ, khi tư thế và mức hoạt động tương đối ổn định. Theo tài liệu của nhà sản xuất, giá trị này là trung bình có trọng số qua đêm. [S12]

## HRV cao hay thấp mới tốt?

Không có một con số chuẩn dùng chung cho mọi người. HRV khác nhau nhiều giữa từng người do tuổi, thể trạng và cách đo. [S68] So HRV của bạn với bạn bè gần như không cho biết điều gì.

Điều có ý nghĩa là xu hướng của chính bạn qua nhiều ngày, trong điều kiện đo giống nhau. Một đêm thấp đơn lẻ chưa nói lên nhiều; nhiều đêm liền thấp hơn mức quen thuộc, kèm ngủ kém hay mệt, mới đáng để ý.

## Làm gì tiếp?

- Xem HRV trên <Tên App/> theo đường xu hướng 1–2 tuần thay vì từng ngày.
- Đeo thiết bị đều đặn khi ngủ, đeo vừa khít để hạn chế nhiễu. [S48]
- Khi đổi thiết bị hoặc nguồn dữ liệu, kiểm tra nguồn mới dùng cách tính nào; ví dụ dữ liệu HRV của Apple Sức khỏe dùng SDNN. [S69] Chờ mức nền mới ổn định rồi mới so sánh.
- Đọc HRV cùng nhịp tim nghỉ, giấc ngủ và cảm nhận của bạn.

## Khi nào cần đi khám?

Dữ liệu HRV có thể bị ảnh hưởng bởi nhịp ngoại tâm thu hoặc nhịp bị nhận diện sai, nên con số bất thường cần được nhìn cùng chất lượng tín hiệu. [S14] Đừng dùng HRV để tự chẩn đoán bệnh tim.

Nếu bạn thấy tim đập không đều, hồi hộp, hụt hơi hoặc chóng mặt, hãy đi khám; đó có thể là dấu hiệu rối loạn nhịp như rung nhĩ. [S80] Đau tức ngực hoặc ngất cần gọi cấp cứu ngay. [S81]''',
        'body_en': '''You put two fingers on your wrist, count 60 beats in a minute, and figure your heart beats as steadily as a metronome, exactly one beat per second. In fact, it doesn't.

Measure carefully and the gap between beats always shifts: one beat comes 0.95 seconds after the last, the next 1.05 seconds later. That small, normal "unevenness" is HRV.

## What does HRV measure?

HRV (heart rate variability) describes how much the time between consecutive heartbeats varies. On an ECG, this interval is measured between two successive R peaks, in milliseconds (ms). [S14]

Average heart rate only tells you how many times your heart beats per minute. HRV tells you whether those beats are being adjusted flexibly. There are several ways to calculate HRV, such as SDNN or RMSSD, and figures from different methods can't be compared directly. [S68] [S69]

## Why doesn't a healthy heart beat perfectly evenly?

Your heart rate is constantly adjusted by the two branches of the autonomic nervous system. The sympathetic branch speeds your heart up when you're active or stressed. The parasympathetic branch, mainly via the vagus nerve, slows it down when you rest. [S68]

The vagus nerve acts very quickly and can change things from one beat to the next. So when your body is relaxed and the parasympathetic branch is working well, the gaps between beats tend to vary more. [S68]

A heart that beats perfectly evenly at rest is not a sign of being "healthier". Flexibility is what matters.

## How does breathing "shape" your heart rate?

When you breathe in, your heart rate rises slightly; when you breathe out, it slows. This is called respiratory sinus arrhythmia, a normal part of HRV. [S68]

You can feel it for yourself: sit still, put your fingers on the pulse at your wrist, breathe in slowly for about 4 seconds, then out slowly for about 6 seconds. Many people notice their pulse speed up a little on the in-breath and slow on the out-breath. This is just a way to experience the idea, not a measurement or health check.

And because breathing has such a strong effect on HRV, a reading taken right after a breathing exercise can be very different from one taken during sleep. [S68]

## Why is today's HRV different from yesterday's?

HRV changes with posture, breathing rate, the length of the recording, age and many health factors. [S14] [S68] In everyday life, a few factors have been documented:

- **Alcohol:** on days when people drink, HRV in the first hours of sleep is lower, and the more they drink, the clearer the effect. [S85]
- **Training load and life stress:** both affect your recovery state, and people respond differently. [S61]

To reduce these confounding factors, the app calculates HRV from data during sleep, when your posture and activity level are relatively stable. According to the maker's documentation, this value is a weighted average across the night. [S12]

## Is high or low HRV better?

There's no single standard number that applies to everyone. HRV varies widely between people because of age, physical condition and how it's measured. [S68] Comparing your HRV with your friends' tells you almost nothing.

What matters is your own trend over many days, under the same measuring conditions. A single low night doesn't say much; several nights in a row below your usual level, along with poor sleep or fatigue, are worth paying attention to.

## What to do next

- Look at HRV on <Tên App/> as a 1–2 week trend line rather than day by day.
- Wear your device consistently while you sleep, and snugly, to limit noise. [S48]
- When you switch devices or data sources, check which calculation the new source uses; for example, HRV data in Apple Health uses SDNN. [S69] Wait for the new baseline to settle before comparing.
- Read HRV alongside your resting heart rate, sleep and how you feel.

## When should you see a doctor?

HRV data can be affected by ectopic beats or misdetected beats, so an unusual number should be viewed together with signal quality. [S14] Don't use HRV to diagnose heart disease yourself.

If you notice an irregular heartbeat, palpitations, breathlessness or dizziness, see a doctor; these may be signs of an arrhythmia such as atrial fibrillation. [S80] Chest pain or tightness, or fainting, means calling emergency services right away. [S81]''',
    },
    {
        'n': 44,
        'original_title': 'Improving HRV Tips',
        'category': 'Recovery',
        'sub_topic': 'Phục hồi và stress',
        'metric': 'Thói quen hỗ trợ HRV',
        'title_vi': 'Muốn cải thiện HRV? Bắt đầu từ rượu bia, giấc ngủ và lịch tập',
        'title_en': 'Want a better HRV? Start with alcohol, sleep and your training plan',
        'summary_vi': 'Không có mẹo kéo HRV lên trong một ngày. Bài tổng hợp các thói quen có bằng chứng: hạn chế rượu bia, ngủ đều giờ, tập luyện có ngày nghỉ, tập thở để thư giãn, kèm ví dụ thử nghiệm 4 tuần.',
        'summary_en': "There's no trick that lifts HRV in a day. This article rounds up the habits with evidence behind them: cutting back on alcohol, regular sleep times, training with rest days and breathing exercises to relax, plus an example 4-week experiment.",
        'takeaway_vi': 'Mức nền HRV thay đổi theo tuần chứ không theo ngày; giảm rượu bia, ngủ đều và cân bằng tải tập là những điểm bắt đầu có cơ sở nhất, còn tập thở là công cụ thư giãn chứ không phải mẹo tăng số.',
        'takeaway_en': 'Your HRV baseline shifts over weeks, not days; cutting back on alcohol, sleeping regularly and balancing training load are the best-supported places to start, while breathing exercises are a relaxation tool, not a trick to raise the number.',
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S04', 'S36', 'S61', 'S68', 'S71', 'S72', 'S74', 'S80', 'S81', 'S85'],
        'hero_ref': ('MW_NUT_04', 'inline'),
        'hero_caption_vi': 'Ngồi thiền trên thảm trong công viên; ngủ đủ, hạn chế rượu bia và sắp xếp lịch tập hợp lý là nền tảng cho HRV.',
        'hero_caption_en': 'Meditating on a mat in a park; adequate sleep, less alcohol and sensible training load underpin HRV.',
        'body': '''Sáng thứ Bảy, sau tiệc cưới tối qua, HRV trên <Tên App/> thấp hẳn so với mọi khi. Bạn lên mạng tìm "cách tăng HRV nhanh" và gặp đủ thứ: nước điện giải, tắm lạnh, viên uống bổ sung.

Tin vui là những thói quen có bằng chứng rõ ràng hơn lại khá bình thường. Và chúng phát huy tác dụng sau vài tuần, không phải trong một ngày.

## Vì sao không nên cố "kéo HRV lên" trong một ngày?

HRV thay đổi theo hơi thở, tư thế, cách đo và nhiều yếu tố sức khỏe khác. [S68] Một đêm thấp chưa nói lên nhiều. Điều đáng theo dõi là mức nền, tức đường trung bình của bạn qua nhiều tuần.

Bạn không thể ép mức nền thay đổi ngay. Bạn chỉ có thể bớt những thứ kéo nó xuống và tạo điều kiện để cơ thể hồi phục.

## Rượu bia ảnh hưởng HRV nhiều đến đâu?

Một nghiên cứu quan sát trên 4.098 người đi làm ở Phần Lan đã so sánh từng người giữa ngày có và không uống rượu bia. Trong ba giờ ngủ đầu, rượu bia đi kèm hoạt động phó giao cảm giảm và chỉ số hồi phục dựa trên HRV giảm, uống càng nhiều càng rõ. [S85]

Chỉ số hồi phục giảm trung bình khoảng 9, 24 và 39 điểm phần trăm ở mức uống ít, vừa và nhiều. Người trẻ hay người hay vận động cũng không được "miễn trừ". [S85]

Vì đây là nghiên cứu quan sát, nó cho thấy mối liên quan chứ chưa đo chính xác mức ảnh hưởng với riêng bạn. Nhưng đây là một trong những thay đổi bạn dễ tự kiểm chứng nhất.

## Ngủ đều giờ giúp gì?

Người lớn thường cần khoảng 7–9 giờ ngủ mỗi đêm. [S72] Giữ giờ ngủ và giờ thức ổn định, phòng ngủ tối và mát, tránh caffeine muộn là những thói quen ngủ lành mạnh được khuyến nghị. [S74]

Khi giấc ngủ đều hơn, dữ liệu qua đêm của bạn cũng ổn định hơn, nhờ đó xu hướng HRV dễ đọc hơn.

## Tập luyện thế nào để không kéo HRV xuống?

WHO khuyến nghị người lớn vận động ít nhất 150 phút mức vừa hoặc 75 phút mức mạnh mỗi tuần, cùng ít nhất 2 ngày tập sức mạnh. [S04]

Nhưng tập nhiều chưa chắc đã tốt. Các chuyên gia thể thao nhấn mạnh cần cân bằng tải tập với hồi phục; dồn nhiều buổi nặng mà thiếu nghỉ có thể dẫn đến hồi phục không đủ. [S61] Hãy xen kẽ ngày nặng, ngày nhẹ và ngày nghỉ.

## Tập thở có giúp không?

Một thử nghiệm ngẫu nhiên so sánh các bài thở 5 phút mỗi ngày trong một tháng với thiền chánh niệm. Kiểu thở nhấn mạnh hơi thở ra dài (cyclic sighing) cải thiện tâm trạng và giảm nhịp thở lúc nghỉ rõ hơn. [S36]

Nghiên cứu này không chứng minh tập thở làm tăng HRV nền. Thở chậm có thể làm HRV thay đổi ngay trong lúc đo, nhưng đó là tác động tức thời của hơi thở. [S68] Hãy coi tập thở là cách thư giãn trước khi ngủ, không phải mẹo để "đẩy số".

## Ví dụ: thử nghiệm 4 tuần của riêng bạn

Ví dụ minh họa: An thường uống bia 3 tối mỗi tuần và ngủ lúc 0 giờ 30.

- Tuần 1–2: giữ nguyên thói quen, chỉ ghi lại.
- Tuần 3–4: giảm còn 1 tối có bia mỗi tuần, đi ngủ trước 23 giờ 30.

Cuối tháng, An so đường trung bình HRV của tuần 1–2 với tuần 3–4 trên <Tên App/>, cùng cảm giác khi thức dậy. Kết quả của mỗi người sẽ khác nhau.

## Làm gì tiếp?

- Chọn một thay đổi chính (rượu bia hoặc giờ ngủ) để thử trong 2–4 tuần.
- Giữ giờ thức dậy ổn định, kể cả cuối tuần.
- Xen ngày tập nhẹ hoặc nghỉ sau các buổi nặng.
- Nếu muốn, thử 5 phút thở ra dài trước khi ngủ.
- Đọc xu hướng HRV theo tuần, không theo từng sáng.

## Khi nào cần đi khám?

Khi bị sốt hoặc ốm, hãy nghỉ ngơi thay vì cố tập để "kéo" HRV lên. Nếu HRV thấp kéo dài kèm mệt nhiều, đừng tự xử lý bằng thực phẩm bổ sung mà nên đi khám.

Khó thở nặng hoặc đột ngột cần chăm sóc y tế khẩn cấp. [S71] Tim đập không đều, hồi hộp hay chóng mặt cần được bác sĩ đánh giá. [S80] Đau tức ngực cần gọi cấp cứu ngay. [S81]''',
        'body_en': '''It's Saturday morning after last night's wedding party, and your HRV on <Tên App/> is way below normal. You search online for "how to raise HRV fast" and find everything from electrolyte drinks to cold showers to supplements.

The good news is that the habits with the clearest evidence are pretty ordinary. And they pay off over a few weeks, not in a single day.

## Why not try to "push HRV up" in a day?

HRV changes with breathing, posture, how it's measured and many other health factors. [S68] A single low night doesn't say much. What's worth tracking is your baseline, meaning your average line over several weeks.

You can't force your baseline to change straight away. All you can do is cut back on the things that drag it down and give your body the conditions to recover.

## How much does alcohol affect HRV?

An observational study of 4,098 working adults in Finland compared each person's days with and without alcohol. In the first three hours of sleep, alcohol went along with reduced parasympathetic activity and a lower HRV-based recovery index, and the more people drank, the clearer the effect. [S85]

The recovery index fell by an average of about 9, 24 and 39 percentage points at low, moderate and high intake. Younger or more active people weren't "exempt" either. [S85]

Because this is an observational study, it shows an association rather than measuring exactly how much it affects you personally. But it's one of the easiest changes to test for yourself.

## How does a regular sleep schedule help?

Adults generally need about 7–9 hours of sleep a night. [S72] Keeping steady bedtimes and wake times, a dark and cool bedroom, and avoiding late caffeine are the recommended healthy sleep habits. [S74]

When your sleep is more regular, your overnight data is steadier too, which makes your HRV trend easier to read.

## How should you train so you don't drag HRV down?

The World Health Organization (WHO) recommends that adults get at least 150 minutes of moderate or 75 minutes of vigorous activity a week, plus at least 2 days of strength training. [S04]

But more training isn't always better. Sports experts stress the need to balance training load with recovery; piling on hard sessions without enough rest can lead to under-recovery. [S61] Mix in hard days, easy days and rest days.

## Do breathing exercises help?

A randomised trial compared 5-minute daily breathing exercises over one month with mindfulness meditation. A breathing pattern that emphasises long exhales (cyclic sighing) improved mood and lowered resting breathing rate more clearly. [S36]

This study does not prove that breathing exercises raise baseline HRV. Slow breathing can change HRV while you're being measured, but that's an immediate effect of the breathing itself. [S68] Think of breathing exercises as a way to unwind before bed, not a trick to "bump up the number".

## Example: your own 4-week experiment

An illustrative example: An usually drinks beer 3 evenings a week and goes to bed at 00:30.

- Weeks 1–2: keep habits as they are, just log them.
- Weeks 3–4: cut back to 1 evening of beer a week, and go to bed before 23:30.

At the end of the month, An compares the average HRV line for weeks 1–2 with weeks 3–4 on <Tên App/>, along with how they feel on waking. Everyone's results will be different.

## What to do next

- Pick one main change (alcohol or bedtime) to try for 2–4 weeks.
- Keep a steady wake-up time, weekends included.
- Slot in easy or rest days after hard sessions.
- If you like, try 5 minutes of long exhales before bed.
- Read your HRV trend week by week, not morning by morning.

## When should you see a doctor?

When you have a fever or are ill, rest instead of trying to train to "pull" your HRV up. If your HRV stays low for a long time along with heavy fatigue, don't try to fix it yourself with supplements; see a doctor.

Severe or sudden shortness of breath needs urgent medical care. [S71] An irregular heartbeat, palpitations or dizziness should be checked by a doctor. [S80] Chest pain or tightness means calling emergency services right away. [S81]''',
    },
    {
        'n': 45,
        'original_title': 'What Does an Infection Do to Your Respiratory Rate?',
        'category': 'Recovery',
        'sub_topic': 'Phục hồi và stress',
        'metric': 'Nhịp thở khi nhiễm trùng',
        'title_vi': 'Nhịp thở qua đêm tăng khi bị nhiễm trùng: đọc thế nào và khi nào cần đi khám?',
        'title_en': 'Overnight respiratory rate during infection: how to read a rise and when to seek care',
        'summary_vi': 'Vì sao nhịp thở lúc ngủ có thể tăng khi cơ thể chống nhiễm trùng, nghiên cứu nói gì, và những dấu hiệu cần đi khám ngay, không chờ dữ liệu.',
        'summary_en': 'Why your breathing rate during sleep can climb while your body fights an infection, what the research says, and the warning signs that mean you should get medical help right away rather than wait for more data.',
        'takeaway_vi': 'Nhịp thở lúc ngủ thường ổn định, nên một đợt tăng kéo dài kèm triệu chứng là tín hiệu đáng để ý; dù vậy, triệu chứng luôn quan trọng hơn biểu đồ.',
        'takeaway_en': 'Your breathing rate during sleep is usually steady, so a sustained rise alongside symptoms is worth paying attention to. Even so, how you feel always matters more than the chart.',
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S15', 'S17', 'S18', 'S48', 'S70', 'S71', 'S84'],
        'hero_ref': ('WH_04', 'inline'),
        'hero_caption_vi': 'Nằm nghỉ và đo nhiệt độ khi ốm; nếu nhịp thở qua đêm tăng kèm sốt hoặc khó thở, hãy theo dõi triệu chứng và đi khám khi cần.',
        'hero_caption_en': 'Resting and taking a temperature while unwell; a higher overnight breathing rate with fever or breathlessness warrants attention.',
        'body': '''Sáng nay bạn mở <Tên App/> và thấy nhịp thở đêm qua cao hơn hẳn mọi khi. Họng hơi rát, người hơi uể oải, nhưng bạn vẫn định đi làm và tập như thường lệ. Con số ấy đang nói gì, và bạn nên làm gì tiếp theo?

Câu trả lời ngắn: hãy đọc con số cùng với cảm giác của chính mình. Biểu đồ giúp bạn để ý sớm hơn, còn triệu chứng mới là thứ quyết định có cần đi khám hay không.

## Vì sao nhịp thở lúc ngủ đáng để ý?

Khi ngủ, nhịp thở ít bị chi phối bởi vận động hay nói chuyện như ban ngày. Ở người khỏe mạnh, chỉ số này thường khá ổn định từ đêm này sang đêm khác. [S84] Vì vậy, một thay đổi rõ so với mức nền của chính bạn dễ nhận ra hơn một con số đứng riêng.

Thiết bị đeo thường không đo luồng khí qua mũi. Nhịp thở được ước tính gián tiếp từ tín hiệu tim trong lúc ngủ, rồi so với nền cá nhân. [S15] Đây là thông tin tham khảo, không phải kết quả xét nghiệm.

## Nhiễm trùng làm nhịp thở thay đổi ra sao?

Não liên tục điều chỉnh nhịp thở để cân bằng lượng oxy đưa vào và CO₂ thải ra. [S70] Khi cơ thể đang chống lại nhiễm trùng, nhất là nhiễm trùng ở phổi như viêm phổi, nhịp thở có thể nhanh hơn bình thường. [S18]

Một nghiên cứu trên 271 người có triệu chứng giống COVID-19 đã dùng dữ liệu vòng đeo tay để xem thay đổi nhịp thở qua đêm có báo hiệu nhiễm SARS-CoV-2 hay không. Mô hình nhận ra 20% ca dương tính trong hai ngày trước khi có triệu chứng, và 80% ca dương tính vào ngày thứ ba có triệu chứng. [S84]

Kết quả này đáng chú ý nhưng cần đọc thận trọng. Đây là nghiên cứu quan sát, có tác giả làm việc cho hãng sản xuất thiết bị, và mô hình không thay được xét nghiệm hay chẩn đoán. [S84]

## Ví dụ: đọc một đợt tăng thế nào cho đúng?

Các con số dưới đây chỉ để minh họa, không phải ngưỡng chẩn đoán. Giả sử nhiều tuần nay nhịp thở lúc ngủ của bạn dao động quanh 15–16 lần/phút.

- **Tình huống A:** Đêm qua lên 17, sáng dậy bạn thấy hoàn toàn bình thường. Nhiều khả năng chỉ cần theo dõi thêm vài đêm.
- **Tình huống B:** Ba đêm liền ở mức 18, kèm rát họng, ớn lạnh và mệt hơn hẳn. Đây là lúc nên nghỉ ngơi, đo nhiệt độ và theo dõi triệu chứng sát hơn.

Điều tạo nên khác biệt không nằm ở một con số, mà ở việc thay đổi kéo dài và đi cùng triệu chứng.

## Còn nguyên nhân nào khác khiến nhịp thở tăng?

Không phải lần tăng nào cũng do nhiễm trùng. Nên đọc thay đổi theo xu hướng nhiều đêm thay vì từng đêm riêng lẻ. [S17]

- **Lo âu, hoảng sợ** cũng có thể làm thở nhanh. [S18]
- **Các bệnh tim phổi khác** như hen, bệnh phổi tắc nghẽn mạn tính hay suy tim cũng là nguyên nhân có thể gặp. [S18]
- **Sai số đo:** dây đeo lỏng, đeo sai vị trí hoặc tín hiệu bị nhiễu đều có thể làm dữ liệu kém tin cậy. [S48]

## Làm gì tiếp theo?

- Hỏi cơ thể trước: có sốt, ho, rát họng, mệt bất thường hay khó thở không?
- Nếu thấy ớn lạnh, đo nhiệt độ bằng nhiệt kế thay vì đoán.
- Khi đang có triệu chứng, cân nhắc giảm cường độ tập và ưu tiên nghỉ ngơi.
- Ghi lại triệu chứng mỗi sáng trong 2–3 ngày, đặt cạnh xu hướng nhịp thở trên <Tên App/>.
- Nếu nghi bệnh truyền nhiễm, làm xét nghiệm theo hướng dẫn của cơ sở y tế.
- Kiểm tra dây đeo có vừa, đúng vị trí trước khi kết luận từ dữ liệu.

## Khi nào cần đi khám?

**Gọi cấp cứu hoặc đến cơ sở y tế ngay** nếu thở nhanh đi kèm môi, da, móng tay tái xanh hoặc xám; đau ngực; lồng ngực rút lõm theo mỗi nhịp thở; thở rất khó nhọc; hoặc triệu chứng nặng dần. [S18] Khó thở dữ dội đến mức không nói thành câu, tức nặng ngực hay lú lẫn đột ngột cũng là dấu hiệu khẩn cấp. [S71]

Hãy đi khám sớm nếu bạn khó thở hơn khi làm việc thường ngày hoặc khi nằm, hay ho kéo dài từ 3 tuần trở lên. [S71]

Đừng chờ thêm một đêm dữ liệu khi triệu chứng đã rõ. Ngược lại, nhịp thở trên <Tên App/> trông bình thường cũng không loại trừ được bệnh.''',
        'body_en': '''You open <Tên App/> this morning and see that last night's respiratory rate was noticeably higher than usual. Your throat is a bit scratchy and you feel a little run-down, but you're still planning to go to work and train as normal. What is that number telling you, and what should you do next?

The short answer: read the number together with how you actually feel. The chart helps you notice things sooner, but your symptoms are what decide whether you need to see a doctor.

## Why is your breathing rate during sleep worth watching?

While you sleep, your breathing is far less affected by movement or talking than it is during the day. In healthy people, this measure tends to be fairly stable from one night to the next. [S84] That makes a clear change from your own baseline easier to spot than any single number on its own.

Wearables usually don't measure airflow through your nose. Instead, respiratory rate is estimated indirectly from heart signals during sleep and then compared with your personal baseline. [S15] Treat it as useful background information, not a test result.

## How does an infection change your breathing?

Your brain constantly adjusts your breathing to balance the oxygen you take in against the CO₂ you breathe out. [S70] When your body is fighting an infection, especially one in the lungs such as pneumonia, you may breathe faster than usual. [S18]

One study of 271 people with COVID-19-like symptoms used data from a wrist-worn device to see whether changes in overnight respiratory rate could signal SARS-CoV-2 infection. The model picked up 20% of positive cases in the two days before symptoms appeared, and 80% of positive cases by the third day of symptoms. [S84]

These results are interesting, but they should be read with caution. It was an observational study, some of the authors worked for the device maker, and the model is no substitute for testing or a diagnosis. [S84]

## Example: how to read a rise the right way

The numbers below are for illustration only; they are not diagnostic thresholds. Say that for weeks your sleeping respiratory rate has hovered around 15–16 breaths per minute.

- **Scenario A:** Last night it went up to 17, and you wake up feeling completely fine. Most likely you just need to keep an eye on it for a few more nights.
- **Scenario B:** It sits at 18 for three nights in a row, along with a sore throat, chills and noticeably more fatigue. This is the time to rest, take your temperature and watch your symptoms more closely.

What makes the difference isn't a single number. It's a change that lasts and comes with symptoms.

## What else can make your breathing rate go up?

Not every rise is caused by an infection. It's better to look at the trend over several nights than at any one night on its own. [S17]

- **Anxiety and panic** can also make you breathe faster. [S18]
- **Other heart and lung conditions**, such as asthma, chronic obstructive pulmonary disease or heart failure, are also possible causes. [S18]
- **Measurement error:** a loose strap, wearing the device in the wrong spot or a noisy signal can all make the data less reliable. [S48]

## What to do next

- Check in with your body first: do you have a fever, cough, sore throat, unusual tiredness or shortness of breath?
- If you feel chilly, take your temperature with a thermometer instead of guessing.
- While you have symptoms, consider dialing back your training intensity and making rest the priority.
- Jot down your symptoms each morning for 2–3 days and compare them with your respiratory rate trend in <Tên App/>.
- If you suspect an infectious illness, get tested as your healthcare provider advises.
- Make sure your strap fits snugly and sits in the right place before drawing conclusions from the data.

## When should you see a doctor?

**Call emergency services or go to a healthcare facility right away** if fast breathing comes with blue or grey lips, skin or fingernails; chest pain; the chest pulling in with each breath; breathing that is a real struggle; or symptoms that keep getting worse. [S18] Breathlessness so severe you can't finish a sentence, chest tightness or sudden confusion are also emergency signs. [S71]

See a doctor soon if you get more breathless than usual during everyday activities or when lying down, or if you've had a cough for 3 weeks or more. [S71]

Don't wait for another night of data when your symptoms are already clear. And by the same token, a normal-looking respiratory rate in <Tên App/> doesn't rule out illness.''',
    },
    {
        'n': 46,
        'original_title': 'What is Sleep Consistency?',
        'category': 'Sleep',
        'sub_topic': 'Giấc ngủ',
        'metric': 'Tính nhất quán giấc ngủ',
        'title_vi': 'Tính nhất quán giấc ngủ: vì sao ngủ đủ giờ mà sáng thứ Hai vẫn mệt?',
        'title_en': 'Sleep consistency: why weekend schedule shifts leave you tired on Monday',
        'summary_vi': 'Tính nhất quán giấc ngủ đo điều gì, vì sao lịch cuối tuần lệch làm khó ngủ tối Chủ Nhật, và cách tính độ lệch lịch ngủ của chính bạn.',
        'summary_en': 'What sleep consistency measures, why a shifted weekend schedule makes it hard to fall asleep on Sunday night, and how to work out how far your own sleep schedule drifts.',
        'takeaway_vi': 'Ngủ đủ và ngủ đều là hai chuyện khác nhau; giữ giờ thức cuối tuần lệch không quá khoảng một giờ giúp đồng hồ sinh học khỏi phải chỉnh lại mỗi tuần.',
        'takeaway_en': 'Getting enough sleep and sleeping on a regular schedule are two different things. Keeping your weekend wake time within about an hour of your weekday one saves your body clock from having to reset every week.',
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S22', 'S72', 'S73', 'S74', 'S87'],
        'hero_ref': ('DM_SL_02', 'hero'),
        'hero_caption_vi': 'Đồng hồ báo thức đầu giường; đi ngủ và thức dậy vào giờ ổn định, kể cả cuối tuần, giúp nhịp sinh học ít bị lệch.',
        'hero_caption_en': 'An alarm clock on the nightstand; regular bed and wake times, weekends included, keep the body clock steady.',
        'body': '''Cả tuần bạn ngủ lúc 23:00 và dậy lúc 6:30. Thứ Bảy thức xem phim đến 1:30 rồi ngủ một mạch tới 9:30. Tối Chủ Nhật lên giường đúng 23:00 mà nằm mãi không ngủ được, và sáng thứ Hai đầu óc nặng trĩu, dù tính ra cả tuần bạn chẳng thiếu bao nhiêu giờ ngủ.

Vấn đề thường không nằm ở tổng số giờ, mà ở chỗ giờ giấc thay đổi. Đó là điều chỉ số tính nhất quán giấc ngủ giúp bạn nhìn thấy.

## Tính nhất quán giấc ngủ đo điều gì?

Chỉ số này xem giờ bạn bắt đầu ngủ và giờ thức dậy có giống nhau qua nhiều ngày hay không. [S22] Nó khác với thời gian nằm trên giường: nằm lâu chưa chắc đã có lịch đều. [S22]

Nó cũng khác với chuyện ngủ đủ. Người trưởng thành thường được khuyến nghị ngủ 7–9 giờ mỗi đêm. [S72] Ngủ đều đặn 5 tiếng mỗi đêm vẫn là ngủ thiếu, dù điểm nhất quán có thể rất đẹp. Hãy xem hai chỉ số này như hai câu hỏi riêng: ngủ có đủ không, và ngủ có đều không.

## Vì sao giờ giấc đều đặn lại quan trọng?

Cơ thể có hai cơ chế cùng điều khiển giấc ngủ. Một là áp lực ngủ, tăng dần khi bạn thức lâu. Hai là nhịp sinh học khoảng 24 giờ, được ánh sáng qua mắt "chỉnh giờ" mỗi ngày. [S73]

Ở phần lớn người, chu kỳ tự nhiên của đồng hồ sinh học dài hơn 24 giờ một chút. [S73] Vì thế, chỉ cần vài đêm thức khuya, đồng hồ dễ trôi muộn dần. Khi đồng hồ bên trong không khớp với giờ đi ngủ, việc vào giấc trở nên khó hơn, giống như lúc bị lệch múi giờ. [S73]

## Ví dụ: cuối tuần, lịch ngủ của bạn dịch đi bao xa?

Một cách ước lượng đơn giản là so **điểm giữa giấc ngủ**, tức thời điểm nằm chính giữa giờ ngủ và giờ thức. Các con số sau chỉ để minh họa.

| | Giờ ngủ → giờ thức | Thời lượng | Điểm giữa |
|---|---|---|---|
| Thứ Hai – Thứ Sáu | 23:00 → 6:30 | 7,5 giờ | 2:45 |
| Cuối tuần (trước) | 1:30 → 9:30 | 8 giờ | 5:30 |
| Cuối tuần (sau khi chỉnh) | 23:30 → 7:30 | 8 giờ | 3:30 |

Ở lịch cũ, điểm giữa bị đẩy muộn 2 giờ 45 phút, gần giống như mỗi cuối tuần bay sang một múi giờ khác rồi bay về. Người ta hay gọi hiện tượng này là "lệch múi giờ xã hội".

Ở lịch đã chỉnh, bạn vẫn ngủ đủ 8 tiếng và vẫn được dậy muộn hơn một chút, nhưng điểm giữa chỉ lệch 45 phút. NHLBI khuyên giữ chênh lệch lịch ngủ giữa ngày thường và cuối tuần không quá khoảng một giờ. [S74]

## Làm sao giữ lịch đều mà không thấy gò bó?

- **Neo giờ thức dậy trước.** Giờ thức dễ kiểm soát hơn giờ chìm vào giấc. Giữ nó gần nhau giữa các ngày, kể cả cuối tuần. [S74]
- **Để ánh sáng làm việc cho bạn.** Ánh sáng ban ngày báo cho não biết đang là ban ngày, còn ánh sáng nhân tạo mạnh lúc khuya có thể làm rối quá trình đó. [S73]
- **Bù ngủ có chừng mực.** Sau vài đêm thiếu ngủ, ngủ thêm có thể hữu ích. [S72] Tuy vậy, đi ngủ sớm hơn một chút thường ít làm xáo trộn lịch hơn là ngủ nướng đến trưa.
- **Làm ca thì đặt mục tiêu "ổn định nhất có thể".** Hạn chế đổi ca liên tục và giữ phòng ngủ tối, yên khi phải ngủ ban ngày. [S74]

## Làm gì tiếp theo?

- Mở <Tên App/>, xem giờ ngủ và giờ thức của 2 tuần gần nhất, so ngày thường với cuối tuần.
- Tính điểm giữa giấc ngủ của hai nhóm ngày như ví dụ trên.
- Chọn một giờ thức mục tiêu và đặt báo thức cuối tuần muộn hơn tối đa khoảng một giờ.
- Theo dõi thêm 2 tuần, xem việc vào giấc tối Chủ Nhật có dễ hơn không.
- Đừng chấm điểm bản thân qua từng con số; mục tiêu là xu hướng tốt dần.

## Khi nào cần đi khám?

Nếu bạn đã giữ lịch đều mà vẫn rất buồn ngủ ban ngày, kém tỉnh táo, hay quên hoặc khó đưa ra quyết định, hãy trao đổi với bác sĩ. Đây có thể là dấu hiệu của rối loạn nhịp sinh học, và bác sĩ có thể đề nghị làm thêm kiểm tra giấc ngủ. [S87] Người làm ca đã thử nhiều cách mà vẫn không ngủ được ban ngày cũng nên đi khám. [S74]''',
        'body_en': '''All week you go to bed at 23:00 and get up at 6:30. On Saturday you stay up watching movies until 1:30, then sleep straight through to 9:30. On Sunday night you're in bed at 23:00 on the dot but lie awake for ages, and on Monday morning your head feels heavy, even though, added up, you barely lost any sleep over the week.

The problem usually isn't your total hours. It's that your timing keeps shifting. That's exactly what the sleep consistency metric helps you see.

## What does sleep consistency measure?

This metric looks at whether the times you fall asleep and wake up are similar from day to day. [S22] It isn't the same as time in bed: spending a long time in bed doesn't necessarily mean you keep a regular schedule. [S22]

It's also different from getting enough sleep. Adults are generally advised to sleep 7–9 hours a night. [S72] Sleeping a very regular 5 hours a night is still too little sleep, even if your consistency score looks great. Think of these as two separate questions: am I sleeping enough, and am I sleeping regularly?

## Why does a regular schedule matter?

Two systems work together to control your sleep. The first is sleep pressure, which builds the longer you stay awake. The second is your roughly 24-hour circadian rhythm, which light entering your eyes "resets" every day. [S73]

In most people, the body clock's natural cycle runs slightly longer than 24 hours. [S73] So just a few late nights can let your clock drift later and later. When your internal clock is out of step with your bedtime, falling asleep gets harder, a bit like jet lag. [S73]

## Example: how far does your schedule shift at the weekend?

A simple way to estimate this is to compare your **sleep midpoint**, the time exactly halfway between falling asleep and waking up. The numbers below are for illustration only.

| | Bedtime → wake time | Duration | Midpoint |
|---|---|---|---|
| Monday – Friday | 23:00 → 6:30 | 7.5 h | 2:45 |
| Weekend (before) | 1:30 → 9:30 | 8 h | 5:30 |
| Weekend (after adjusting) | 23:30 → 7:30 | 8 h | 3:30 |

On the old schedule, your midpoint is pushed 2 hours 45 minutes later. It's almost like flying to another time zone every weekend and flying back again. People often call this "social jet lag".

On the adjusted schedule, you still get a full 8 hours and still get a bit of a lie-in, but your midpoint moves by only 45 minutes. NHLBI recommends keeping the difference between your weekday and weekend sleep schedules to no more than about an hour. [S74]

## How can you keep a regular schedule without feeling boxed in?

- **Anchor your wake time first.** It's easier to control when you get up than when you drift off. Keep it close from day to day, weekends included. [S74]
- **Let light do the work.** Daylight tells your brain it's daytime, while bright artificial light late at night can confuse that process. [S73]
- **Catch up on sleep in moderation.** After a few short nights, extra sleep can help. [S72] Even so, going to bed a little earlier usually disrupts your schedule less than sleeping in until noon.
- **If you work shifts, aim for "as steady as possible".** Avoid constantly switching shifts, and keep your bedroom dark and quiet when you have to sleep during the day. [S74]

## What to do next

- Open <Tên App/>, look at your bedtimes and wake times for the last 2 weeks, and compare weekdays with weekends.
- Work out the sleep midpoint for each group of days, as in the example above.
- Pick a target wake time and set your weekend alarm no more than about an hour later.
- Track it for another 2 weeks and see whether falling asleep on Sunday night gets easier.
- Don't grade yourself on every single number; what you're after is a trend that keeps improving.

## When should you see a doctor?

If you've kept a regular schedule but still feel very sleepy during the day, less alert, forgetful or find it hard to make decisions, talk to a doctor. These can be signs of a circadian rhythm disorder, and your doctor may suggest further sleep testing. [S87] Shift workers who have tried many things and still can't sleep during the day should also get checked out. [S74]''',
    },
    {
        'n': 47,
        'original_title': 'Understanding Circadian Rhythm & Benefits of Maintain...',
        'category': 'Sleep',
        'sub_topic': 'Giấc ngủ',
        'metric': 'Nhịp sinh học',
        'title_vi': 'Nhịp sinh học: đồng hồ bên trong quyết định lúc bạn buồn ngủ và tỉnh táo',
        'title_en': 'Circadian rhythm: how your internal clock shapes sleepiness and alertness',
        'summary_vi': 'Đồng hồ sinh học trong não vận hành ra sao, ánh sáng, melatonin và cortisol tham gia thế nào, và vì sao lệch nhịp kéo dài lại đáng bận tâm.',
        'summary_en': 'How the body clock in your brain works, the roles light, melatonin and cortisol play, and why a rhythm that stays out of sync for a long time is worth worrying about.',
        'takeaway_vi': 'Đồng hồ sinh học cần được ánh sáng chỉnh lại mỗi ngày; ra ngoài trời ban ngày và giảm ánh sáng mạnh buổi tối là cách đơn giản nhất để giữ nó đúng nhịp.',
        'takeaway_en': 'Your body clock needs light to reset it every day. Getting outside during the day and cutting down on bright light in the evening is the simplest way to keep it on time.',
        'read_time': '5–6 phút',
        'read_time_en': '5–6 min',
        'sources': ['S47', 'S73', 'S74', 'S86', 'S87'],
        'hero_ref': ('MW_SXH_05', 'hero'),
        'hero_caption_vi': 'Nắng sớm chiếu vào phòng ngủ; ánh sáng buổi sáng là tín hiệu chính giúp đồng hồ sinh học khớp với chu kỳ 24 giờ.',
        'hero_caption_en': 'Early sunlight in a bedroom; morning light is a key cue that aligns the body clock with the 24-hour day.',
        'body': '''Bạn từng thức trắng đêm chạy deadline và nhận ra 3 giờ sáng là lúc buồn ngủ nhất, nhưng đến 7 giờ lại thấy tỉnh hơn? Hay đi du lịch xa về, mấy ngày liền cứ giữa chiều là díp mắt dù tối hôm trước ngủ đủ?

Đó là đồng hồ bên trong cơ thể đang lên tiếng. Hiểu cách nó vận hành giúp bạn biết vì sao ánh sáng, giờ ăn và giờ ngủ ảnh hưởng đến cảm giác tỉnh táo mỗi ngày.

## Nhịp sinh học là gì?

Nhịp sinh học là những thay đổi về thể chất, tinh thần và hành vi diễn ra theo chu kỳ khoảng 24 giờ. [S86] Hầu như mọi mô và cơ quan trong cơ thể đều có nhịp riêng.

Điều phối tất cả là một "đồng hồ chủ" trong não, gọi là nhân trên giao thoa thị giác (SCN). SCN đồng bộ nhịp của các cơ quan với nhau, giống nhạc trưởng giữ nhịp cho cả dàn nhạc. [S86]

Điểm thú vị: ở phần lớn người, chu kỳ tự nhiên của đồng hồ này dài hơn 24 giờ một chút. [S73] Nghĩa là nó cần được "chỉnh giờ" lại mỗi ngày.

## Ánh sáng chỉnh đồng hồ sinh học như thế nào?

Sáng và tối là yếu tố ảnh hưởng mạnh nhất đến nhịp sinh học. [S86] Ánh sáng đi qua mắt báo cho não biết đang là ban ngày. [S73]

- **Melatonin:** SCN điều khiển việc tiết melatonin dựa trên lượng ánh sáng mắt nhận được. Buổi tối, não tạo nhiều melatonin hơn, khiến bạn buồn ngủ. [S86] Lượng melatonin trong máu tăng từ chiều tối và đạt đỉnh vào gần sáng. [S73]
- **Cortisol:** Hormone này được tiết ra khi trời sáng dần, giúp cơ thể chuẩn bị thức dậy. [S73]

Ánh sáng nhân tạo mạnh vào buổi tối muộn có thể làm rối quá trình này. [S73] Với đồng hồ sinh học, màn hình sáng lúc nửa đêm giống như một "bình minh giả".

## Ví dụ: một ngày đúng nhịp và một ngày lệch nhịp

Hai ngày dưới đây chỉ để minh họa, cho thấy cùng một người có thể nhận tín hiệu rất khác nhau.

| Thời điểm | Ngày đúng nhịp | Ngày lệch nhịp |
|---|---|---|
| Buổi sáng | Ra ngoài trời, ăn sáng | Ngủ nướng trong phòng tối |
| Buổi chiều | Vận động nhẹ ngoài trời | Uống cà phê lúc 16:00 |
| Buổi tối | Đèn dịu, ăn tối vừa phải | Ăn no lúc 22:00, lướt điện thoại |
| Lúc ngủ | Buồn ngủ đúng giờ quen | Tỉnh táo dù đã khuya |

Ngày thứ hai không có lỗi nào quá lớn. Nhưng mỗi tín hiệu lệch một chút, cộng lại khiến đồng hồ bên trong không biết đâu mới là ban ngày.

## Lệch nhịp kéo dài thì ảnh hưởng gì?

Thỉnh thoảng lệch nhịp vài ngày, như sau chuyến bay dài, là chuyện bình thường. Điều đáng lo là khi thiếu ngủ kéo dài và nhịp sinh học liên tục bị xáo trộn. Tình trạng này có thể làm tăng nguy cơ béo phì, tiểu đường, rối loạn tâm trạng, bệnh tim và huyết áp. [S86]

Khi đồng hồ bên trong lệch hẳn với môi trường, người ta có thể gặp rối loạn nhịp sinh học. Biểu hiện thường gặp là buồn ngủ quá mức ban ngày, kém tỉnh táo, khó nhớ và khó ra quyết định, kèm nguy cơ tai nạn khi làm việc hoặc lái xe. [S87]

## Làm gì tiếp theo?

- Ra ngoài trời mỗi ngày khi có thể và giữ thói quen vận động. [S74]
- Dùng một giờ trước khi ngủ cho hoạt động yên tĩnh, tránh ánh sáng mạnh từ TV hay máy tính. [S74]
- Tránh bữa ăn lớn trong vài giờ trước khi ngủ; một bữa phụ nhẹ thì không sao. [S74]
- Dùng <Tên App/> để đối chiếu những ngày bạn tỉnh táo nhất với giờ ra ngoài trời và giờ tắt màn hình.
- Đừng tự dùng melatonin để "chỉnh đồng hồ". Nghiên cứu chưa chứng minh melatonin là cách điều trị mất ngủ hiệu quả, và nó có thể gây buồn ngủ ban ngày hoặc đau đầu. Hãy hỏi nhân viên y tế trước khi dùng thực phẩm bổ sung. [S47]

## Khi nào cần đi khám?

Nếu bạn thường xuyên buồn ngủ ban ngày đến mức ảnh hưởng công việc hay việc lái xe, hoặc lịch ngủ cứ trôi lệch dù đã điều chỉnh thói quen, hãy gặp bác sĩ. Bác sĩ có thể hỏi về thói quen ngủ và đề nghị đo giấc ngủ cùng một số kiểm tra khác. [S87] Người làm ca vẫn không ngủ được ban ngày dù đã thử nhiều cách cũng nên trao đổi với bác sĩ. [S74]''',
        'body_en': '''Have you ever pulled an all-nighter to hit a deadline and noticed that 3 a.m. was when you felt sleepiest, yet by 7 a.m. you felt more awake? Or come back from a long trip and, for days afterwards, found your eyes drooping mid-afternoon even though you'd slept enough the night before?

That's your body's internal clock speaking up. Understanding how it works helps explain why light, mealtimes and bedtimes affect how alert you feel each day.

## What is a circadian rhythm?

Circadian rhythms are physical, mental and behavioral changes that follow a cycle of roughly 24 hours. [S86] Almost every tissue and organ in the body has its own rhythm.

Coordinating them all is a "master clock" in the brain called the suprachiasmatic nucleus (SCN). The SCN keeps the rhythms of different organs in sync, much like a conductor keeping an orchestra in time. [S86]

Here's an interesting detail: in most people, this clock's natural cycle runs slightly longer than 24 hours. [S73] That means it needs to be "reset" every day.

## How does light reset your body clock?

Light and dark have the strongest influence on your circadian rhythm. [S86] Light coming in through your eyes tells your brain that it's daytime. [S73]

- **Melatonin:** The SCN controls melatonin release based on how much light your eyes take in. In the evening, your brain makes more melatonin, which makes you sleepy. [S86] Melatonin levels in the blood rise from the evening and peak in the early hours before dawn. [S73]
- **Cortisol:** This hormone is released as it gets light, helping your body get ready to wake up. [S73]

Bright artificial light late in the evening can throw this process off. [S73] To your body clock, a bright screen at midnight is like a "false dawn".

## Example: an in-sync day and an out-of-sync day

The two days below are for illustration only. They show how the same person can send their body very different signals.

| Time of day | In-sync day | Out-of-sync day |
|---|---|---|
| Morning | Goes outside, eats breakfast | Sleeps in a dark room |
| Afternoon | Light activity outdoors | Coffee at 16:00 |
| Evening | Soft lighting, a moderate dinner | Big meal at 22:00, scrolling on the phone |
| Bedtime | Sleepy at the usual time | Wide awake even though it's late |

Nothing on the second day is a big mistake. But each signal is a little off, and together they leave your internal clock unsure when daytime actually is.

## What happens if your rhythm stays out of sync?

Being out of sync for a few days now and then, such as after a long flight, is normal. What's concerning is long-term sleep loss combined with a circadian rhythm that's constantly disrupted. This can raise the risk of obesity, diabetes, mood disorders, heart disease and high blood pressure. [S86]

When your internal clock gets badly out of step with your surroundings, you may develop a circadian rhythm disorder. Common signs include excessive daytime sleepiness, reduced alertness, trouble remembering things and making decisions, along with a higher risk of accidents at work or while driving. [S87]

## What to do next

- Get outside every day when you can, and keep up regular physical activity. [S74]
- Spend the hour before bed on quiet activities and avoid bright light from the TV or computer. [S74]
- Avoid large meals in the few hours before bed; a light snack is fine. [S74]
- Use <Tên App/> to compare the days you feel most alert with when you went outside and when you switched off your screens.
- Don't take melatonin on your own to "reset your clock". Research hasn't shown melatonin to be an effective treatment for insomnia, and it can cause daytime sleepiness or headaches. Ask a healthcare provider before taking any supplement. [S47]

## When should you see a doctor?

If you're often so sleepy during the day that it affects your work or driving, or your sleep schedule keeps drifting even after you've changed your habits, see a doctor. They may ask about your sleep habits and suggest a sleep study along with other tests. [S87] Shift workers who still can't sleep during the day despite trying many things should also talk to a doctor. [S74]''',
    },
    {
        'n': 48,
        'original_title': 'What Is Restorative Sleep?',
        'category': 'Sleep',
        'sub_topic': 'Giấc ngủ',
        'metric': 'Khái niệm ngủ phục hồi',
        'title_vi': 'Ngủ phục hồi là gì? Hiểu đúng về ngủ sâu, REM và con số trên màn hình',
        'title_en': 'What restorative sleep is: deep sleep, REM and what your tracker can tell you',
        'summary_vi': 'Ngủ phục hồi gồm ngủ sâu và REM; bài giải thích hai giai đoạn này khác nhau thế nào, thay đổi theo tuổi ra sao, và thiết bị đeo đo được đến đâu.',
        'summary_en': 'Restorative sleep is made up of deep sleep and REM. This article explains how the two stages differ, how they change with age, and how much a wearable can really measure.',
        'takeaway_vi': 'Ngủ phục hồi là cách nhóm ngủ sâu và REM để dễ theo dõi; hãy so với xu hướng của chính bạn và ưu tiên ngủ đủ giờ thay vì chạy theo từng con số.',
        'takeaway_en': 'Restorative sleep is a way of grouping deep sleep and REM to make them easier to track. Compare it with your own trend, and put getting enough sleep ahead of chasing individual numbers.',
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S20', 'S25', 'S56', 'S67', 'S72', 'S75'],
        'hero_ref': ('DM_SL_01', 'inline'),
        'hero_caption_vi': 'Bản ghi đa ký giấc ngủ ở giai đoạn N3: các kênh điện não hiện sóng chậm biên độ lớn, đặc trưng của ngủ sâu.',
        'hero_caption_en': 'A polysomnography recording during stage N3: the EEG channels show the large slow waves typical of deep sleep.',
        'body': '''Hai đêm liền bạn đều ngủ khoảng 7 tiếng. Thế nhưng sáng nay <Tên App/> báo phần "ngủ phục hồi" thấp hơn hôm qua, và bạn bắt đầu tự hỏi đêm qua mình ngủ "kém chất lượng" chăng.

Trước khi lo lắng, hãy hiểu ngủ phục hồi gồm những gì, khoa học đã biết gì về nó, và thiết bị đeo đo được đến đâu.

## Ngủ phục hồi là gì?

Một đêm ngủ gồm hai nhóm lớn: NREM (gồm các giai đoạn N1, N2, N3) và REM. Các giai đoạn này luân phiên thành nhiều chu kỳ trong đêm. [S20]

Một số hệ thống theo dõi gộp **ngủ sâu (N3, còn gọi là ngủ sóng chậm)** và **REM** thành một nhóm, gọi là ngủ phục hồi. [S25] Đây là cách nhóm của nhà sản xuất để tóm tắt báo cáo, không phải một giai đoạn ngủ riêng trong y khoa.

## Ngủ sâu và REM khác nhau thế nào?

| | Ngủ sâu (N3) | REM |
|---|---|---|
| Thường xuất hiện | Nhiều hơn ở đầu đêm [S20] | Nhiều hơn ở cuối đêm [S20] |
| Hoạt động não | Tên gọi "sóng chậm" đến từ kiểu sóng não đặc trưng [S20] | Não hoạt động gần giống lúc thức, thường là lúc mơ [S20] |
| Cơ thể | Trong giấc NREM, huyết áp và nhịp tim giảm [S67] | Hệ thần kinh giao cảm hoạt động mạnh hơn, cơ bắp thả lỏng hoàn toàn [S67] [S20] |
| Theo tuổi | Đạt đỉnh ở trẻ nhỏ, giảm dần khi trưởng thành [S20] | Trẻ sơ sinh có tỷ lệ REM cao hơn [S20] |

Còn vai trò cụ thể của từng giai đoạn thì sao? Các nguồn y tế công cộng cho biết giấc ngủ nói chung giúp học tập, hình thành trí nhớ dài hạn và ảnh hưởng đến hệ miễn dịch. [S67] Khoa học vẫn đang tìm hiểu phần đóng góp riêng của ngủ sâu và REM. Vì vậy, hãy cẩn trọng với những lời khẳng định kiểu "ngủ sâu sửa cơ bắp, REM sửa trí nhớ" như thể đã được phân chia rạch ròi.

## Ngủ nông có phải là ngủ phí thời gian?

Không. N1 là giai đoạn chuyển từ thức sang ngủ, còn khi đến N2 là bạn đã thực sự ngủ. [S20] Các giai đoạn này là một phần bình thường của mỗi chu kỳ, là cầu nối để đi vào ngủ sâu và REM.

Cố tìm cách "cắt bớt" ngủ nông để tăng tỷ lệ phục hồi là hiểu sai cách giấc ngủ vận hành.

## Ví dụ: vì sao không nên so với người khác?

Hai người dưới đây chỉ là ví dụ minh họa. An 25 tuổi và bố An 60 tuổi cùng ngủ 7 tiếng. Trên báo cáo, phần ngủ sâu của người bố ít hơn hẳn.

Điều này chưa chắc là dấu hiệu bất thường. Ngủ sóng chậm giảm dần trong suốt tuổi trưởng thành, và người lớn tuổi có thể gần như không còn giai đoạn này. [S20] Mốc so sánh có ý nghĩa nhất là xu hướng của chính bạn, không phải con số của người khác.

## Thiết bị đeo đo được đến đâu?

Ở phòng khám, giai đoạn ngủ được xác định bằng đa ký giấc ngủ, ghi sóng não, chuyển động mắt và hoạt động cơ. Thiết bị đeo tiêu dùng chỉ suy ra giai đoạn từ nhịp tim và chuyển động. Viện Hàn lâm Y học Giấc ngủ Hoa Kỳ lưu ý các công nghệ này cần được đánh giá riêng cho từng kết quả và có giới hạn khi phân loại giai đoạn ngủ. [S75]

Nói cách khác, một đêm "ít ngủ sâu" trên màn hình có thể phản ánh cơ thể bạn, mà cũng có thể là sai số của thuật toán.

## Làm gì tiếp theo?

- Xem trung bình ngủ phục hồi của 2–4 tuần thay vì soi từng đêm.
- Ưu tiên tổng thời lượng ngủ: người trưởng thành thường cần 7–9 giờ mỗi đêm. [S72] Có đủ thời gian ngủ thì các chu kỳ mới có chỗ diễn ra trọn vẹn.
- Ghi một dòng cảm nhận mỗi sáng trên <Tên App/> (tỉnh táo, bình thường, uể oải) để đối chiếu với số liệu.
- Nếu muốn thử thay đổi thói quen, mỗi lần chỉ đổi một điều và theo dõi vài tuần.

## Khi nào cần đi khám?

Hãy gặp bác sĩ nếu bạn ngủ đủ giờ mà vẫn thường xuyên buồn ngủ hoặc mệt mỏi ban ngày, hay người ngủ cùng thấy bạn ngáy to, có lúc như ngừng thở. Để chẩn đoán ngưng thở khi ngủ, bác sĩ cần đánh giá triệu chứng, bệnh sử và có thể chỉ định đo giấc ngủ. [S56] Dữ liệu từ thiết bị đeo không thay được quy trình này. [S75]''',
        'body_en': '''Two nights in a row you slept about 7 hours. Yet this morning <Tên App/> shows your "restorative sleep" was lower than the day before, and you start wondering whether last night's sleep was somehow "poor quality".

Before you worry, it helps to understand what restorative sleep includes, what science knows about it, and how much a wearable can actually measure.

## What is restorative sleep?

A night's sleep is made up of two broad types: NREM (stages N1, N2 and N3) and REM. These stages alternate across several cycles through the night. [S20]

Some tracking systems combine **deep sleep (N3, also called slow-wave sleep)** and **REM** into one group and call it restorative sleep. [S25] This is a grouping the manufacturer uses to summarize its reports, not a separate medical sleep stage.

## How do deep sleep and REM differ?

| | Deep sleep (N3) | REM |
|---|---|---|
| When it usually happens | More in the first part of the night [S20] | More in the later part of the night [S20] |
| Brain activity | The name "slow-wave" comes from its characteristic brain-wave pattern [S20] | The brain is almost as active as when awake; this is usually when you dream [S20] |
| Body | During NREM sleep, blood pressure and heart rate drop [S67] | The sympathetic nervous system becomes more active, and the muscles go completely limp [S67] [S20] |
| With age | Peaks in young children and declines through adulthood [S20] | Newborns spend a higher share of sleep in REM [S20] |

So what exactly does each stage do? Public health sources say that sleep in general supports learning, helps form long-term memories and affects the immune system. [S67] Scientists are still working out what deep sleep and REM each contribute on their own. So be wary of claims like "deep sleep repairs your muscles, REM repairs your memory", as if the jobs were neatly divided.

## Is light sleep wasted time?

No. N1 is the transition from wakefulness to sleep, and by N2 you are genuinely asleep. [S20] These stages are a normal part of every cycle and act as a bridge into deep sleep and REM.

Trying to "trim" light sleep to boost your restorative percentage misunderstands how sleep works.

## Example: why you shouldn't compare yourself with others

The two people below are just an illustration. An is 25, An's father is 60, and both sleep 7 hours. On their reports, An's father's deep sleep is noticeably lower.

That isn't necessarily a sign of anything wrong. Slow-wave sleep declines steadily through adulthood, and older adults may have almost none of it. [S20] The most meaningful comparison is your own trend, not someone else's numbers.

## How much can a wearable measure?

In a sleep clinic, sleep stages are identified with polysomnography, which records brain waves, eye movements and muscle activity. Consumer wearables only infer stages from heart rate and movement. The American Academy of Sleep Medicine notes that these technologies need to be evaluated separately for each output and have limits when it comes to classifying sleep stages. [S75]

In other words, a night of "low deep sleep" on the screen might reflect what your body did, or it might just be an error in the algorithm.

## What to do next

- Look at your average restorative sleep over 2–4 weeks instead of scrutinizing each night.
- Put total sleep time first: adults generally need 7–9 hours a night. [S72] Only with enough time asleep do your sleep cycles have room to play out in full.
- Log a quick note in <Tên App/> each morning (alert, normal, sluggish) to compare against the data.
- If you want to try changing your habits, change one thing at a time and track it for a few weeks.

## When should you see a doctor?

See a doctor if you sleep enough hours but still often feel sleepy or tired during the day, or if a bed partner notices you snoring loudly and sometimes seeming to stop breathing. To diagnose sleep apnea, a doctor needs to assess your symptoms and medical history and may order a sleep study. [S56] Data from a wearable can't replace that process. [S75]''',
    },
    {
        'n': 49,
        'original_title': '3 Tips On Getting More Restorative Sleep',
        'category': 'Sleep',
        'sub_topic': 'Giấc ngủ',
        'metric': 'Hỗ trợ ngủ sâu và REM',
        'title_vi': 'Ba thói quen giúp bảo vệ ngủ sâu và REM, không cần mẹo thần kỳ',
        'title_en': 'Three habits that protect deep and REM sleep, no magic tricks required',
        'summary_vi': 'Không thể ép não tăng riêng ngủ sâu hay REM, nhưng bạn có thể gỡ bỏ ba thứ hay cản trở chúng: ngủ thiếu cuối đêm, rượu và caffeine sai giờ, phòng ngủ không phù hợp.',
        'summary_en': "You can't force your brain to boost deep sleep or REM on their own, but you can remove three things that often get in their way: cutting the end of the night short, badly timed alcohol and caffeine, and a bedroom that isn't right for sleep.",
        'takeaway_vi': 'Giữ trọn phần cuối đêm, tránh rượu bia trước khi ngủ, nhớ caffeine có thể tác dụng đến 8 giờ, và giữ phòng mát, tối, yên là nền tảng để ngủ sâu và REM diễn ra tự nhiên.',
        'takeaway_en': "Protect the last part of the night, avoid alcohol before bed, remember that caffeine can last up to 8 hours, and keep your bedroom cool, dark and quiet. That's the foundation that lets deep sleep and REM happen naturally.",
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S20', 'S47', 'S56', 'S72', 'S73', 'S74', 'S85'],
        'hero_ref': ('WH_20', 'hero'),
        'hero_caption_vi': 'Ngủ với bịt mắt trong phòng tối; phòng ngủ tối, mát và yên tĩnh giúp phần cuối đêm ít bị gián đoạn.',
        'hero_caption_en': 'Sleeping with an eye mask in a dark room; a dark, cool, quiet bedroom protects the later part of the night.',
        'body': '''Bạn từng nghe "một ly vang trước khi ngủ giúp ngủ ngon", hay "tối nay đi ngủ sớm để lấy lại ngủ sâu". Bạn làm theo, sáng ra mở <Tên App/> thì biểu đồ chẳng khác mấy, có khi còn tệ hơn.

Sự thật là không có nút nào bấm để tăng riêng ngủ sâu hay REM. Cách bạn làm được là gỡ bỏ những thứ đang cản trở các chu kỳ ngủ tự nhiên. Dưới đây là ba thói quen nhắm thẳng vào điều đó.

## 1. Đừng cắt mất phần cuối đêm

Ngủ sâu thường dồn nhiều ở đầu đêm, còn REM thường nhiều hơn về cuối đêm. [S20] Vì thế, ngủ ngắn đi không làm mọi giai đoạn giảm đều nhau. Phần bị cắt thường là phần cuối, nơi có nhiều REM hơn.

**Ví dụ minh họa:** Bạn ngủ lúc 23:30. Hôm thường bạn dậy lúc 7:00, hôm có việc sớm thì dậy lúc 5:30. Khoảng 1,5 giờ bị mất nằm trọn ở cuối đêm. Mỗi chu kỳ ngủ thường kéo dài 80–100 phút [S20], nên chừng đó tương đương khoảng một chu kỳ, đúng vào lúc REM thường dài hơn.

Nếu buộc phải dậy sớm, hãy cố đi ngủ sớm hơn tương ứng thay vì chỉ cắt phần cuối. Người trưởng thành thường cần 7–9 giờ ngủ mỗi đêm. [S72]

## 2. Rượu bia và caffeine: canh giờ, không chỉ canh lượng

**Rượu bia** có thể giúp bạn thiếp đi nhanh hơn, nhưng lại khiến giấc ngủ nông hơn và dễ thức giấc giữa đêm. [S47]

Một nghiên cứu quan sát trên 4.098 người lao động Phần Lan đã theo dõi nhịp tim trong 3 giờ ngủ đầu tiên. Uống rượu liên quan đến khả năng hồi phục của hệ thần kinh tự chủ giảm theo mức uống, và hiện tượng này thấy cả khi chỉ uống ít. [S85] NHLBI khuyên tránh đồ uống có cồn trước khi ngủ. [S74]

**Caffeine** ngăn tác dụng của adenosine, chất tích tụ trong não khi bạn thức và tạo áp lực buồn ngủ. [S73] Tác dụng của caffeine có thể kéo dài đến 8 giờ. [S74] Ví dụ, một ly cà phê sữa lúc 15:00 vẫn có thể ảnh hưởng đến khoảng 23:00, đúng lúc bạn định đi ngủ. Đừng quên trà, nước ngọt có caffeine và sô-cô-la. [S74]

## 3. Giữ phòng ngủ mát, tối và yên tĩnh

NHLBI khuyên giữ phòng ngủ yên tĩnh, mát và tối; một đèn ngủ thật mờ thì không sao. [S74]

Nhiệt độ phòng liên quan đặc biệt đến REM. Trong giai đoạn này, cơ thể không tự điều hòa thân nhiệt tốt như bình thường. [S20] Phòng quá nóng hay quá lạnh dễ làm bạn tỉnh giấc vào cuối đêm, đúng lúc REM thường nhiều hơn.

| Yếu tố | Thử ngay tối nay |
|---|---|
| Nhiệt độ | Mặc đồ ngủ mỏng, chỉnh quạt hoặc điều hòa ở mức thấy mát dễ chịu |
| Ánh sáng | Rèm cản sáng, che đèn báo của thiết bị điện, hoặc dùng bịt mắt |
| Tiếng ồn | Nút tai hoặc âm thanh nền đều đặn nếu nhà gần đường lớn |

## Làm gì tiếp theo?

- Chọn **một** thói quen để thử trong 2 tuần, đừng đổi cả ba cùng lúc.
- Ghi chú trên <Tên App/> những tối có uống rượu bia hoặc cà phê sau 15:00.
- Sau 2 tuần, so tổng thời gian ngủ, ngủ sâu, REM và cảm giác buổi sáng giữa những đêm có và không có thói quen đó.
- Nhớ rằng giai đoạn ngủ trên thiết bị là ước tính; hãy xem xu hướng thay vì từng đêm.

## Khi nào cần đi khám?

Nếu bạn khó ngủ hoặc hay thức giấc kéo dài dù đã chỉnh thói quen, hãy trao đổi với nhân viên y tế. Liệu pháp nhận thức hành vi cho mất ngủ (CBT-I), thường kéo dài 6–8 tuần, là lựa chọn đầu tiên thường dùng cho mất ngủ kéo dài. [S47] Đừng tự dùng thực phẩm bổ sung hay melatonin khi chưa hỏi ý kiến chuyên môn. [S47]

Nếu bạn ngáy to, người ngủ cùng thấy bạn có lúc như ngừng thở, hoặc bạn thường xuyên cần rượu để ngủ được, hãy đi khám. Ngưng thở khi ngủ cần được chẩn đoán qua đánh giá triệu chứng và đo giấc ngủ. [S56]''',
        'body_en': '''You've probably heard that "a glass of wine before bed helps you sleep", or "go to bed early tonight to get your deep sleep back". You give it a try, open <Tên App/> the next morning, and the chart looks much the same, or even worse.

The truth is there's no button that boosts deep sleep or REM on its own. What you can do is remove the things getting in the way of your natural sleep cycles. Here are three habits aimed squarely at that.

## 1. Don't cut off the end of the night

Deep sleep tends to be concentrated early in the night, while REM is usually more plentiful toward the end. [S20] So sleeping less doesn't shrink every stage equally. The part that gets cut is usually the end, where there's more REM.

**Illustrative example:** You go to bed at 23:30. On a normal day you get up at 7:00; when you have an early start, you get up at 5:30. The 1.5 hours you lose come entirely from the end of the night. Each sleep cycle usually lasts 80–100 minutes [S20], so that's roughly one full cycle, right when REM periods tend to be longer.

If you have to get up early, try to go to bed correspondingly earlier rather than just cutting off the end. Adults generally need 7–9 hours of sleep a night. [S72]

## 2. Alcohol and caffeine: watch the timing, not just the amount

**Alcohol** may help you nod off faster, but it makes your sleep lighter and more likely to be broken up during the night. [S47]

An observational study of 4,098 Finnish employees tracked heart rate during the first 3 hours of sleep. Drinking alcohol was linked to reduced recovery of the autonomic nervous system in proportion to how much was consumed, and the effect showed up even with small amounts. [S85] NHLBI recommends avoiding alcoholic drinks before bed. [S74]

**Caffeine** blocks the effect of adenosine, a substance that builds up in your brain while you're awake and creates the pressure to sleep. [S73] Caffeine's effects can last up to 8 hours. [S74] For example, a milky coffee at 15:00 can still be affecting you around 23:00, just as you're planning to go to bed. Don't forget tea, caffeinated soft drinks and chocolate. [S74]

## 3. Keep your bedroom cool, dark and quiet

NHLBI recommends keeping your bedroom quiet, cool and dark; a very dim night-light is fine. [S74]

Room temperature matters especially for REM. During this stage, your body doesn't regulate its temperature as well as usual. [S20] A room that's too hot or too cold can easily wake you toward the end of the night, just when REM tends to be more plentiful.

| Factor | Try it tonight |
|---|---|
| Temperature | Wear light sleepwear, and set the fan or air conditioning to a comfortably cool level |
| Light | Blackout curtains, cover the standby lights on electronics, or use an eye mask |
| Noise | Earplugs or steady background sound if you live near a busy road |

## What to do next

- Pick **one** habit to try for 2 weeks; don't change all three at once.
- Make a note in <Tên App/> on evenings when you drink alcohol or have coffee after 15:00.
- After 2 weeks, compare total sleep time, deep sleep, REM and how you feel in the morning on nights with and without that habit.
- Remember that the sleep stages on your device are estimates; look at the trend rather than individual nights.

## When should you see a doctor?

If you still have trouble falling asleep or keep waking up for long stretches despite adjusting your habits, talk to a healthcare provider. Cognitive behavioral therapy for insomnia (CBT-I), which usually lasts 6–8 weeks, is the usual first choice for long-term insomnia. [S47] Don't start supplements or melatonin on your own without professional advice. [S47]

If you snore loudly, your bed partner notices you sometimes seem to stop breathing, or you regularly need alcohol to get to sleep, see a doctor. Sleep apnea needs to be diagnosed through an assessment of your symptoms and a sleep study. [S56]''',
    },
    {
        'n': 50,
        'original_title': 'What Is REM Sleep?',
        'category': 'Sleep',
        'sub_topic': 'Giấc ngủ',
        'metric': 'Giấc ngủ REM',
        'title_vi': 'Giấc ngủ REM là gì và vì sao dậy quá sớm dễ khiến bạn hụt REM?',
        'title_en': 'What REM sleep is and why waking too early tends to cut it short',
        'summary_vi': 'REM có những đặc điểm gì, thường xuất hiện vào lúc nào trong đêm, khoa học biết gì về vai trò của nó, và cách đọc con số REM trên thiết bị đeo.',
        'summary_en': 'What sets REM apart, when it usually happens during the night, what science knows about its role, and how to read the REM figure on your wearable.',
        'takeaway_vi': 'REM thường nhiều hơn về cuối đêm, nên dậy sớm hơn hẳn thường lấy đi phần REM; hãy theo dõi xu hướng thay vì chạy theo số phút của từng đêm.',
        'takeaway_en': "REM tends to be more plentiful toward the end of the night, so waking up much earlier than usual often eats into it. Follow the trend rather than chasing each night's minutes.",
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S20', 'S67', 'S75', 'S77'],
        'hero_ref': ('LM_SL_02', 'inline'),
        'hero_caption_vi': 'Biểu đồ các giai đoạn giấc ngủ (hypnogram): các đoạn REM thường dài hơn về cuối đêm.',
        'hero_caption_en': 'A sleep hypnogram: REM periods tend to lengthen toward the end of the night.',
        'body': '''Chuông báo thức reo lúc 5:00 để kịp chuyến bay sớm. Bạn bật dậy giữa một giấc mơ rất thật, rồi cả buổi sáng đầu óc cứ lơ mơ. Chuyện này không hẳn ngẫu nhiên: những giờ gần sáng thường là lúc giấc ngủ REM xuất hiện nhiều.

Hiểu REM là gì và nằm ở đâu trong đêm giúp bạn giải thích những buổi sáng như vậy, và đọc số liệu REM trên <Tên App/> đúng cách hơn.

## Giấc ngủ REM là gì?

REM là viết tắt của *Rapid Eye Movement*, nghĩa là chuyển động mắt nhanh. Trong giai đoạn này, mắt giật nhanh dưới mí, não hoạt động gần giống lúc thức, và phần lớn giấc mơ diễn ra ở đây. [S20]

Có ba đặc điểm khiến REM khác hẳn ngủ sâu:

- **Cơ bắp thả lỏng hoàn toàn.** Đây là cơ chế bình thường để bạn không "diễn" lại giấc mơ. [S20]
- **Hệ thần kinh giao cảm hoạt động mạnh hơn**, khác với giấc NREM, khi nhịp tim và huyết áp giảm. [S67]
- **Cơ thể không điều hòa thân nhiệt tốt** như lúc bình thường. [S20]

## REM nằm ở đâu trong đêm?

Mỗi đêm thường có 4–6 chu kỳ ngủ, mỗi chu kỳ kéo dài khoảng 80–100 phút. [S20] Đầu đêm, ngủ sâu chiếm nhiều hơn; càng về cuối đêm, REM càng nhiều. [S20]

**Ví dụ minh họa:** Bạn ngủ lúc 23:00.

| Giờ thức | Thời gian ngủ | Số chu kỳ ước tính (80–100 phút mỗi chu kỳ) |
|---|---|---|
| 7:00 | 8 giờ (480 phút) | Khoảng 5–6 |
| 5:00 | 6 giờ (360 phút) | Khoảng 3,5–4,5 |

Dậy lúc 5:00 không chỉ làm bạn ngủ ít hơn 2 tiếng. Hai tiếng bị mất nằm trọn ở cuối đêm, đúng phần thường có nhiều REM hơn. Bạn cũng dễ bị đánh thức giữa một chu kỳ, nên cảm giác lơ mơ là điều dễ hiểu.

## REM giúp gì cho bạn?

Giấc ngủ giúp học tập và hình thành trí nhớ dài hạn. [S67] Ngủ không đủ hoặc ngủ kém có thể khiến bạn khó tập trung và khó suy nghĩ mạch lạc. [S67]

REM thường được nhắc đến cùng trí nhớ và cảm xúc. Tuy vậy, các nguồn y tế công cộng hiện mô tả lợi ích này cho giấc ngủ nói chung, và các nhà khoa học vẫn đang tìm hiểu vai trò riêng của từng giai đoạn. Vì thế, đừng xem REM như một "ô nhớ" có thể nạp đầy bằng mẹo.

REM cũng thay đổi theo tuổi: trẻ sơ sinh dành nhiều thời gian cho REM hơn người lớn. [S20]

## Đọc con số REM trên màn hình thế nào?

Thiết bị đeo không đo sóng não hay chuyển động mắt như đa ký giấc ngủ ở phòng khám. Nó ước tính giai đoạn ngủ từ nhịp tim và chuyển động, nên có giới hạn khi phân loại giai đoạn. [S75] Một số nền tảng, như Apple Health, còn có nhãn "đang ngủ, chưa xác định giai đoạn" bên cạnh REM, Core và Deep. [S77] Vì vậy, khi dữ liệu đến từ nhiều nguồn, tổng REM có thể khác nhau.

Hãy xem REM như một xu hướng nhiều tuần, đặt cạnh tổng thời gian ngủ và cảm giác tỉnh táo ban ngày.

## Làm gì tiếp theo?

- Mở <Tên App/>, so REM của những đêm dậy sớm với những đêm ngủ đủ giấc.
- Khi buộc phải dậy sớm, cố gắng đi ngủ sớm hơn tương ứng thay vì chỉ cắt phần cuối đêm.
- Đừng đặt mục tiêu theo số phút REM của người khác.
- Nếu muốn có thêm cách bảo vệ ngủ sâu và REM, hãy xem bài về ba thói quen hỗ trợ ngủ phục hồi.

## Khi nào cần đi khám?

Bình thường, cơ bắp thả lỏng trong lúc REM để bạn không cử động theo giấc mơ. [S20] Nếu bạn hoặc người ngủ cùng thấy bạn thường la hét, đấm đá hay ngã khỏi giường khi đang mơ, hãy đi khám chuyên khoa giấc ngủ hoặc thần kinh. Bạn cũng nên đi khám nếu ác mộng lặp lại làm bạn sợ đi ngủ, hoặc nếu ngủ đủ giờ mà vẫn buồn ngủ nhiều ban ngày.''',
        'body_en': '''Your alarm goes off at 5:00 so you can catch an early flight. You jolt awake in the middle of a vivid dream, and your head feels foggy all morning. That's not entirely a coincidence: the hours just before dawn are often when REM sleep is most plentiful.

Understanding what REM is and where it falls in the night helps explain mornings like that, and helps you read the REM data in <Tên App/> more accurately.

## What is REM sleep?

REM stands for *Rapid Eye Movement*. During this stage, your eyes dart quickly beneath your eyelids, your brain is almost as active as when you're awake, and most dreaming happens here. [S20]

Three features set REM clearly apart from deep sleep:

- **Your muscles go completely limp.** This is a normal mechanism that stops you from "acting out" your dreams. [S20]
- **Your sympathetic nervous system is more active**, unlike during NREM sleep, when heart rate and blood pressure drop. [S67]
- **Your body doesn't regulate its temperature** as well as it normally does. [S20]

## Where does REM fall in the night?

A typical night has 4–6 sleep cycles, each lasting about 80–100 minutes. [S20] Early in the night, deep sleep takes up more of each cycle; the closer you get to morning, the more REM there is. [S20]

**Illustrative example:** You go to bed at 23:00.

| Wake time | Time asleep | Estimated cycles (80–100 minutes each) |
|---|---|---|
| 7:00 | 8 hours (480 minutes) | About 5–6 |
| 5:00 | 6 hours (360 minutes) | About 3.5–4.5 |

Getting up at 5:00 doesn't just mean 2 hours less sleep. Those 2 hours come entirely from the end of the night, the part that usually holds more REM. You're also more likely to be woken mid-cycle, so it's no surprise you feel groggy.

## How does REM help you?

Sleep helps you learn and form long-term memories. [S67] Not getting enough sleep, or sleeping poorly, can make it hard to concentrate and think clearly. [S67]

REM is often mentioned in connection with memory and emotions. However, public health sources currently describe these benefits for sleep as a whole, and scientists are still working out the specific role of each stage. So don't think of REM as a "memory tank" you can top up with tricks.

REM also changes with age: newborns spend more time in REM than adults do. [S20]

## How should you read the REM number on your screen?

A wearable doesn't measure brain waves or eye movements the way polysomnography does in a sleep clinic. It estimates sleep stages from heart rate and movement, so it has limits when classifying stages. [S75] Some platforms, such as Apple Health, also have an "asleep, unspecified" label alongside REM, Core and Deep. [S77] So when your data comes from several sources, your REM totals may not match.

Treat REM as a trend over several weeks, alongside your total sleep time and how alert you feel during the day.

## What to do next

- Open <Tên App/> and compare your REM on early-start nights with nights when you got a full night's sleep.
- When you have to get up early, try to go to bed correspondingly earlier rather than just cutting off the end of the night.
- Don't set goals based on someone else's REM minutes.
- For more ways to protect deep sleep and REM, see the article on three habits that support restorative sleep.

## When should you see a doctor?

Normally, your muscles go limp during REM so you don't move along with your dreams. [S20] If you or a bed partner notice that you often shout, punch, kick or fall out of bed while dreaming, see a sleep specialist or neurologist. You should also see a doctor if recurring nightmares make you afraid to go to sleep, or if you sleep enough hours but are still very sleepy during the day.''',
    },
    {
        'n': 51,
        'original_title': '3 Tips to Improve Your Sleep',
        'category': 'Sleep',
        'sub_topic': 'Giấc ngủ',
        'metric': 'Ba bước cải thiện giấc ngủ',
        'title_vi': 'Ba bước giúp vào giấc dễ hơn và bớt trằn trọc trên giường',
        'title_en': 'Three steps to fall asleep more easily and spend less time lying awake',
        'summary_vi': 'Nằm lâu không đồng nghĩa với ngủ nhiều. Ba bước hành vi giúp giường ngủ gắn lại với giấc ngủ: lên giường khi buồn ngủ, một giờ yên tĩnh trước khi ngủ, và chuẩn bị từ ban ngày.',
        'summary_en': "More time in bed doesn't mean more sleep. Three behavioral steps help your bed become linked with sleep again: go to bed only when you're sleepy, take a quiet hour before sleep, and prepare during the day.",
        'takeaway_vi': 'Chỉ lên giường khi buồn ngủ, rời giường nếu trằn trọc, tắt màn hình trước giờ ngủ và ngủ trưa không quá 20 phút giúp bạn bớt thời gian nằm thức trên giường.',
        'takeaway_en': "Go to bed only when you're sleepy, get up if you're tossing and turning, switch off screens before bedtime and keep naps to 20 minutes or less, and you'll spend less time lying awake in bed.",
        'read_time': '5 phút',
        'read_time_en': '5 min',
        'sources': ['S47', 'S49', 'S56', 'S72', 'S74', 'S88'],
        'hero_ref': ('MW_SXO_01', 'hero'),
        'hero_caption_vi': 'Đọc sách trên giường dưới ánh đèn dịu; một thói quen thư giãn nhẹ trước giờ ngủ giúp dễ vào giấc hơn.',
        'hero_caption_en': 'Reading in bed under soft light; a calm pre-sleep routine makes it easier to fall asleep.',
        'body': '''21:30 bạn đã lên giường cho "chắc ăn", dù chưa hề buồn ngủ. Lướt điện thoại một lúc, trằn trọc một lúc, gần 0:30 mới thiếp đi, rồi 6:30 báo thức reo. Bạn nằm trên giường 9 tiếng mà chỉ ngủ được khoảng 6 tiếng.

Nằm lâu không đồng nghĩa với ngủ nhiều. Bài này tập trung vào chuyện **vào giấc và ngủ liền mạch**, với ba bước hành vi dễ thử ngay tuần này.

## Hiệu suất ngủ cho bạn biết điều gì?

Hiệu suất ngủ là tỷ lệ giữa thời gian thực sự ngủ và thời gian nằm trên giường. [S49] Theo ví dụ minh họa trên: 6 ÷ 9 × 100 ≈ 67%. Nghĩa là gần một phần ba thời gian trên giường bạn đang thức.

Con số này không phải điểm số chẩn đoán. Nó chỉ gợi ý giường ngủ đang dần gắn với việc thức và lo lắng, thay vì gắn với giấc ngủ.

## Bước 1: Chỉ lên giường khi thật sự buồn ngủ

Kiểm soát kích thích là một phần của liệu pháp nhận thức hành vi cho mất ngủ (CBT-I). Nguyên tắc rất đơn giản: chỉ đi ngủ khi buồn ngủ, và rời giường nếu không ngủ được. [S47]

- Thấy mình trằn trọc và bắt đầu sốt ruột thì ra khỏi giường; không cần canh đồng hồ từng phút.
- Sang chỗ ánh sáng dịu, làm việc nhẹ nhàng như đọc sách giấy, rồi quay lại khi thấy buồn ngủ.
- Dù đêm qua ngủ ít, sáng vẫn dậy đúng giờ quen.

## Bước 2: Dành một giờ yên tĩnh trước khi ngủ

NHLBI khuyên dùng giờ cuối cùng trước khi ngủ cho hoạt động yên tĩnh, tránh tập luyện cường độ cao và ánh sáng nhân tạo mạnh từ TV hay máy tính. Tắm nước ấm hoặc tập thư giãn cũng có ích. [S74] CDC khuyên tắt thiết bị điện tử ít nhất 30 phút trước giờ ngủ. [S88]

Mẹo nhỏ: sạc điện thoại ở ngoài phòng ngủ. Khi không có điện thoại trong tầm tay, bạn khó "lướt thêm năm phút" hơn nhiều.

## Bước 3: Chuẩn bị cho giấc ngủ từ ban ngày

| Ban ngày | Nên làm |
|---|---|
| Buổi sáng, buổi trưa | Ra ngoài trời khi có thể và vận động thường xuyên [S74] [S88] |
| Ngủ trưa | Không quá 20 phút; nếu khó vào giấc buổi tối thì ngủ trưa sớm hơn hoặc bỏ hẳn [S74] |
| Buổi tối | Tránh tập nặng sát giờ ngủ [S74] |

## Ví dụ: sau hai tuần thay đổi

Ví dụ minh họa: bạn chỉ lên giường lúc khoảng 23:00 khi đã buồn ngủ, rời giường nếu trằn trọc, và dậy 6:30 đều đặn. Thời gian trên giường còn 7,5 giờ, trong đó ngủ được khoảng 6,75 giờ: 6,75 ÷ 7,5 × 100 = 90%.

Hiệu suất tăng rõ, nhưng hãy nhìn cả tổng giờ ngủ. Người trưởng thành thường cần 7–9 giờ mỗi đêm. [S72] Khi vào giấc đã dễ hơn, bạn có thể lùi giờ lên giường sớm dần, mỗi lần một ít. Đừng tự cắt mạnh thời gian trên giường: phương pháp giới hạn giờ nằm trong CBT-I nên được thực hiện với chuyên gia. [S47]

## Làm gì tiếp theo?

- Xem hiệu suất ngủ và thời gian trên giường của 2 tuần gần nhất trên <Tên App/>.
- Chọn giờ thức cố định và chỉ lên giường khi buồn ngủ.
- Đặt "giờ tắt màn hình" ít nhất 30 phút trước khi ngủ.
- Ghi ngắn trên <Tên App/> những tối bạn phải rời giường, để thấy tình hình có cải thiện dần không.

## Khi nào cần đi khám?

Hãy trao đổi với nhân viên y tế nếu bạn thường xuyên khó ngủ, hoặc có dấu hiệu của các rối loạn giấc ngủ phổ biến. [S88] CBT-I thường kéo dài 6–8 tuần và là lựa chọn đầu tiên thường dùng cho mất ngủ kéo dài. [S47]

Nếu bạn ngáy to, có lúc như ngừng thở hoặc thở hắt khi ngủ, hay buồn ngủ đến mức gà gật khi lái xe, đừng chờ thêm. Ngưng thở khi ngủ cần được bác sĩ đánh giá và có thể cần đo giấc ngủ. [S56]''',
        'body_en': '''You're in bed by 21:30 "just to be safe", even though you're not the least bit sleepy. You scroll on your phone for a while, toss and turn for a while, finally drop off around 0:30, and then the alarm goes off at 6:30. You spent 9 hours in bed but only slept about 6.

More time in bed doesn't mean more sleep. This article focuses on **falling asleep and staying asleep**, with three behavioral steps you can try this week.

## What does sleep efficiency tell you?

Sleep efficiency is the ratio between the time you actually spend asleep and the time you spend in bed. [S49] Using the example above: 6 ÷ 9 × 100 ≈ 67%. In other words, you're awake for nearly a third of your time in bed.

This number isn't a diagnostic score. It simply suggests that your bed is becoming linked with being awake and worrying, rather than with sleep.

## Step 1: Go to bed only when you're truly sleepy

Stimulus control is part of cognitive behavioral therapy for insomnia (CBT-I). The principle is simple: go to bed only when you're sleepy, and get out of bed if you can't sleep. [S47]

- If you notice you're tossing and turning and starting to get frustrated, get out of bed; there's no need to watch the clock minute by minute.
- Go somewhere with soft lighting, do something calm like reading a paper book, and come back when you feel sleepy.
- Even if you slept badly, still get up at your usual time in the morning.

## Step 2: Set aside a quiet hour before bed

NHLBI recommends spending the last hour before bed on quiet activities and avoiding intense exercise and bright artificial light from the TV or computer. A warm bath or relaxation exercises can also help. [S74] CDC recommends turning off electronic devices at least 30 minutes before bedtime. [S88]

A small tip: charge your phone outside the bedroom. When it's not within arm's reach, it's much harder to "scroll for five more minutes".

## Step 3: Prepare for sleep during the day

| During the day | What to do |
|---|---|
| Morning and midday | Get outside when you can and stay physically active [S74] [S88] |
| Naps | No more than 20 minutes; if you struggle to fall asleep at night, nap earlier or skip it altogether [S74] |
| Evening | Avoid hard exercise close to bedtime [S74] |

## Example: after two weeks of changes

Illustrative example: you go to bed around 23:00, only once you're sleepy, get up if you're tossing and turning, and get up at 6:30 every day. Your time in bed drops to 7.5 hours, of which you sleep about 6.75 hours: 6.75 ÷ 7.5 × 100 = 90%.

Your efficiency has clearly improved, but look at your total sleep time too. Adults generally need 7–9 hours a night. [S72] Once falling asleep becomes easier, you can gradually move your bedtime earlier, a little at a time. Don't sharply cut your time in bed on your own: the sleep restriction technique in CBT-I should be done with a specialist. [S47]

## What to do next

- Look at your sleep efficiency and time in bed for the last 2 weeks in <Tên App/>.
- Choose a fixed wake time and go to bed only when you're sleepy.
- Set a "screens-off time" at least 30 minutes before bed.
- Make a quick note in <Tên App/> on nights you have to get out of bed, so you can see whether things are gradually improving.

## When should you see a doctor?

Talk to a healthcare provider if you often have trouble sleeping or show signs of common sleep disorders. [S88] CBT-I usually lasts 6–8 weeks and is the usual first choice for long-term insomnia. [S47]

If you snore loudly, sometimes seem to stop breathing or gasp in your sleep, or feel so sleepy that you nod off while driving, don't wait. Sleep apnea needs to be assessed by a doctor and may require a sleep study. [S56]''',
    },
]
