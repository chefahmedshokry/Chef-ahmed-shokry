#!/usr/bin/env python3
"""One-time, additive edits to the two original pages. Lesson and chapter text is not touched
(except one typo in Arabic lesson 08). Safe to run twice."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

def edit(name, pairs):
    p = ROOT / name; s = p.read_text(encoding='utf-8')
    for old, new in pairs:
        if new in s: continue
        assert s.count(old) == 1, (name, old, s.count(old))
        s = s.replace(old, new)
    p.write_text(s, encoding='utf-8')

SAVE = "try{localStorage.setItem('cas-lang',lang)}catch(e){}"
LOAD = "try{if(localStorage.getItem('cas-lang')==='ar')lang='ar'}catch(e){}if(/[?&]lang=(ar|en)/.test(location.search)){lang=RegExp.$1;try{localStorage.setItem('cas-lang',lang)}catch(e){}}"
PRINT = "@media print{.top,.nav,.footer,button,.module-grid,#cards,.searchrow{display:none!important}body{background:#fff}.detail.open{border:0;box-shadow:none}}\n</style>"

edit('index.html', [
 ('</style>', PRINT),
 ('<meta name="viewport" content="width=device-width, initial-scale=1">', '<meta name="viewport" content="width=device-width, initial-scale=1"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">'),
 ('<a href="#library" id="navLibrary">Library</a>', '<a href="#library" id="navLibrary">Library</a><a href="library.html" id="navIndex">Index</a><a href="tools.html" id="navTools">Calculators</a><a href="search.html" id="navSearch">Search</a>'),
 ("$('navContact').textContent=ar?'تواصل':'Contact';", "$('navContact').textContent=ar?'تواصل':'Contact';$('navIndex').textContent=ar?'الفهرس':'Index';$('navTools').textContent=ar?'الحاسبات':'Calculators';$('navSearch').textContent=ar?'البحث':'Search';"),
 # category cards become links
 ("d.cats.map(c=>`<article class=\"tile\"><div class=\"num\">${c[0]}</div><h3>${c[1]}</h3><p>${c[2]}</p></article>`)",
  "d.cats.map((c,i)=>`<a class=\"tile\" style=\"text-decoration:none\" href=\"${['#fundamentals','sauces-emulsions.html','library.html','library.html','library.html','library.html'][i]}\"><div class=\"num\">${c[0]}</div><h3>${c[1]}</h3><p>${c[2]}</p></a>`)"),
 ('<a class="btn primary" href="sauces-emulsions.html">Open the Reference · افتح المرجع</a>', '<a class="btn primary" href="sauces-emulsions.html">Open the Reference · افتح المرجع</a> <a class="btn secondary" href="stocks-broths-consommes.html">Stocks &amp; Consommés · المرق والكونسوميه</a>'),
 ('الجودة culinaria', 'الجودة الطهوية'),
 ("$('langBtn').addEventListener('click',()=>{lang=lang==='en'?'ar':'en';render()});render();",
  "$('langBtn').addEventListener('click',()=>{lang=lang==='en'?'ar':'en';" + SAVE + "render()});" + LOAD + "render();\n"
  "$('search').addEventListener('keydown',e=>{if(e.key==='Enter')location.href='search.html?q='+encodeURIComponent(e.target.value)});\n"
  "$('search').addEventListener('input',e=>{const q=e.target.value.trim().toLowerCase();document.querySelectorAll('.bookcard').forEach(c=>c.hidden=!!q&&!c.textContent.toLowerCase().includes(q))});\n"
  "const deep=()=>{const m=location.hash.match(/^#lesson-([1-8])$/);if(m)openModule(m[1]-1)};addEventListener('hashchange',deep);deep();"),
])
edit('sauces-emulsions.html', [
 ('</style>', PRINT),
 ('<meta name="viewport" content="width=device-width,initial-scale=1">', '<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">'),
 ('<a class="btn" href="./index.html" id="home">Main Library</a>', '<a class="btn" href="./index.html" id="home">Main Library</a> <a class="btn" href="library.html">Index · الفهرس</a> <a class="btn" href="search.html">Search · البحث</a>'),
 ("$('lang').addEventListener('click',()=>{lang=lang==='en'?'ar':'en';render()});",
  "$('lang').addEventListener('click',()=>{lang=lang==='en'?'ar':'en';" + SAVE + "render()});" + LOAD),
 ("$('close').addEventListener('click',()=>$('detail').classList.remove('open'));render();",
  "$('close').addEventListener('click',()=>$('detail').classList.remove('open'));render();\n"
  "const deep=()=>{const m=location.hash.match(/^#chapter-(\\d+)$/);if(m&&chapters[lang][m[1]-1])openChapter(m[1]-1)};addEventListener('hashchange',deep);deep();"),
])
print('integrated')
