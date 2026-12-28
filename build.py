#!/usr/bin/env python3
"""Builds all pages from content/. Run: python3 build.py"""
import json, html, os, random, re
e = html.escape
F = json.load(open('content/films.json', encoding='utf-8'))
YT = {}
for l in open('content/youtube.txt', encoding='utf-8'):
    if l.strip() and l[0] != '#':
        n, k, u = (x.strip() for x in l.split('|'))
        assert u.startswith(('https://youtu.be/', 'https://www.youtube.com/', 'https://youtube.com/')), l
        YT[n.zfill(2), k] = u
G = {1: ('Alin Li and BRAVE', 'أَلين لي وبرنامج BRAVE'), 2: ('Open source and Linux', 'المصدر المفتوح ولينُكس'), 3: ('AI and the future', 'الذكاء الاصطناعي والمستقبل'),
     4: ('Stay safe', 'ابقَ آمنًا'), 5: ('How things work', 'كيف تعمل الأشياء'), 6: ('Build smart things', 'اصنع أشياء ذكية'), 7: ('Good habits', 'عادات جيدة'),
     9: ('Data and the cloud', 'البيانات والسحابة'), 10: ('Open tools', 'أدوات مفتوحة'), 11: ('Zeros and ones', 'أصفار وآحاد'), 12: ('People who changed computing', 'أشخاص غيّروا عالم الحوسبة')}
SITE = 'https://alinli.com/experiences/'
SIM = {'linux-explorer': ('Practise in the Linux Explorer', 'تدرّب في مستكشف لينُكس', '02 03 14 17 67 97 98 110'),
       'git-simulator': ('Practise in the Git Simulator', 'تدرّب في محاكي Git', '01 08 15 64 70 108 109'),
       'computer-explorer': ('Look inside with the Computer Explorer', 'انظر إلى الداخل في مستكشف الحاسوب', '24 66 73 103 104 105 120')}
W = {'en': dict(dir='ltr', home='Keep learning after the film', sub='Choose a film. Answer one question, try something yourself, and collect a star.', other='العربية', watch='Watch the film', quiz='One question for you',
                yes='Yes, that is right! You have a star.', no='Not quite. Try another one.', t='Your turn', story='Read the story again', all='All films', nxt='Next', course='Learn more at alinli.com',
                foot='No account, no cookies, no advertising. Your stars stay in your browser.', free='Free for learning at home and in class.', title='Alin Li video lessons'),
     'ar': dict(dir='rtl', home='تابع التعلّم بعد الفيلم', sub='اختر فيلمًا، وأجب عن سؤال واحد، وجرّب شيئًا بنفسك، واجمع نجمة.', other='English', watch='شاهد الفيلم', quiz='سؤال واحد لك',
                yes='نعم، هذا صحيح! حصلت على نجمة.', no='ليس تمامًا. جرّب إجابة أخرى.', t='دورك الآن', story='اقرأ القصة مرة أخرى', all='كل الأفلام', nxt='التالي', course='تعلّم المزيد على alinli.com',
                foot='بلا حساب، وبلا ملفات تتبّع، وبلا إعلانات. نجومك تبقى في متصفحك.', free='مجاني للتعلّم في البيت وفي الصف.', title='دروس أفلام أَلين لي')}
def shell(k, title, up, other, body, hero=''):
    w = W[k]; o = 'ar' if k == 'en' else 'en'
    return f'''<!DOCTYPE html>
<html lang="{k}" dir="{w['dir']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<link rel="icon" type="image/svg+xml" href="{up}assets/alin-li-icon.svg"><link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<header><div class="bar"><a href="./"><img src="{up}assets/alin-li-logo-dark.svg" alt="Alin Li"></a><a class="lang" lang="{o}" href="{other}">{w['other']}</a></div>{hero}</header>
<main>{body}</main>
<footer>{w['foot']}<br>{w['free']} &copy; 2026 Alin Li OÜ</footer>
<script src="{up}assets/lesson.js"></script>
</body>
</html>
'''
WIDE = ['32', '33']  # covers that are wider than high
def code(s): return re.sub(r'(rm -r photos|mv \*\.\w+ \w+)', r'<code>\1</code>', e(s))
os.makedirs('ar', exist_ok=True)
has = {f['n'] for f in F if 'ar' in f}
for k, i in (('en', 0), ('ar', 1)):
    w, up, out = W[k], '' if k == 'en' else '../', '' if k == 'en' else 'ar/'
    L = [f for f in F if k in f]
    body = ''
    for g, name in G.items():
        fs = [f for f in L if f['group'] == g]
        body += f'<h2>{name[i]}</h2><div class="grid">' + ''.join(f'<a class="film{" wide" if f["n"] in WIDE else ""}" data-n="{f["n"]}" href="{f["n"]}.html"><img loading="lazy" src="{up}covers/{f["n"]}-{k}.webp" alt=""><span>{e(f[k]["title"])}</span></a>' for f in fs) + '</div>'
    open(out + 'index.html', 'w', encoding='utf-8').write(shell(k, w['title'], up, 'ar/' if k == 'en' else '../', body, f'<div class="hero"><h1>{w["home"]}</h1><p>{w["sub"]}</p></div>'))
    for j, f in enumerate(L):
        n, d = f['n'], f[k]; q, *a = d['quiz']; a = [(x, x == a[0]) for x in a]; random.Random(n).shuffle(a)
        nx = L[(j + 1) % len(L)]
        side = f'<img src="{up}covers/{n}-{k}.webp" alt="">'
        if (n, k) in YT: side += f'<a class="btn" href="{e(YT[n, k])}">{w["watch"]}</a>'
        sims = ''.join(f'<p><a href="{SITE}{s}/index.html">{t[i]}</a></p>' for s, t in SIM.items() if n in t[2].split())
        body = f'''<div class="page"><div class="side">{side}</div><div><h1>{e(d['title'])}</h1>
<section class="box q" data-n="{n}" data-yes="{w['yes']}" data-no="{w['no']}"><h2>{w['quiz']}</h2><p>{code(q)}</p>{''.join(f'<button{" data-ok" if ok else ""}>{e(x)}</button>' for x, ok in a)}<p class="say" aria-live="polite"></p></section>
<section class="box try"><h2>{w['t']}</h2><p>{e(d['story'][-1])}</p>{sims}</section>
<details class="box"><summary>{w['story']}</summary>{''.join(f'<p>{code(x)}</p>' for x in d['story'])}</details>
<div class="next"><a href="./">{w['all']}</a><a href="{nx['n']}.html">{w['nxt']}: {e(nx[k]['title'])}</a></div>
<p><a href="https://alinli.com">{w['course']}</a></p></div></div>'''
        other = ('ar/' if k == 'en' else '../') + (n + '.html' if k == 'ar' or n in has else '')
        open(out + n + '.html', 'w', encoding='utf-8').write(shell(k, d['title'], up, other, body))
print(len(F), 'English pages,', len(has), 'Arabic pages')
