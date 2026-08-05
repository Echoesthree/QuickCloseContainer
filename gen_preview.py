from PIL import Image, ImageDraw, ImageFont
import os

# 浅色背景
img = Image.new('RGB', (256, 256), (242, 238, 230))
draw = ImageDraw.Draw(img)

font_paths = [
    'C:/Windows/Fonts/msyh.ttc',
    'C:/Windows/Fonts/simhei.ttf',
    'C:/Windows/Fonts/arial.ttf',
    'C:/Windows/Fonts/arialbd.ttf',
]

title_font = None
sub_font = None
key_font = None
for p in font_paths:
    if os.path.exists(p):
        try:
            title_font = ImageFont.truetype(p, 24)
            sub_font = ImageFont.truetype(p, 14)
            key_font = ImageFont.truetype(p, 18)
            break
        except:
            pass

if title_font is None:
    title_font = ImageFont.load_default()
    sub_font = ImageFont.load_default()
    key_font = ImageFont.load_default()

# WASD 键帽（深蓝灰，浅色背景上更清晰）
keys = [('W', 88, 74), ('A', 52, 106), ('S', 88, 106), ('D', 124, 106)]
for label, kx, ky in keys:
    draw.rounded_rectangle([kx, ky, kx+32, ky+32], radius=6, fill=(52, 60, 72), outline=(90, 100, 115), width=2)
    bbox = draw.textbbox((0, 0), label, font=key_font)
    tx = kx + (32 - (bbox[2] - bbox[0])) // 2
    ty = ky + (32 - (bbox[3] - bbox[1])) // 2 - 2
    draw.text((tx, ty), label, fill=(245, 248, 250), font=key_font)

# 中文标题
cn_text = "丝滑关容器"
bbox = draw.textbbox((0, 0), cn_text, font=title_font)
x = (256 - (bbox[2] - bbox[0])) // 2
draw.text((x, 168), cn_text, fill=(60, 66, 78), font=title_font)

# 英文副标题
en_text = "WASD Quick Close"
bbox = draw.textbbox((0, 0), en_text, font=sub_font)
x = (256 - (bbox[2] - bbox[0])) // 2
draw.text((x, 206), en_text, fill=(130, 138, 148), font=sub_font)

# 保存
out = 'C:/Users/xyx/.openclaw/workspace/QuickCloseContainer/ReleaseExample/preview.png'
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, 'PNG')
print(f"OK: {out} ({img.size})")

game = 'C:/Program Files (x86)/Steam/steamapps/common/Escape from Duckov/Duckov_Data/Mods/QuickCloseContainer/preview.png'
os.makedirs(os.path.dirname(game), exist_ok=True)
img.save(game, 'PNG')
print(f"OK: {game} ({img.size})")
