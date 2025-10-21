#!/usr/bin/env python3
# app.py
"""تطبيق الأمن السيبراني (CyberSec Info)
تم التطوير بواسطة: ALAA_ALBDOR
السنة: 2025
الترخيص: MIT License
"""

import os, sys, textwrap, markdown, threading
from http.server import HTTPServer, SimpleHTTPRequestHandler

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(BASE_DIR, "content")
AUTHOR = "ALAA_ALBDOR"
YEAR = "2025"

def list_articles():
    files = [f for f in os.listdir(CONTENT_DIR) if f.endswith(".md")]
    return sorted(files)

def read_article(name):
    path = os.path.join(CONTENT_DIR, name)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def show_menu():
    print("="*50)
    print(f"📘 تطبيق الأمن السيبراني – بواسطة {AUTHOR} ({YEAR})")
    print("="*50)
    print("1) عرض المقالات")
    print("2) قراءة مقالة")
    print("3) بحث عن كلمة")
    print("4) تصدير مقالة إلى HTML")
    print("5) عرض الحقوق (LICENSE)")
    print("0) خروج")
    print("-"*50)

def choose_article():
    arts = list_articles()
    if not arts:
        print("⚠️ لا توجد مقالات بعد!")
        return None
    for i, a in enumerate(arts, 1):
        print(f"{i}) {a}")
    try:
        c = int(input("اختر رقم المقالة: "))
        return arts[c-1]
    except:
        print("اختيار غير صالح.")
        return None

def do_read():
    name = choose_article()
    if not name: return
    print("\n" + "="*20)
    print(read_article(name))
    print("="*20 + "\n")

def do_search():
    q = input("أدخل كلمة البحث: ").strip().lower()
    if not q: return
    results = [f for f in list_articles() if q in read_article(f).lower()]
    if results:
        print("✅ نتائج:")
        for r in results: print(" -", r)
    else:
        print("🚫 لا توجد نتائج.")

def export_html():
    name = choose_article()
    if not name: return
    html = markdown.markdown(read_article(name))
    out = name.replace(".md", ".html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(f"<html><meta charset= utf-8 ><body>{html}</body></html>")
    print(f"تم حفظ الملف: {out}")

def show_license():
    try:
        with open("LICENSE", "r", encoding="utf-8") as f:
            print("\n" + f.read())
    except FileNotFoundError:
        print("⚠️ ملف LICENSE غير موجود.")

def main():
    while True:
        show_menu()
        c = input("اختيارك: ").strip()
        if c == "1": print("\n".join(list_articles()) or "لا توجد مقالات.")
        elif c == "2": do_read()
        elif c == "3": do_search()
        elif c == "4": export_html()
        elif c == "5": show_license()
        elif c == "0": sys.exit(0)
        else: print("اختيار غير معروف.")

if __name__ == "__main__":
    main()
