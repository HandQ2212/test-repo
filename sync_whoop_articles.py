"""Publish the independently written WHOOP education collection into the blog data.

The portable data/whoop_article_records.json snapshot is kept in this repository.
Only --import-research reads the sibling research directory. Normal rebuilds retain
the snapshot and merge it after the 83 existing long-form records.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse
import json
import math
import re
import shutil
from html import escape

BASE = Path(__file__).resolve().parent
LIVE = 'https://test-repo-y1wb.onrender.com'
PUBLISHED_ON = '2026-10-27'
PREFIX = 'WHOOP-ART-'

# Reuse reviewed, licensed assets by their actual visible subject. No WHOOP
# marketing images or screenshots are copied. Each reused image retains its credit.
HERO = {
    1: ('DM_AC_02', 'hero'),
    2: ('LM_AC_01', 'inline'),
    3: ('DM_RC_02', 'hero'),
    4: ('DM_AC_01', 'hero'),
    5: ('DM_AC_01', 'inline'),
    6: ('MW_NUT_01', 'hero'),
    7: ('DM_AC_02', 'inline'),
    8: ('DM_RC_02', 'inline'),
    9: ('LM_SL_01', 'hero'),
    10: ('DM_HW_01', 'inline'),
    11: ('DM_RC_01', 'inline'),
    12: ('MW_SXH_08', 'hero'),
    13: ('LM_SL_02', 'hero'),
    14: ('DM_SL_02', 'inline'),
    15: ('DM_SL_02', 'hero'),
    16: ('LM_SL_02', 'hero'),
    17: ('WH_30', 'inline'),
    18: ('MW_NUT_07', 'hero'),
    19: ('MW_NUT_03', 'hero'),
    20: ('LM_SL_01', 'hero'),
    21: ('MW_REL_08', 'hero'),
    22: ('MW_SXO_01', 'hero'),
    23: ('DM_HW_01', 'hero'),
    24: ('DM_SL_01', 'hero'),
    25: ('WH_16', 'hero'),
    26: ('DM_WH_01', 'hero'),
    27: ('LM_HW_02', 'hero'),
    28: ('MW_SXH_08', 'hero'),
    29: ('MW_SXH_02', 'hero'),
}

HERO_CAPTIONS = {
    1: ('Người tập ngồi nghỉ sau vận động.',
        'A break between exercise activities; planning load includes movement and rest.'),
    2: ('Đi bộ nhanh ngoài trời; một hình thức vận động cơ bản để tích lũy số bước chân hàng ngày.',
        'Brisk walking outdoors; a fundamental activity for accumulating daily steps.'),
    3: ('Hai người đi bộ trên lối đi trong công viên; tạo thói quen đi bộ duy trì đều đặn mỗi ngày.',
        'Two people walking in a park; building a sustainable daily walking habit.'),
    4: ('Chạy cùng người đồng hành tạo cơ hội kiểm tra khả năng trò chuyện và duy trì đúng vùng nhịp tim.',
        'Running with a partner enables the talk test to help maintain target heart rate zones.'),
    5: ('Dây đeo ngực dùng để ghi nhận nhịp tim khi vận động.',
        'A chest strap used to record heart rate during activity.'),
    6: ('Bữa ăn gồm thịt gà, khoai tây và rau; ảnh minh họa, không cung cấp số calo của khẩu phần.',
        'A meal with chicken, potatoes and vegetables; the image does not establish its calorie content.'),
    7: ('Bữa ăn cân bằng kết hợp với vận động giúp điều hòa năng lượng nạp vào và tiêu hao trong ngày.',
        'A balanced meal alongside physical activity helps regulate daily energy intake and expenditure.'),
    8: ('Đạp xe nhẹ nhàng hoặc vận động nhẹ giúp cơ thể phục hồi chủ động sau các ngày tập nặng.',
        'Gentle cycling or active recovery helps stimulate blood flow after intense training days.'),
    9: ('Cảm biến quang học trên mặt dưới của một thiết bị đeo; ảnh minh họa nguồn tín hiệu có thể dùng khi theo dõi nhịp tim.',
        'An optical sensor on a wearable, illustrating a possible source of heart-rate data.'),
    10: ('Sơ đồ giải phẫu phế nang và mao mạch phổi, nơi diễn ra quá trình trao đổi khí trong từng nhịp thở.',
         'Anatomical diagram of pulmonary alveoli and capillaries where gas exchange occurs during breathing.'),
    11: ('Chuyển động của cơ hoành và khoang ngực giữa thì hít vào và thở ra khi đếm nhịp thở khi nghỉ.',
         'Movement of the diaphragm and thoracic cage between inhalation and exhalation when counting resting breaths.'),
    12: ('Ảnh minh họa buổi trao đổi và thăm khám với bác sĩ khi nhận thấy nhịp thở tăng hoặc có triệu chứng bất thường.',
         'Medical consultation illustrating when an elevated breathing rate or unusual symptoms warrant clinical evaluation.'),
    13: ('Một người tham gia ghi dữ liệu giấc ngủ với các điện cực.',
         'A person participating in sleep recording with electrodes.'),
    14: ('Mẫu nhật ký giấc ngủ theo dõi khung giờ đi ngủ và thức giấc để đánh giá tính nhất quán của lịch ngủ.',
         'Sleep diary template for tracking bedtime and wake time to evaluate sleep schedule consistency.'),
    15: ('Nằm nghỉ ngơi trên giường để cơ thể hồi phục sau những ngày tích lũy nợ ngủ.',
         'Resting in bed to allow the body to recover from accumulated sleep loss.'),
    16: ('Một người tham gia ghi dữ liệu giấc ngủ với các điện cực trong cơ sở theo dõi giấc ngủ.',
         'A person undergoing sleep monitoring with electrodes in a sleep facility.'),
    17: ('Một người nghỉ sau buổi vận động.',
         'A person resting after exercise.'),
    18: ('Các phần ăn được chuẩn bị sẵn: một ví dụ sắp xếp môi trường để bữa ăn thuận tiện hơn; không quy định khẩu phần cá nhân.',
         'Prepared meals illustrate making food easier to access; the photo does not prescribe individual portions.'),
    19: ('Một bữa ăn được chuẩn bị sẵn; ảnh không xác định đủ thành phần dinh dưỡng của khẩu phần.',
         'A prepared meal; the photo does not establish its nutritional composition.'),
    20: ('Cảm biến quang học ở mặt dưới một thiết bị đeo.',
         'An optical sensor on the underside of a wearable.'),
    21: ('Hai người nằm nghỉ trên giường.',
         'Two people resting in bed.'),
    22: ('Hai người trò chuyện trong một buổi tư vấn.',
         'Two people talking during a consultation.'),
    23: ('Một người ngồi yên trong tư thế thiền.',
         'A person sitting in a meditation posture.'),
    24: ('Một người tham gia ghi dữ liệu giấc ngủ với các điện cực.',
         'A person participating in sleep recording with electrodes.'),
    25: ('Cảm biến quang học phát sáng ở mặt dưới một đồng hồ.',
         'An illuminated optical sensor on a watch.'),
    26: ('Một người thực hiện bài tập vận động cánh tay.',
         'A person performing an arm exercise.'),
    27: ('Mặt nạ thu khí thở và hệ thống COSMED trong bố trí đo lường VO2 max và năng lực tim mạch.',
         'Breathing mask and COSMED metabolic cart measuring VO2 max and cardiorespiratory fitness.'),
    28: ('Ảnh minh họa buổi trao đổi với nhân viên y tế về sức khỏe tim mạch.',
         'A medical consultation illustrating a discussion about heart health.'),
    29: ('Đo huyết áp với vòng bít trong một buổi chăm sóc sức khỏe; ảnh minh họa phương pháp đo vật lý tiêu chuẩn.',
         'Blood pressure measurement with an upper-arm cuff during health care; illustrating the standard physical measurement.'),
}

TAKEAWAYS = [
    'Ghi thời lượng và mức gắng sức để phân bố tải tập phù hợp khả năng phục hồi.',
    'Xem nguồn dữ liệu và khoảng thiếu trước khi so số bước giữa các ngày.',
    'Bắt đầu từ mức vận động đang duy trì được, rồi thêm những quãng đi bộ phù hợp.',
    'Xác nhận đang dùng %HRR hay %HRmax trước khi so ngưỡng vùng giữa hai thiết bị.',
    'Kiểm tra tín hiệu và nguồn HRmax trước khi sửa; ghi lại ngày và giá trị đã thay đổi.',
    'Dùng ước tính calo để nhìn xu hướng, không điều chỉnh bữa ăn theo đúng từng calo hiển thị.',
    'Cập nhật hồ sơ và kiểm tra cách đeo trước khi diễn giải chênh lệch tiêu hao năng lượng.',
    'Đặt điểm phục hồi cạnh cảm nhận và triệu chứng trước khi chọn mức tập hôm nay.',
    'So HRV với lịch sử của chính bạn, cùng cách đo, thay vì chạy theo số của người khác.',
    'Theo dõi thay đổi nhịp thở trong cùng bối cảnh; không dùng một ngưỡng để tự chẩn đoán.',
    'Ghi thời điểm, điều kiện và triệu chứng khi đếm nhịp thở; không coi một phút ban ngày là hiệu chuẩn cho cả đêm.',
    'Ưu tiên tình trạng hiện tại khi nhịp thở tăng; khó thở rõ cần được đánh giá, không chờ thêm dữ liệu.',
    'Xem thời gian ngủ cùng cảm giác tỉnh táo để chọn thay đổi phù hợp.',
    'Phân biệt lịch ngủ đều với thời gian trên giường và thời gian thực sự ngủ.',
    'Dành cơ hội ngủ phù hợp trong những ngày tiếp theo, không chỉ chờ nợ ngủ của ứng dụng về 0.',
    'Đọc số giờ và tỷ lệ REM/SWS cùng nhau; tỷ lệ cao hơn không tự bảo đảm ngủ tốt hơn.',
    'Kiểm tra nguồn, đơn vị và điều kiện đo khối nạc; khối nạc không đồng nghĩa khối cơ.',
    'Chọn một thói quen vừa sức và có thể lặp lại, thay vì tìm sáu mẹo bảo đảm giảm cân.',
    'Ưu tiên đủ năng lượng và chất dinh dưỡng trước khi tối ưu tỷ lệ macros từ một điểm Recovery.',
    'Đặt tín hiệu cơ thể cạnh cảm nhận và hoàn cảnh; không dùng chúng để chẩn đoán.',
    'Thử một thay đổi buổi tối có thể duy trì và theo dõi cả giấc ngủ lẫn cảm nhận ban ngày.',
    'Quan tâm cảm xúc, biểu hiện cơ thể và ảnh hưởng sinh hoạt cùng với dữ liệu thiết bị.',
    'Chọn một tình huống stress thường lặp lại và đánh giá việc nghỉ/thư giãn bằng trải nghiệm thực tế.',
    'Phân biệt nhu cầu ngủ, thời gian trên giường và thời gian thực sự ngủ.',
    'Phân biệt Live HR với dữ liệu qua đêm; khoảng tham chiếu không thay đánh giá triệu chứng.',
    'Ghi hiệp, lần lặp và mức tạ cùng cảm nhận để hiểu buổi tập.',
    'Tuổi sinh học là đầu ra của mô hình, không dự báo tuổi thọ cá nhân.',
    'Phân biệt ECG và sàng lọc bằng cảm biến quang học; kết quả bình thường không loại trừ mọi bệnh tim.',
    'Đo huyết áp bằng máy vòng bít phù hợp, ghi lại kết quả và không tự đổi thuốc.',
]


# Short, article-specific labels shown on the cover of each card.
CARD_LABELS = [
    'Tải tập', 'Theo dõi bước chân', 'Mục tiêu bước chân', 'Vùng nhịp tim',
    'Nhịp tim tối đa', 'Năng lượng ăn vào và tiêu hao', 'Ước tính calo trên app',
    'Phục hồi hằng ngày', 'Biến thiên nhịp tim (HRV)', 'Nhịp thở khi ngủ',
    'Đếm nhịp thở khi nghỉ', 'Nhịp thở tăng', 'Điểm ngủ và ngủ đủ',
    'Giờ ngủ và thời gian trên giường', 'Nợ ngủ', 'Giấc ngủ sâu và REM',
    'Thành phần cơ thể', 'Thói quen quản lý cân nặng', 'Dinh dưỡng đa lượng',
    'Theo dõi stress', 'Stress và giấc ngủ', 'Dấu hiệu stress', 'Quản lý stress',
    'Nhu cầu và tính liên tục của giấc ngủ', 'Các chỉ số sức khỏe',
    'Nhật ký tập sức mạnh', 'Tuổi sinh học', 'Điện tâm đồ và nhịp tim', 'Huyết áp',
    'Hiểu tải tập toàn diện', 'Khái niệm tải tập', 'Cách tính tải tập',
    'Vùng nhịp tim 1', 'Vùng nhịp tim 2', 'Vùng nhịp tim 3', 'Vùng nhịp tim 4',
    'Vùng nhịp tim 5', 'Khái niệm nhịp tim tối đa', 'Nhịp tim trung bình',
    'Phục hồi và lối sống', 'Nhật ký thói quen hằng ngày', 'Khái niệm phục hồi',
    'Khái niệm HRV', 'Thói quen hỗ trợ HRV', 'Nhịp thở khi nhiễm trùng',
    'Tính nhất quán giấc ngủ', 'Nhịp sinh học', 'Khái niệm ngủ phục hồi',
    'Hỗ trợ ngủ sâu và REM', 'Giấc ngủ REM', 'Ba bước cải thiện giấc ngủ',
]


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def cite(text, sources):
    text=text.replace('<Tên App/>','&lt;Tên App/&gt;')
    return re.sub(r'\[(S\d+)\]', lambda m: f'[{m[1]}]({sources[m[1]]["url"]})', text)


def import_research(research):
    items = read(research/'articles.json')
    sources = {s['id']:s for s in read(research/'sources.json')}
    source_labels = read(research/'public_source_labels.json')
    source_labels.update({sid:s['display_label'] for sid,s in sources.items() if s.get('display_label')})
    reviewed_images = {x['id']:x for x in read(research/'images/image_manifest.json')}
    legacy = {a['id']:a for a in read(BASE/'articles.json') if not a['id'].startswith(PREFIX)}
    assert len(items)==29 and len(legacy)==83
    records=[]
    custom_heroes=read(BASE/'data/whoop_custom_heroes.json')
    for n,item in enumerate(items,1):
        aid=item['id']
        ref_list=[]
        for sid in item['sources']:
            s=sources[sid]
            ref_list.append(dict(id='whoop_'+sid,title=s['title'],url=s['url'],kind=s['kind'],
                                 display_label_vi=source_labels[sid],
                                 support_vi=s['supports'],support_en=s['supports'],
                                 checked_date=s['checked_on'],verification_method=s['verification_method'],
                                 publisher=s['publisher'],pmid=s.get('pmid',''),doi=s.get('doi','')))
        body=cite(item['body'],sources)
        body+='\n\n## Nguồn tham khảo và phạm vi hỗ trợ\n\n'
        for sid in item['sources']:
            s=sources[sid]
            bibliography=s.get('bibliographic_citation','')
            ids=(' PMID '+s['pmid']+'.') if s.get('pmid') else ''
            ids+=(' DOI '+s['doi']+'.') if s.get('doi') else ''
            scope=re.sub('WHOOP','thiết bị trong nguồn',s['supports'],flags=re.I)
            body+=f'- **{sid}** — {bibliography} [{source_labels[sid]}]({s["url"]}).{ids} Phạm vi tài liệu: {scope}\n'
            if s.get('related_correction'):
                r=s['related_correction']
                body+=f'  Có [đính chính liên quan]({r["url"]}); chưa đối chiếu được toàn văn đính chính.\n'
        body+=(f'\n> Bài biên soạn độc lập bởi Pulse & Vitality. Nội dung chỉnh ngày 29/10/2026; '
               f'nguồn đối chiếu {item["checked_on"]}. Liên kết được đặt tên theo chủ đề; tên tài liệu gốc và đơn vị phát hành có trên trang nguồn.\n')
        hero={}
        if str(n) in custom_heroes:
            hero=deepcopy(custom_heroes[str(n)])
        elif n in HERO:
            source_art,role=HERO[n]
            hero=deepcopy(next(x for x in legacy[source_art]['image_attributions'] if x['role']==role))
            hero.update(article_id=aid,role='hero')
            # Portrait photographs use a wide frame; scientific diagrams retain contain.
            if (n in (9,20) or hero.get('height',0)>hero.get('width',0)) and hero['asset'].lower().endswith(('.jpg','.jpeg')):
                hero['fit']='cover'
        # Captions are factual descriptions of the same, unmodified source asset.
        if hero and n in HERO_CAPTIONS and str(n) not in custom_heroes:
            cap_vi, cap_en = HERO_CAPTIONS[n]
            hero.update(caption_vi=cap_vi, caption_en=cap_en)
        if hero:
            for lang in ['vi','en']:
                hero['alt_'+lang]=hero['caption_'+lang]
        category={'Recovery_Stress':'Recovery','Life_Heart_BP':'Health & Wellness',
                  'Healthspan_Body':'Health & Wellness'}.get(item['group'],item['group'])
        limitation='Điểm số và ước tính của thiết bị cần được đọc đúng bối cảnh; bài viết không xác nhận khả năng chẩn đoán hoặc điều trị.'
        if n in (28,29):
            limitation='Phân biệt phương pháp đo và nguồn dữ liệu; không dùng dữ liệu để tự chẩn đoán hoặc đổi thuốc.'
        # No English translation is claimed. English UI explicitly identifies the
        # Vietnamese edition before presenting its actual Vietnamese text.
        en_body='> **Vietnamese edition:** This article is currently available in Vietnamese. The English heading is an editorial title, not a full English translation.\n\n'+body
        records.append(dict(id=aid,type='Learn more',category=category,sub_topic={'Sleep':'Giấc ngủ','Activity':'Vận động','Recovery_Stress':'Phục hồi và stress','Life_Heart_BP':'Tim mạch và huyết áp','Healthspan_Body':'Chỉ số sức khỏe dài hạn'}.get(item['group'],category),
                            gender='All',screen=category+' Screen',metric=CARD_LABELS[n-1],
                            trigger='Educational reading on wearable metrics',title=item['title_en'],title_vi=item['title_vi'],
                            description='Vietnamese edition: '+item['title_en']+'.',description_vi=item['summary_vi'],
                            content=en_body,content_vi=body,takeaway='Vietnamese edition. '+item['title_en']+'.',
                            takeaway_vi=TAKEAWAYS[n-1],reading_time=item['read_time'],reading_time_vi=item['read_time'],
                            thumbnail=hero.get('asset',''),hero_image=hero.get('asset',''),hero_image_fit=hero.get('fit','cover'),
                            hero_image_source_url=hero.get('source_page',''),hero_caption=hero.get('caption_en',''),hero_caption_vi=hero.get('caption_vi',''),
                            inline_image='',inline_image_source_url='',inline_caption='',inline_caption_vi='',
                            source_name=source_labels[item['sources'][0]],source_url=ref_list[0]['url'],references=ref_list,
                            source_checked_date=item['checked_on'],published_on=PUBLISHED_ON,
                            editorial_review_status='Independent Vietnamese rewrite; sources and limitations checked',
                            clinical_review_status='Not recorded',available_languages=['vi'],content_language='vi',
                            evidence_limitations_vi=limitation,
                            evidence_limitations_en='Device estimates require context. This Vietnamese education article does not establish diagnostic or treatment capability.',
                            image_attributions=[hero] if hero else [],image_provenance='Selected licensed illustration only where useful; text-card diagrams replaced with prose and tables.',
                            image_review_status='Subject-specific media retained with credits; no decorative text-card diagrams',
                            independent_rewrite=True,collection='App Health Education',research_content_id=aid,
                            reader_revision=item.get('reader_revision',3),reader_revision_date=item.get('reader_revision_date','2026-10-27'),visual_policy='prose_first_no_text_card_diagram',
                            research_body_sha256=sha256(item['body'].encode()).hexdigest(),
                            original_whoop_card_title=item.get('original_title',''),
                            original_whoop_source_match=item.get('source_match',''),
                            public_url=f'{LIVE}/posts/{aid}.html?lang=vi',
                            deep_review_round=item.get('review_round',1)))
    save(BASE/'data/whoop_article_records.json',records)
    save(BASE/'data/whoop_sources.json',list(sources.values()))
    save(BASE/'data/whoop_image_manifest.json',reviewed_images)
    return records


def sync_video_articles():
    from data.video_articles_catalog import NEW_SOURCES, VIDEO_ARTICLES
    records = read(BASE/'data/whoop_article_records.json')[:29]
    assert len(records) == 29
    # Full English editions for ART-01..29 (Vietnamese text and sources unchanged).
    en_path = BASE/'data/whoop_en_01_29.json'
    if en_path.exists():
        english = read(en_path)
        for rec in records:
            en = english.get(rec['id'])
            if not en:
                continue
            rec.update(title=en['title'], description=en['description'], takeaway=en['takeaway'],
                       reading_time=en['reading_time'], content=en['content'],
                       available_languages=['en', 'vi'],
                       evidence_limitations_en=rec.get('evidence_limitations_en', '').replace('This Vietnamese education article', 'This education article'))
    sources_list = read(BASE/'data/whoop_sources.json')
    sources = {s['id']: s for s in sources_list}
    labels_path = BASE.parent / 'WHOOP_Content_Research' / 'public_source_labels.json'
    source_labels = read(labels_path) if labels_path.exists() else {}
    for s in NEW_SOURCES:
        sources[s['id']] = deepcopy(s)
    for sid, s in sources.items():
        if s.get('display_label'):
            source_labels[sid] = s['display_label']
        elif sid in source_labels:
            s['display_label'] = source_labels[sid]
    legacy = {a['id']: a for a in read(BASE/'articles.json') if not a['id'].startswith(PREFIX)}
    assert len(legacy) == 83
    reviewed_images = read(BASE/'data/whoop_image_manifest.json')
    if isinstance(reviewed_images, list):
        reviewed_images = {x['id']: x for x in reviewed_images}
    heroes_path = BASE/'data/video_article_heroes.json'
    video_heroes = read(heroes_path) if heroes_path.exists() else {}
    sources_en_path = BASE/'data/video_sources_en.json'
    sources_en = read(sources_en_path) if sources_en_path.exists() else {}

    for item in VIDEO_ARTICLES:
        n = item['n']
        aid = f'{PREFIX}{n:02d}'
        ref_list = []
        for sid in item['sources']:
            s = sources[sid]
            ref_list.append(dict(
                id='whoop_' + sid, title=s['title'], url=s['url'], kind=s['kind'],
                display_label_vi=source_labels[sid],
                support_vi=s['supports'], support_en=s['supports'],
                checked_date=s['checked_on'], verification_method=s['verification_method'],
                publisher=s['publisher'], pmid=s.get('pmid', ''), doi=s.get('doi', '')
            ))
        body = cite(item['body'], sources)
        body += '\n\n## Nguồn tham khảo và phạm vi hỗ trợ\n\n'
        for sid in item['sources']:
            s = sources[sid]
            bibliography = s.get('bibliographic_citation', '')
            ids = (' PMID ' + s['pmid'] + '.') if s.get('pmid') else ''
            ids += (' DOI ' + s['doi'] + '.') if s.get('doi') else ''
            scope = re.sub('WHOOP', 'thiết bị trong nguồn', s['supports'], flags=re.I)
            body += f'- **{sid}** — {bibliography} [{source_labels[sid]}]({s["url"]}).{ids} Phạm vi tài liệu: {scope}\n'
            if s.get('related_correction'):
                r = s['related_correction']
                body += f'  Có [đính chính liên quan]({r["url"]}); chưa đối chiếu được toàn văn đính chính.\n'
        body += ('\n> Bài biên soạn độc lập bởi Pulse & Vitality. Nội dung biên soạn ngày 30/11/2026; '
                 'nguồn đối chiếu 2026-11-30. Liên kết được đặt tên theo chủ đề; tên tài liệu gốc và đơn vị phát hành có trên trang nguồn.\n')

        if aid in video_heroes:
            # Article-specific licensed photo (not shared with any other article).
            hero = deepcopy(video_heroes[aid])
        else:
            source_art, role = item['hero_ref']
            hero = deepcopy(next(x for x in legacy[source_art]['image_attributions'] if x['role'] == role))
        hero.update(
            article_id=aid, role='hero',
            caption_vi=item['hero_caption_vi'], caption_en=item['hero_caption_en'],
            alt_vi=item['hero_caption_vi'], alt_en=item['hero_caption_en']
        )
        if hero['asset'].lower().endswith(('.jpg', '.jpeg')):
            hero['fit'] = 'cover'
        else:
            hero['fit'] = 'contain'

        category = item['category']
        limitation = 'Điểm số và ước tính của thiết bị cần được đọc đúng bối cảnh; bài viết không xác nhận khả năng chẩn đoán hoặc điều trị.'
        bilingual = bool(item.get('body_en'))
        if bilingual:
            # Full English edition with its own English reference list.
            en_body = cite(item['body_en'], sources)
            en_body += '\n\n## References and scope of support\n\n'
            for sid, ref in zip(item['sources'], ref_list):
                s = sources[sid]
                en_src = sources_en[sid]
                ref.update(display_label_en=en_src['label_en'], support_en=en_src['supports_en'])
                bibliography = s.get('bibliographic_citation', '')
                ids = (' PMID ' + s['pmid'] + '.') if s.get('pmid') else ''
                ids += (' DOI ' + s['doi'] + '.') if s.get('doi') else ''
                scope = re.sub('WHOOP', 'the device maker', en_src['supports_en'], flags=re.I)
                en_body += f'- **{sid}** — {bibliography} [{en_src["label_en"]}]({s["url"]}).{ids} Scope: {scope}\n'
            en_body += ('\n> Independently written by Pulse & Vitality. Written 30 November 2026; '
                        'sources checked 2026-11-30. Links are named by topic; original document titles and publishers are on the source pages.\n')
        else:
            en_body = '> **Vietnamese edition:** This article is currently available in Vietnamese. The English heading is an editorial title, not a full English translation.\n\n' + body
        records.append(dict(
            id=aid, type='Learn more', category=category, sub_topic=item['sub_topic'],
            gender='All', screen=category + ' Screen', metric=item['metric'],
            trigger='Educational reading on wearable metrics',
            title=item['title_en'], title_vi=item['title_vi'],
            description=item['summary_en'] if bilingual else 'Vietnamese edition: ' + item['title_en'] + '.',
            description_vi=item['summary_vi'],
            content=en_body, content_vi=body,
            takeaway=item['takeaway_en'] if bilingual else 'Vietnamese edition. ' + item['title_en'] + '.',
            takeaway_vi=item['takeaway_vi'],
            reading_time=item['read_time_en'] if bilingual else item['read_time'], reading_time_vi=item['read_time'],
            thumbnail=hero.get('asset', ''), hero_image=hero.get('asset', ''),
            hero_image_fit=hero.get('fit', 'cover'),
            hero_image_source_url=hero.get('source_page', ''),
            hero_caption=hero.get('caption_en', ''), hero_caption_vi=hero.get('caption_vi', ''),
            inline_image='', inline_image_source_url='', inline_caption='', inline_caption_vi='',
            source_name=source_labels[item['sources'][0]], source_url=ref_list[0]['url'],
            references=ref_list, source_checked_date='2026-11-30', published_on='2026-11-30',
            editorial_review_status=('Independent Vietnamese rewrite with full English edition; sources and limitations checked'
                                     if bilingual else 'Independent Vietnamese rewrite; sources and limitations checked'),
            clinical_review_status='Not recorded',
            available_languages=['en', 'vi'] if bilingual else ['vi'], content_language='vi',
            evidence_limitations_vi=limitation,
            evidence_limitations_en=('Device estimates require context. This education article does not establish diagnostic or treatment capability.'
                                     if bilingual else
                                     'Device estimates require context. This Vietnamese education article does not establish diagnostic or treatment capability.'),
            image_attributions=[hero],
            image_provenance='Selected licensed illustration only where useful; text-card diagrams replaced with prose and tables.',
            image_review_status='Subject-specific media retained with credits; no decorative text-card diagrams',
            independent_rewrite=True, collection='App Health Education', research_content_id=aid,
            reader_revision=5, reader_revision_date='2026-11-30',
            visual_policy='prose_first_no_text_card_diagram',
            research_body_sha256=sha256(item['body'].encode()).hexdigest(),
            original_whoop_card_title=item['original_title'],
            original_whoop_source_match='Chuyển từ thẻ Video sang Articles; biên soạn độc lập theo chủ đề với nguồn đã đối chiếu',
            public_url=f'{LIVE}/posts/{aid}.html?lang=vi',
            deep_review_round=2,
        ))
        reviewed_images[aid] = {
            'id': aid, 'active': False, 'file': None, 'sha256': None,
            'source_ids': item['sources'], 'third_party_pixels': False,
            'is_measured_data': False, 'png_matches_current_svg': False, 'png_path': None,
        }

    # English UI labels for bilingual records.
    sub_topic_en = {'Vận động': 'Activity', 'Giấc ngủ': 'Sleep', 'Phục hồi và stress': 'Recovery & stress',
                    'Tim mạch và huyết áp': 'Heart & blood pressure', 'Chỉ số sức khỏe dài hạn': 'Long-term health metrics'}
    for rec in records:
        if rec.get('available_languages') != ['en', 'vi']:
            continue
        rec['sub_topic_en'] = sub_topic_en[rec['sub_topic']]
        labels = [m for m in re.findall(r'\[([^\]]+)\]\(' + re.escape(rec['source_url']) + r'\)', rec['content'])
                  if not re.fullmatch(r'S\d+', m)]
        assert labels, (rec['id'], 'English label for primary source missing')
        rec['source_name_en'] = labels[0]

    ordered_sources = [sources[k] for k in sorted(sources.keys(), key=lambda x: int(x[1:]))]
    save(BASE/'data/whoop_article_records.json', records)
    save(BASE/'data/whoop_sources.json', ordered_sources)
    save(BASE/'data/whoop_image_manifest.json', reviewed_images)
    return records


def merge_whoop_articles():
    path=BASE/'data/whoop_article_records.json'
    if not path.exists():
        return []
    records=read(path)
    current=read(BASE/'articles.json')
    legacy=[a for a in current if not a['id'].startswith(PREFIX)]
    assert len(legacy)==83 and len(records)==51
    merged=legacy+records
    assert len({a['id'] for a in merged})==134
    save(BASE/'articles.json',merged)
    (BASE/'articles_data.js').write_text('const articles = '+json.dumps(merged,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
    manifest=read(BASE/'images/image_manifest.json')
    for a in records:
        manifest[a['id']]=dict(hero_local=a['hero_image'],figure_local=a['inline_image'],
                              hero_source_page=a['hero_image_source_url'],figure_source_page=a['inline_image_source_url'],
                              image_attributions=a['image_attributions'],creator='See asset credits; original SVG by Pulse & Vitality',
                              provenance=a['image_provenance'],evidence_urls=[r['url'] for r in a['references']])
        md=BASE/'markdown'/f'{a["id"]}.md'
        md.write_text(f'# {escape(a["title_vi"])}\n\n{a["content_vi"]}',encoding='utf-8')
    save(BASE/'images/image_manifest.json',manifest)
    return records


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--import-research',type=Path)
    parser.add_argument('--sync-videos',action='store_true')
    args=parser.parse_args()
    if args.import_research:
        import_research(args.import_research.resolve())
    if args.sync_videos:
        sync_video_articles()
    records=merge_whoop_articles()
    print(f'WHOOP collection merged: {len(records)} original Vietnamese articles; 134 total blog records.')
