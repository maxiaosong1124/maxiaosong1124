"""Build the single clickable banner used by the GitHub profile README."""
from html import escape
from PIL import Image
from native_profile import Panel, GREEN, MUTED, PINK, LINE, SITE


def build_entry(data, output, avatar_path):
    assets = output / 'assets/entry'
    assets.mkdir(parents=True, exist_ok=True)
    for width, suffix in [(960, ''), (480, '-mobile')]:
        p = Panel(width)
        p.label('>_ ENGINEERING TERMINAL', GREEN)
        p.rule()
        p.paragraph(data['user']['login'], size=52 if width>600 else 34, bold=True)
        p.paragraph('RL-Kernel Maintainer', size=26 if width>600 else 22, color=PINK)
        p.paragraph('TileLang Active Contributor', size=26 if width>600 else 22, color=PINK)
        if width>600:
            avatar=Image.open(avatar_path).convert('RGB').resize((96,96),Image.Resampling.LANCZOS)
            p.image.paste(avatar,(width-152,102))
            p.draw.rectangle((width-157,97,width-51,203),outline=LINE,width=2)
        p.rule()
        p.paragraph('进入个人主页',size=28,cjk=True,color=GREEN)
        p.paragraph('ENTER MY TERMINAL  ->',size=24 if width>600 else 22,color=MUTED)
        p.save(assets/f'terminal{suffix}.png')
    alt=escape(data['user']['login']+' | RL-Kernel Maintainer & TileLang Active Contributor | 进入个人主页 / Enter My Terminal',quote=True)
    readme=f'''<p align="center">
  <a href="{SITE}">
    <picture>
      <source media="(max-width: 600px)" srcset="assets/entry/terminal-mobile.png">
      <img src="assets/entry/terminal.png" width="960" align="top" alt="{alt}">
    </picture>
  </a>
</p>
'''
    (output/'README.md').write_text(readme,encoding='utf-8')
    print('Generated a single clickable desktop/mobile profile banner.')
