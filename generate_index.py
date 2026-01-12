
terms = [
    {"name": "1学期", "range": range(1, 8)},
    {"name": "2学期", "range": range(8, 16)},
    {"name": "3学期", "range": range(16, 19)}
]

unit_names = {
    1: "九九の表とかけ算",
    2: "わり算",
    3: "たし算とひき算の筆算",
    4: "時こくと時間",
    5: "一万をこえる数",
    6: "表とグラフ",
    7: "たし算とひき算（工夫した計算）",
    8: "長さ",
    9: "重さ",
    10: "円と球",
    11: "小数",
    12: "何倍でしょう",
    13: "分数",
    14: "□を使った式",
    15: "式と計算",
    16: "三角形",
    17: "総復習",
    18: "かけ算とわり算"
}

unit_dirs = {
    1: "01_九九の表とかけ算",
    2: "02_わり算",
    3: "03_たし算とひき算の筆算",
    4: "04_時こくと時間",
    5: "05_一万をこえる数",
    6: "06_表とグラフ",
    7: "07_たし算とひき算_工夫",
    8: "08_長さ",
    9: "09_重さ",
    10: "10_円と球",
    11: "11_小数",
    12: "12_何倍でしょう",
    13: "13_分数",
    14: "14_□を使った式",
    15: "15_式と計算",
    16: "16_三角形",
    17: "17_総復習",
    18: "18_かけ算とわり算"
}

levels = [
    {"label": "基礎", "file": "01_基礎", "ans": "01_基礎_解答"},
    {"label": "標準", "file": "02_標準", "ans": "02_標準_解答"},
    {"label": "応用", "file": "03_応用", "ans": "03_応用_解答"},
    {"label": "思考力", "file": "04_思考力", "ans": "04_思考力_解答"},
    {"label": "まとめ", "file": "05_まとめ", "ans": "05_まとめ_解答"},
]

html_head = """<!DOCTYPE html>
<html lang="ja">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>3年生 算数プリント | 神教材製作所</title>
    <meta name="description" content="現場の先生が作った、すぐに印刷して使える3年生算数プリント。AI活用・全18単元無料公開。">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #4b5563;
            --accent: #2563eb;
            --bg: #f9fafb;
            --card-bg: #ffffff;
            --text-main: #1f2937;
            --text-sub: #6b7280;
            --border: #e5e7eb;
            --ans-bg: #fff1f2;
            --ans-text: #bef264;
             /* 解答ボタンの色調整 (少し落ち着いた赤/ピンク系) -> 元の変更 */
             --ans-btn-text: #9f1239;
             --ans-btn-border: #fecdd3;
             --ans-btn-bg: #fff1f2;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Noto Sans JP', sans-serif; background: var(--bg); color: var(--text-main); line-height: 1.6; padding-bottom: 60px; }

        /* Header */
        header { background: #fff; border-bottom: 1px solid var(--border); padding: 24px 20px; text-align: center; }
        .header-inner { max-width: 1000px; margin: 0 auto; }
        h1 { font-size: 1.5rem; font-weight: 700; color: var(--text-main); margin-bottom: 8px; }
        .subtitle { font-size: 0.95rem; color: var(--text-sub); }

        /* Alert */
        .alert-box { background: #fff7ed; border: 1px solid #fed7aa; color: #9a3412; padding: 16px; border-radius: 8px; margin: 24px auto; max-width: 800px; font-size: 0.9rem; display: flex; gap: 12px; align-items: flex-start; }
        .alert-icon { font-size: 1.2rem; }

        /* Main */
        .container { max-width: 1000px; margin: 0 auto; padding: 20px; }
        .semester-section { margin-bottom: 48px; }
        .semester-title { font-size: 1.2rem; font-weight: 700; border-bottom: 2px solid var(--border); padding-bottom: 8px; margin-bottom: 24px; color: var(--primary); }
        .unit-list { display: flex; flex-direction: column; gap: 16px; }

        /* Unit Item */
        .unit-item {
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 24px;
        }
        
        .unit-header {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 16px;
            padding-bottom: 12px;
            border-bottom: 1px solid #f3f4f6;
        }

        .unit-number {
            background: #f3f4f6;
            color: var(--text-sub);
            padding: 4px 10px;
            border-radius: 4px;
            font-size: 0.85rem;
            font-weight: 700;
        }

        .unit-name {
            font-weight: 700;
            font-size: 1.1rem;
        }

        /* Level Grid */
        .level-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
            gap: 12px;
        }

        .level-card {
            background: #f9fafb;
            border: 1px solid var(--border);
            border-radius: 6px;
            padding: 10px;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }

        .level-label {
            font-size: 0.85rem;
            font-weight: 700;
            color: var(--text-sub);
            text-align: center;
            margin-bottom: 4px;
        }

        .btn-group {
            display: flex;
            gap: 6px;
        }

        .btn {
            flex: 1;
            display: inline-flex;
            justify-content: center;
            align-items: center;
            padding: 6px 4px;
            border: 1px solid var(--border);
            border-radius: 4px;
            text-decoration: none;
            font-size: 0.8rem;
            color: var(--text-main);
            background: #fff;
            transition: all 0.2s;
        }
        .btn:hover { background: #f3f4f6; border-color: #d1d5db; }

        .btn-ans {
            color: var(--ans-btn-text);
            background: var(--ans-btn-bg);
            border-color: var(--ans-btn-border);
        }
        .btn-ans:hover { background: #ffe4e6; }

        /* Footer */
        footer { text-align: center; padding-top: 40px; color: var(--text-sub); font-size: 0.85rem; }

        @media (max-width: 640px) {
            .level-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }
    </style>
</head>

<body>

    <header>
        <div class="header-inner">
            <h1>3年生 算数プリント</h1>
            <p class="subtitle">現場の先生・保護者のための、シンプルで実用的な問題集</p>
        </div>
    </header>

    <div class="container">
        <div class="alert-box">
            <span class="alert-icon">⚠️</span>
            <div>
                <strong>ご利用上の注意</strong><br>
                このプリントは生成AI（Antigravity）を使用して作成されています。細心の注意を払っておりますが、問題文や解答に誤りが含まれている可能性があります。必ず授業や指導の前に内容をご確認の上、ご利用ください。
            </div>
        </div>
"""


html_foot = """
    </div>

    <!-- BBS Section -->
    <div class="container">
        <section class="bbs-section" style="margin-top: 60px; padding: 24px; background: #fff; border-radius: 8px; border: 1px solid #e5e7eb;">
            <h2 style="font-size: 1.2rem; margin-bottom: 16px; border-bottom: 2px solid #e5e7eb; padding-bottom: 8px;">みんなの広場（掲示板）</h2>
            <div class="bbs-content">
                <p style="margin-bottom: 16px; color: #4b5563;">
                    問題集の感想や、誤植の報告などはこちらへお願いします。<br>
                    <small>※現在はコメントの閲覧のみ可能です。書き込みにはGoogleフォームをご利用ください。</small>
                </p>
                
                <!-- Dummy Comments -->
                <div class="comments-list" style="background: #f9fafb; padding: 16px; border-radius: 6px; margin-bottom: 16px;">
                    <div class="comment-item" style="border-bottom: 1px solid #e5e7eb; padding-bottom: 12px; margin-bottom: 12px;">
                        <div class="comment-header" style="display: flex; justify-content: space-between; font-size: 0.85rem; color: #6b7280; margin-bottom: 4px;">
                            <span class="comment-name">3年生担任</span>
                            <span class="comment-date">2026/01/12</span>
                        </div>
                        <div class="comment-body" style="font-size: 0.95rem;">
                            シンプルで使いやすいです！明日の授業で早速使わせていただきます。
                        </div>
                    </div>
                     <div class="comment-item" style="border-bottom: 1px solid #e5e7eb; padding-bottom: 12px; margin-bottom: 12px;">
                        <div class="comment-header" style="display: flex; justify-content: space-between; font-size: 0.85rem; color: #6b7280; margin-bottom: 4px;">
                            <span class="comment-name">保護者</span>
                            <span class="comment-date">2026/01/11</span>
                        </div>
                        <div class="comment-body" style="font-size: 0.95rem;">
                            回答がすぐ横にあるので、子供の丸付けが楽になりました。
                        </div>
                    </div>
                </div>

                <div class="bbs-actions" style="text-align: center;">
                    <a href="#" class="btn" style="padding: 10px 20px; font-weight: bold; background: #2563eb; color: #fff; border: none;">コメントを投稿する（Googleフォーム）</a>
                </div>
            </div>
        </section>
    </div>

    <footer>
        <p>&copy; 2026 神教材製作所</p>
    </footer>

</body>
</html>
"""


print(html_head)

for term in terms:
    print(f'        <section class="semester-section">')
    print(f'            <h2 class="semester-title">{term["name"]}</h2>')
    print(f'            <div class="unit-list">')
    
    for i in term["range"]:
        u_name = unit_names[i]
        u_dir = unit_dirs[i]
        
        print(f'                <div class="unit-item">')
        print(f'                    <div class="unit-header">')
        print(f'                        <span class="unit-number">{i:02d}</span>')
        print(f'                        <span class="unit-name">{u_name}</span>')
        print(f'                    </div>')
        print(f'                    <div class="level-grid">')
        
        for lvl in levels:
            pdf_path_q = f"{u_dir}/PDF/{lvl['file']}.pdf"
            pdf_path_a = f"{u_dir}/PDF/{lvl['ans']}.pdf"
            
            print(f'                        <div class="level-card">')
            print(f'                            <div class="level-label">{lvl["label"]}</div>')
            print(f'                            <div class="btn-group">')
            print(f'                                <a href="{pdf_path_q}" class="btn">問題</a>')
            print(f'                                <a href="{pdf_path_a}" class="btn btn-ans">解答</a>')
            print(f'                            </div>')
            print(f'                        </div>')
            
        print(f'                    </div>') # End level-grid
        print(f'                </div>') # End unit-item
        
    print(f'            </div>')
    print(f'        </section>')

print(html_foot)
