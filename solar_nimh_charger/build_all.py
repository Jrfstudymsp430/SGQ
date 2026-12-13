from pathlib import Path

base = Path(r"F:\ltpice\solar_nimh_charger")
orig = (base / "calc_and_schematic.html").read_text(encoding="utf-8")
exib = (base / "exib_schematic.html").read_text(encoding="utf-8")
head, rest = orig.split("<body>", 1)
orig_body = rest.rsplit("</body>", 1)[0]
exib_body = exib.split("<body>", 1)[1].rsplit("</body>", 1)[0]
exib_body = exib_body.replace('<section class="page">', '<section class="page is">')
exib_body = exib_body.replace('<section class="page calc">', '<section class="page calc is">')
extra = """
  .page.is.calc { padding: 28px 40px 16px; }
  .is h1 { font-size: 28px; margin: 0 0 6px; }
  .is h2 { font-size: 20px; margin: 10px 0 4px; }
  .is p { font-size: 16px; line-height: 1.35; margin: 3px 0; }
  .is th, .is td { padding: 4px 8px; font-size: 15px; }
  .is .eq { font-size: 15px; padding: 3px 10px; margin: 3px 0; }
  .is .title { font-size: 26px; }
  .is .sub { font-size: 16px; }
  .is .lab { font-size: 16px; }
  .is .val { font-size: 16px; }
  .is .net { font-size: 16px; }
  .is .pin { font-size: 15px; }
  .is .note { font-size: 15px; }
  .is .box { stroke-width: 2.2; }
"""
head = head.replace("</style>", extra + "</style>")
head = head.replace(
    "<title>三节镍氢太阳能充电 电阻计算与原理图</title>",
    "<title>三节镍氢充电 电阻计算、原理图与本安设计</title>",
)
html = head + "<body>\n" + orig_body + "\n" + exib_body + "\n</body>\n</html>\n"
(base / "all_in_one.html").write_text(html, encoding="utf-8")
print("sections", html.count("<section"))
