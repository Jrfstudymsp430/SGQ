from pathlib import Path

root = Path(r"F:\ltpice\solar_nimh_charger")
calc = (root / "calc_pages.html").read_text(encoding="utf-8")
sch = (root / "schematic_print.html").read_text(encoding="utf-8")
start = sch.index('<section class="page">')
end = sch.index("</body>")
sections = sch[start:end]
html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<title>三节镍氢太阳能充电 电阻计算与原理图</title>
<style>
  @page { size: A3 landscape; margin: 8mm; }
  html, body { margin: 0; padding: 0; background: #fff; color: #111; }
  .page { width: 1580px; height: 1080px; page-break-after: always; position: relative; box-sizing: border-box; overflow: hidden; }
  .page:last-child { page-break-after: auto; }
  .calc { padding: 36px 48px 24px; font-family: "Microsoft YaHei", "Segoe UI", sans-serif; }
  h1 { font-size: 32px; margin: 0 0 12px; }
  h2 { font-size: 24px; margin: 16px 0 6px; }
  p { font-size: 18px; line-height: 1.4; margin: 4px 0; }
  .lead { font-size: 18px; margin-bottom: 12px; }
  table { width: 100%; border-collapse: collapse; margin-top: 6px; }
  th, td { border: 1.5px solid #222; padding: 7px 10px; font-size: 18px; text-align: left; }
  th { background: #e8eef3; }
  .eq { font-family: Consolas, "Courier New", monospace; font-size: 18px; background: #f3f6f8; padding: 6px 12px; margin: 6px 0; }
  svg { width: 1580px; height: 1080px; display: block; }
  text { font-family: "Microsoft YaHei", "Segoe UI", sans-serif; fill: #111; }
  .title { font-size: 32px; font-weight: 700; }
  .sub { font-size: 18px; }
  .lab { font-size: 18px; }
  .val { font-size: 17px; font-weight: 700; }
  .net { font-size: 18px; font-weight: 700; fill: #0a3d6b; }
  .pin { font-size: 16px; }
  .note { font-size: 16px; }
  .w { stroke: #111; stroke-width: 2.2; fill: none; }
  .box { stroke: #111; stroke-width: 2.4; fill: #f3f6f8; }
</style>
</head>
<body>
""" + calc + sections + "</body></html>\n"
out = root / "calc_and_schematic.html"
out.write_text(html, encoding="utf-8")
print(out.stat().st_size)
