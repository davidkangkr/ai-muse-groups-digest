import json,pathlib,html
root=pathlib.Path(__file__).parent
data=json.loads((root/"data.json").read_text())
css=":root{color-scheme:dark}body{font-family:system-ui,sans-serif;max-width:760px;margin:0 auto;padding:20px;line-height:1.6;color:#f3ead9;background:#171512}h1{font-size:1.5rem}.card{border:1px solid #3d362c;background:#221f1b;border-radius:12px;padding:14px;margin:12px 0}.tag{display:inline-block;background:#3a2f5c;color:#d8ccff;border-radius:999px;padding:2px 10px;font-size:.8rem}input{width:100%;padding:10px;border:1px solid #4a4236;border-radius:8px;box-sizing:border-box;background:#221f1b;color:#f3ead9}a{color:#b9a7ff}"
def page(title,body):
 return f"<!doctype html><html lang=ko><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>{html.escape(title)}</title><style>{css}</style></head><body>{body}</body></html>"
cards=""
for day in data:
 for it in day["items"]:
  label="바로 연결" if it["track"]=="connect" else "낯선 아이디어"
  cards+=f"<div class=card><span class=tag>{label}</span> <b>{html.escape(it['group'])}</b> · {day['date']}<h3><a href='{it['url']}'>{html.escape(it['title'])}</a></h3><p>{html.escape(it['summary'])}</p><p><b>적용·새로움:</b> {html.escape(it['apply'])}</p></div>"
index=page("인공지능·Muse 그룹 매일 추천",f"<h1>인공지능·Muse 그룹 매일 추천</h1><p>페이스북 그룹 30개에서 매일 추린 글 10개. 링크와 한국어 요약만 올립니다. 글 내용은 회원들의 주장일 수 있습니다.</p><input id=q placeholder='검색' oninput=\"document.querySelectorAll('.card').forEach(c=>c.style.display=c.textContent.includes(this.value)?'':'none')\">{cards}")
(root/"index.html").write_text(index)
for day in data:
 body=f"<h1>{day['date']} 추천</h1>"
 for it in day["items"]:
  label="바로 연결" if it["track"]=="connect" else "낯선 아이디어"
  body+=f"<div class=card><span class=tag>{label}</span> <b>{html.escape(it['group'])}</b><h3><a href='{it['url']}'>{html.escape(it['title'])}</a></h3><p>{html.escape(it['summary'])}</p><p><b>적용·새로움:</b> {html.escape(it['apply'])}</p></div>"
 (root/"digests"/f"{day['date']}.html").write_text(page(day["date"],body))
print("built",len(data))
