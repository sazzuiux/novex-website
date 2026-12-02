#!/usr/bin/env python3
"""Builds the Novex Engineering static site.

Run from the repository root:  python3 tools/build.py
It writes index.html, about.html, services.html, projects.html,
project-gazipur-industrial-complex.html and contact.html.
Shared parts (head, navbar, footer, CTA, icons) live here so every page stays consistent.
"""
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = 'assets/img/'
SITE = 'https://novexengg.com'
PHONE1, PHONE1_TEL = '+880 1727-333449', '+8801727333449'
PHONE2, PHONE2_TEL = '+880 1727-813619', '+8801727813619'
EMAIL = 'info@novexengg.com'

# ---------------------------------------------------------------- icons
# Stroke icons (24px grid, Lucide-style) used across the site.
P = {
    'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    'left': '<path d="M19 12H5"/><path d="m12 19-7-7 7-7"/>',
    'arrowUR': '<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
    'check': '<path d="M20 6 9 17l-5-5"/>',
    'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    'mail': '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    'cal': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h10"/>',
    'close': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    'plus': '<path d="M5 12h14"/><path d="M12 5v14"/>',
    'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    'eye': '<path d="M2.06 12.35a1 1 0 0 1 0-.7 10.75 10.75 0 0 1 19.88 0 1 1 0 0 1 0 .7 10.75 10.75 0 0 1-19.88 0"/><circle cx="12" cy="12" r="3"/>',
    'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    'award': '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
    'handshake': '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
    'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    'hardhat': '<path d="M2 18a1 1 0 0 0 1 1h18a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1H3a1 1 0 0 0-1 1v2z"/><path d="M10 10V5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v5"/><path d="M4 15v-3a6 6 0 0 1 6-6"/><path d="M14 6a6 6 0 0 1 6 6v3"/>',
    'building': '<rect width="16" height="20" x="4" y="2" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
    'quote': '<path d="M3 21c3 0 7-1 7-8V5c0-1.25-.756-2.017-2-2H4c-1.25 0-2 .75-2 1.972V11c0 1.25.75 2 2 2 1 0 1 0 1 1v1c0 1-1 2-2 2s-1 .008-1 1.031V20c0 1 0 1 1 1z"/><path d="M15 21c3 0 7-1 7-8V5c0-1.25-.757-2.017-2-2h-4c-1.25 0-2 .75-2 1.972V11c0 1.25.75 2 2 2h.75c0 2.25.25 4-2.75 4v3c0 1 0 1 1 1z"/>',
}
FB = '<path fill="currentColor" stroke="none" d="M14 8h3V4h-3c-2.8 0-4 1.8-4 4.3V10H8v4h2v8h4v-8h3l1-4h-4V8.6c0-.4.3-.6.6-.6Z"/>'
YT = '<path fill="currentColor" stroke="none" d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8ZM10 15V9l5.2 3L10 15Z"/>'
WA = '<path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.2 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .3-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .6l-.4.6-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.2 1.4 2.5 1.6.3.1.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l1.9.9c.3.1.5.2.5.3.1.2.1.6-.1 1.2Z"/>'


def icon(name, size=20, sw=2, extra=''):
    body = {'fb': FB, 'yt': YT, 'wa': WA}.get(name) or P[name]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{body}</svg>')


# Pillar icons and isometric service icons exported from Figma
PILLAR = {
    'who': '<svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="#0E3559" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17.3333 22.75V20.5833C17.3333 19.4341 16.8768 18.3319 16.0641 17.5192C15.2515 16.7065 14.1493 16.25 13 16.25H6.49999C5.35072 16.25 4.24852 16.7065 3.43586 17.5192C2.6232 18.3319 2.16666 19.4341 2.16666 20.5833V22.75"/><path d="M14.0833 7.58333C14.0833 9.97657 12.1432 11.9167 9.74999 11.9167C7.35676 11.9167 5.41666 9.97657 5.41666 7.58333C5.41666 5.1901 7.35676 3.25 9.74999 3.25C12.1432 3.25 14.0833 5.1901 14.0833 7.58333Z"/><path d="M23.8333 22.75V20.5834C23.8326 19.6232 23.5131 18.6905 22.9248 17.9317C22.3366 17.1729 21.513 16.6309 20.5833 16.3909"/><path d="M17.3333 3.39087C18.2655 3.62953 19.0916 4.17163 19.6816 4.93171C20.2716 5.69178 20.5918 6.6266 20.5918 7.58879C20.5918 8.55097 20.2716 9.48579 19.6816 10.2459C19.0916 11.0059 18.2655 11.548 17.3333 11.7867"/></svg>',
    'what': '<svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="#0E3559" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.16666 19.5C2.16666 19.7873 2.28079 20.0629 2.48396 20.266C2.68712 20.4692 2.96267 20.5833 3.24999 20.5833H22.75C23.0373 20.5833 23.3129 20.4692 23.516 20.266C23.7192 20.0629 23.8333 19.7873 23.8333 19.5V17.3333C23.8333 17.046 23.7192 16.7705 23.516 16.5673C23.3129 16.3641 23.0373 16.25 22.75 16.25H3.24999C2.96267 16.25 2.68712 16.3641 2.48396 16.5673C2.28079 16.7705 2.16666 17.046 2.16666 17.3333V19.5Z"/><path d="M10.8333 10.8334V5.41671C10.8333 5.12939 10.9475 4.85384 11.1506 4.65068C11.3538 4.44751 11.6294 4.33337 11.9167 4.33337H14.0833C14.3707 4.33337 14.6462 4.44751 14.8494 4.65068C15.0525 4.85384 15.1667 5.12939 15.1667 5.41671V10.8334"/><path d="M4.33334 16.25V13C4.33334 11.2761 5.01816 9.62279 6.23715 8.40381C7.45614 7.18482 9.10944 6.5 10.8333 6.5"/><path d="M15.1667 6.5C16.8906 6.5 18.5439 7.18482 19.7629 8.40381C20.9818 9.62279 21.6667 11.2761 21.6667 13V16.25"/></svg>',
    'how': '<svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="#0E3559" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21.6667 14.0833C21.6667 19.5 17.875 22.2083 13.3683 23.7791C13.1324 23.8591 12.876 23.8553 12.6425 23.7683C8.12501 22.2083 4.33334 19.5 4.33334 14.0833V6.49996C4.33334 6.21264 4.44748 5.93709 4.65064 5.73393C4.85381 5.53076 5.12936 5.41662 5.41668 5.41662C7.58334 5.41662 10.2917 4.11662 12.1767 2.46996C12.4062 2.27387 12.6981 2.16614 13 2.16614C13.3019 2.16614 13.5938 2.27387 13.8233 2.46996C15.7192 4.12746 18.4167 5.41662 20.5833 5.41662C20.8707 5.41662 21.1462 5.53076 21.3494 5.73393C21.5525 5.93709 21.6667 6.21264 21.6667 6.49996V14.0833Z"/><path d="M9.75 13L11.9167 15.1667L16.25 10.8334"/></svg>',
}
ISO = [
    '<svg class="scat__iso" viewBox="0 0 104 104" fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M52 84.5L13 65V58.5L52 39L91 58.5V65L52 84.5ZM91 58.5L52 78M52 78L13 58.5M52 78V84.5" stroke="#0E3559" style="--c:#0E3559"/><path d="M26 58.5L52 45.5M39 65L65 52" stroke="#0E3559" style="--c:#0E3559"/><path d="M34.6667 55.25L60.6667 42.25V59.5833L34.6667 55.25Z" stroke="#FF8559" style="--c:#FF8559"/><path d="M47.6667 69.3332L78 54.1665L82.3333 56.3332L52 71.4998L47.6667 69.3332Z" stroke="#FF8559" style="--c:#FF8559"/><path d="M56.3333 67.1665L57.4167 69.3332M62.8333 63.9165L63.9167 66.0832M69.3333 60.6665L70.4167 62.8332" stroke="#FF8559" style="--c:#FF8559"/></svg>',
    '<svg class="scat__iso" viewBox="0 0 104 104" fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M49.8333 96.4167L13 78V73.6667L49.8333 55.25L86.6667 73.6667V78L49.8333 96.4167ZM86.6667 73.6667L49.8333 92.0833M49.8333 92.0833L13 73.6667M49.8333 92.0833V96.4167" stroke="white" style="--c:white"/><path d="M45.5 79.625L29.25 71.5V32.5L45.5 24.375L61.75 32.5V71.5L45.5 79.625ZM61.75 32.5L45.5 40.625M45.5 40.625L29.25 32.5M45.5 40.625V79.625" stroke="white" style="--c:white"/><path d="M29.25 43.3335L45.5 51.4585M29.25 54.1668L45.5 62.2918M29.25 65.0002L45.5 73.1252M50.9167 49.2918V56.3335M56.3333 46.5835V53.6252" stroke="white" style="--c:white"/><path d="M78 75.8333V23.8333L69.3333 28.1667M65 19.5L93.1667 33.5833M88.8333 31.4167V43.3333" stroke="#FF8559" style="--c:#FF8559"/></svg>',
    '<svg class="scat__iso" viewBox="0 0 104 104" fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M52 94.2502L15.1667 75.8335V71.5002L52 53.0835L88.8334 71.5002V75.8335L52 94.2502ZM88.8334 71.5002L52 89.9168M52 89.9168L15.1667 71.5002M52 89.9168V94.2502" stroke="#071E34" style="--c:#071E34"/><path d="M34.6667 74.7498L28.1667 71.4998V60.6665L34.6667 57.4165L41.1667 60.6665V71.4998L34.6667 74.7498ZM41.1667 60.6665L34.6667 63.9165M34.6667 63.9165L28.1667 60.6665M34.6667 63.9165V74.7498" stroke="#071E34" style="--c:#071E34"/><path d="M52 74.7498L45.5 71.4998V47.6665L52 44.4165L58.5 47.6665V71.4998L52 74.7498ZM58.5 47.6665L52 50.9165M52 50.9165L45.5 47.6665M52 50.9165V74.7498" stroke="#071E34" style="--c:#071E34"/><path d="M69.3333 74.7498L62.8333 71.4998V34.6665L69.3333 31.4165L75.8333 34.6665V71.4998L69.3333 74.7498ZM75.8333 34.6665L69.3333 37.9165M69.3333 37.9165L62.8333 34.6665M69.3333 37.9165V74.7498" stroke="white" style="--c:white"/><path d="M66.0834 19.4998L70.4167 23.8332L76.9167 16.2498M60.6667 19.4998C60.6667 22.373 61.8081 25.1285 63.8397 27.1602C65.8713 29.1918 68.6268 30.3332 71.5 30.3332C74.3732 30.3332 77.1287 29.1918 79.1603 27.1602C81.192 25.1285 82.3334 22.373 82.3334 19.4998C82.3334 16.6267 81.192 13.8712 79.1603 11.8395C77.1287 9.80787 74.3732 8.6665 71.5 8.6665C68.6268 8.6665 65.8713 9.80787 63.8397 11.8395C61.8081 13.8712 60.6667 16.6267 60.6667 19.4998Z" stroke="white" style="--c:white"/></svg>',
]


def img(name, alt, cls='', eager=False, w=None, h=None):
    size = f' width="{w}" height="{h}"' if w and h else ''
    load = '' if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img src="{IMG}{name}" alt="{escape(alt)}"{c}{size}{load}>'


def btn(label, href, style='navy', extra_cls='', icon_name='arrow'):
    return (f'<a class="btn btn--{style} {extra_cls}" href="{href}">{escape(label)}'
            f'<span class="btn__icon">{icon(icon_name, 18)}</span></a>')


def video_exists(name):
    return os.path.exists(os.path.join(ROOT, 'assets', 'video', name))



# ---------------------------------------------------------------- animated logo, preloader, dropdown, map
import re as _re
from urllib.parse import quote as _q
MAPQ = _q('Plot-140, Road-07, Polash Housing Ltd, Dakhsin Panishail, Kashimpur, Gazipur, Bangladesh')
_LOGO = open(os.path.join(ROOT, 'assets', 'svg', 'logo-white.svg'), encoding='utf-8').read()
_PATHS = _re.findall(r'<path d="([^"]+)"', _LOGO)
BARS = ['M0 37.44V13.52L8.32 7.28V37.44H0Z', 'M10.92 0H20.28L28.6 37.44H19.24L10.92 0Z', 'M31.2 3.12H39.52V37.44H31.2V3.12Z']


def logo_svg(cls, label=''):
    """Inline logo with each part addressable for animation."""
    bars = ''.join(f'<path class="lg-bar lg-bar--{i+1}" d="{d}" fill="#FF8559"/>' for i, d in enumerate(BARS))
    aria = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="0 0 125 38" fill="none" xmlns="http://www.w3.org/2000/svg"{aria}>{bars}'
            f'<g class="lg-word"><path d="{_PATHS[1]}" fill="#fff"/></g>'
            f'<g class="lg-sub"><path d="{_PATHS[2]}" fill="#fff" fill-opacity=".85"/></g></svg>')


def preloader():
    return ('<div class="preloader" aria-hidden="true"><div class="preloader__inner">'
            + logo_svg('preloader__logo')
            + '<span class="preloader__bar"><span></span></span></div></div>\n'
            + "<script>try{if(sessionStorage.getItem('nx-seen')){document.documentElement.classList.add('no-preload')}"
              "else{sessionStorage.setItem('nx-seen','1')}}catch(e){}</script>\n")


def select_field():
    opts = ['Engineering & Design', 'Construction & Civil Works', 'Project Management', 'Site Support', 'Technical Consultancy', 'Equipment Rental']
    li = ''.join(f'<li class="select__opt" role="option" aria-selected="false" data-value="{escape(o)}" tabindex="-1"><span>{escape(o)}</span>{icon("check", 16, 2.4)}</li>' for o in opts)
    chev = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
    return ('<div class="select" data-select><input type="hidden" name="type" value="">'
            '<button class="select__btn" type="button" aria-haspopup="listbox" aria-expanded="false" aria-labelledby="f-type-label f-type-value">'
            f'<span id="f-type-value" class="select__value is-placeholder">Select a service</span><span class="select__chev">{chev}</span></button>'
            f'<ul class="select__list" role="listbox" aria-labelledby="f-type-label">{li}</ul></div>')



def logo_group(dup=False):
    logos = [('akij', 'Akij Venture', 81, 36), ('citygroup', 'Citygroup', 139, 36), ('walton', 'Walton', 200, 24),
             ('navana', 'Navana', 122, 28), ('bashundhara', 'Bashundhara Group', 167, 28)]
    items = ''.join(f'<img src="{IMG}logo-{k}.png" alt="{"" if dup else n}" width="{w}" height="{h}" loading="lazy">' for k, n, w, h in logos)
    return f'<div class="marquee__group"{" aria-hidden=\"true\"" if dup else ""}>{items}</div>'


# ---------------------------------------------------------------- data
PROJECTS = [
    # slug, title, category, filter key, year, location, image, short description
    dict(title='Gazipur Industrial Complex', cat='Industrial', key='industrial', year='2025', loc='Kashimpur, Gazipur',
         img='p-gazipur.jpg', href='project-gazipur-industrial-complex.html',
         desc='Pre-engineered steel factory with RCC foundations, drainage and full site development — delivered on schedule.'),
    dict(title='Uttara Corporate Tower', cat='Commercial', key='commercial', year='2024', loc='Uttara, Dhaka',
         img='p-uttara.jpg', href=None, desc=''),
    dict(title='Purbachal Green Residency', cat='Residential', key='residential', year='2024', loc='Purbachal, Dhaka',
         img='p-purbachal.jpg', href=None, desc=''),
    dict(title='Savar Logistics Warehouse', cat='Warehouse', key='industrial', year='2023', loc='Savar, Dhaka',
         img='p-savar.jpg', href=None, desc=''),
    dict(title='Keraniganj Road Paving', cat='Civil works', key='civil', year='2023', loc='Keraniganj, Dhaka',
         img='p-keraniganj.jpg', href=None, desc=''),
    dict(title='Tongi Flyover Approach Works', cat='Infrastructure', key='infrastructure', year='2022', loc='Tongi, Gazipur',
         img='p-tongi.jpg', href=None, desc=''),
]
P_BY = {p['title']: p for p in PROJECTS}

NAV = [('Home', 'index.html'), ('About', 'about.html'), ('Services', 'services.html'),
       ('Projects', 'projects.html'), ('Contact', 'contact.html')]


# ---------------------------------------------------------------- shared parts
import hashlib as _h
def _ver(f):
    return _h.md5(open(os.path.join(ROOT, f), 'rb').read()).hexdigest()[:8]


def head(title, desc, path):
    url = SITE + '/' + ('' if path == 'index.html' else path)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{IMG}og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Novex Engineering LTD logo">
<meta property="og:site_name" content="Novex Engineering LTD">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{SITE}/{IMG}og-image.jpg">
<meta name="theme-color" content="#071e34">
<link rel="icon" href="assets/svg/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={_ver('assets/css/style.css')}">
</head>
'''


def navbar(active, light=False):
    links = ''.join(
        f'<a class="nav__link{" is-active" if n == active else ""}" href="{h}"'
        f'{" aria-current=\"page\"" if n == active else ""}>{n}</a>' for n, h in NAV)
    mlinks = ''.join(f'<a href="{h}"{" class=\"is-active\"" if n == active else ""}>{n}</a>' for n, h in NAV)
    return f'''<header class="nav-wrap{' is-light' if light else ''}">
  <nav class="nav" aria-label="Main">
    <a class="nav__logo" href="index.html" aria-label="Novex Engineering home">
      <img class="logo-white" src="assets/svg/logo-white.svg" alt="" width="125" height="38">
      <img class="logo-navy" src="assets/svg/logo-navy.svg" alt="" width="125" height="38">
    </a>
    <div class="nav__links">{links}</div>
    {btn("Let's Talk", 'contact.html', 'coral', 'nav__cta')}
    <button class="nav__menu-btn" type="button" aria-label="Open menu" data-menu-open>{icon('menu', 20)}</button>
  </nav>
</header>
<div class="mobile-menu" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="mobile-menu__top">
    <img src="assets/svg/logo-white.svg" alt="Novex Engineering" width="125" height="38">
    <button class="mobile-menu__close" type="button" aria-label="Close menu" data-menu-close>{icon('close', 20)}</button>
  </div>
  <nav class="mobile-menu__links" aria-label="Mobile">{mlinks}</nav>
  <div class="mobile-menu__foot">
    <a class="t-h5" href="tel:{PHONE1_TEL}">{PHONE1}</a>
    {btn("Let's Talk", 'contact.html', 'coral', 'btn--block')}
  </div>
</div>
'''


def eyebrow(text, light=False, pill=False):
    cls = 'eyebrow t-over' + (' eyebrow--light' if light else '') + (' eyebrow--pill' if pill else '')
    return f'<span class="{cls}">{escape(text)}</span>'


def typing(text, words=None):
    w = '|'.join([text] + (words or []))
    return (f'<span class="typing"><span class="typing__text" data-typing data-text="{escape(text)}" data-words="{escape(w)}">{escape(text)}</span>'
            f'<span class="typing__caret" aria-hidden="true"></span></span>')


def call_block(light_icon=False, num_cls='t-h4'):
    return f'''<a class="call" href="tel:{PHONE1_TEL}">
        <span class="call__icon">{icon('phone', 22, 1.75)}</span>
        <span><span class="call__label t-over" style="display:block">Call now</span><span class="{num_cls}" style="display:block">{PHONE1}</span></span>
      </a>'''


def page_hero(title, lead, crumb, image, video=None):
    media = img(image, '', 'hero__bg', eager=True)
    if video and video_exists(video):
        media = (f'<video class="hero__bg" data-bg autoplay muted loop playsinline preload="metadata" '
                 f'poster="{IMG}{image}"><source src="assets/video/{video}" type="video/mp4"></video>')
    return f'''<section class="hero page-hero">
  <div class="hero__card">
    {media}
    <div class="hero__overlay"></div>
    <div class="hero__copy">
      <nav class="breadcrumb t-label-s" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{escape(crumb)}</span></nav>
      <h1 class="t-display">{escape(title)}</h1>
      <p class="hero__lead t-body-l">{escape(lead)}</p>
    </div>
  </div>
</section>
'''


def track_record():
    bg = img('steel.jpg', '', 'track__bg')
    if video_exists('track.mp4'):
        bg = (f'<video class="track__bg" data-bg autoplay muted loop playsinline preload="none" poster="{IMG}track-poster.jpg">'
              f'<source src="assets/video/track.mp4" type="video/mp4"></video>')
    stats = [('15', 'Projects completed'), ('25+', 'Years of experience'), ('20', 'Engineers & specialists'), ('05', 'Satisfied clients')]
    st = ''.join(f'<div class="stat"><div class="t-display" data-count="{n}">{n}</div><div class="t-over">{l}</div></div>' for n, l in stats)
    return f'''<section class="track" aria-label="Track record">
  <div class="track__card">
    {bg}
    <div class="track__top">
      <div class="reveal">
        {eyebrow('Our track record', light=True)}
        <h2 class="t-h2">Engineering that stands<br>the test of time.</h2>
      </div>
      <div class="track__aside reveal">
        <p class="t-body-m">Licensed engineers, disciplined site execution and transparent communication — from first survey to final handover.</p>
        {btn('Get a Quote', 'contact.html', 'coral')}
      </div>
    </div>
    <div class="stats">{st}</div>
  </div>
</section>
'''


def cta():
    return f'''<section class="container" aria-label="Start a project">
  <div class="cta">
    <div class="cta__copy reveal">
      {eyebrow("Let's build together", light=True)}
      <h2 class="t-h1">Ready to start your<br>{typing('next project?', ['new factory?', 'next building?'])}</h2>
      <p class="t-body-l">Talk to our engineers about scope, budget and timeline — we respond within one business day.</p>
      <div class="cta__actions">
        {btn('Get a Quote', 'contact.html', 'coral')}
        {call_block(num_cls='t-h5')}
      </div>
    </div>
    <div class="cta__media" aria-hidden="true">
      {img('building-cta.webp', '', 'cta__building')}
      <div class="cta__circle"></div>
      {img('founders.webp', '', 'cta__founders')}
    </div>
  </div>
</section>
'''


def estimate():
    return f'''<section class="container" aria-label="Get an estimate">
  <div class="estimate">
    <span class="ring ring--1"></span><span class="ring ring--2"></span><span class="ring ring--3"></span>
    {img('building-estimate.webp', '', 'estimate__img')}
    <div class="estimate__copy reveal">
      {eyebrow('Need an estimate?', light=True)}
      <h2 class="t-h2">Let's call us to get<br>an {typing('estimation.', ['honest quote.', 'expert opinion.'])}</h2>
      <p class="t-body-m">Tell us your scope and location — an engineer replies within one business day.</p>
    </div>
    <div class="estimate__call">
      <span class="estimate__phone">{icon('phone', 30, 1.75)}</span>
      <span class="t-over">Call us now</span>
      <a class="t-h4" href="tel:{PHONE1_TEL}">{PHONE1}</a>
      <a class="t-h4" href="tel:{PHONE2_TEL}">{PHONE2}</a>
    </div>
  </div>
</section>
'''


def footer():
    company = [('About Us', 'about.html'), ('Services', 'services.html'), ('Projects', 'projects.html'),
               ('Equipment Rental', 'services.html'), ('Contact', 'contact.html')]
    services = [('Engineering Services', 'services.html#engineering'), ('Construction & Civil Works', 'services.html#construction'),
                ('Project Management', 'services.html#management'), ('Equipment Rental', 'contact.html'),
                ('Technical Consultancy', 'services.html#consultancy')]
    li = lambda items: ''.join(f'<li><a class="t-label-m" href="{h}">{escape(t)}</a></li>' for t, h in items)
    return f'''<footer class="footer">
  <div class="container">
    <div class="footer__cols">
      <div class="footer__brand">
        <img src="assets/svg/logo-white.svg" alt="Novex Engineering" width="166" height="50">
        <p class="t-body-m">Building Solutions. Engineering Excellence. Engineering services, construction &amp; civil works, project management and equipment rental.</p>
        <div class="socials">
          <a href="https://www.facebook.com/" aria-label="Facebook" target="_blank" rel="noopener">{icon('fb', 18)}</a>
          <a href="https://www.youtube.com/" aria-label="YouTube" target="_blank" rel="noopener">{icon('yt', 18)}</a>
          <a href="https://wa.me/{PHONE1_TEL[1:]}" aria-label="WhatsApp" target="_blank" rel="noopener">{icon('wa', 18)}</a>
        </div>
      </div>
      <div class="footer__col"><h4 class="t-label-s">COMPANY</h4><ul>{li(company)}</ul></div>
      <div class="footer__col"><h4 class="t-label-s">SERVICES</h4><ul>{li(services)}</ul></div>
      <div class="footer__col footer__contact"><h4 class="t-label-s">CONTACT</h4>
        <ul class="t-body-s">
          <li>{icon('pin', 18, 1.75)}<span>Corporate Office: Plot-140, Road-07, Polash Housing Ltd, Dakhsin Panishail, Kashimpur, Gazipur</span></li>
          <li>{icon('pin', 18, 1.75)}<span>Warehouse / Workshop: 295/J, Rayer Bazar, Hazaribagh, Dhaka 1209</span></li>
          <li>{icon('phone', 18, 1.75)}<span><a href="tel:{PHONE1_TEL}">{PHONE1}</a> · <a href="tel:{PHONE2_TEL}">+880 1727 813 619</a></span></li>
          <li>{icon('mail', 18, 1.75)}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{icon('globe', 18, 1.75)}<a href="{SITE}">www.novexengg.com</a></li>
        </ul>
      </div>
    </div>
    <div class="footer__big" data-draw>{logo_svg("footer__biglogo")}</div>
    <div class="footer__bottom t-body-s">
      <span>© 2026 Novex Engineering. All rights reserved.</span>
      <nav aria-label="Legal"><a href="#">Privacy Policy</a><a href="#">Terms &amp; Conditions</a></nav>
    </div>
  </div>
</footer>
<script src="assets/js/main.js?v={_ver('assets/js/main.js')}" defer></script>
</body>
</html>
'''


def pcard(p, featured=False, extra_tags=False, active=False):
    tags = f'<span class="tag">{p["cat"]}</span>'
    if extra_tags:
        tags += f'<span class="tag tag--extra">Completed {p["year"]}</span><span class="tag tag--extra">{escape(p["loc"])}</span>'
    else:
        tags += f'<span class="tag">{p["year"]}</span>'
    desc = f'<p class="pcard__desc t-body-m">{escape(p["desc"])}</p>' if p['desc'] else ''
    loc = p['loc'] if not featured else p['loc'] + ' · ' + p['year']
    tag, href = ('a', f' href="{p["href"]}"') if p['href'] else ('div', '')
    return f'''<{tag} class="pcard{' is-active' if active else ''}"{href} data-cat="{p['key']}">
      {img(p['img'], p['title'] + ' — ' + p['loc'], 'pcard__img')}
      <div class="pcard__tags">{tags}</div>
      <span class="pcard__go">{icon('arrowUR', 18)}</span>
      <div class="pcard__info">
        <h3 class="pcard__title t-h5">{escape(p['title'])}</h3>
        <div class="pcard__loc t-body-s">{icon('pin', 16, 1.75)}{escape(loc)}</div>
        {desc}
      </div>
    </{tag}>'''


def statement_and_pillars(visual):
    pillars = [('who', '01', 'Who we are', 'A multidisciplinary engineering and construction company — engineers, supervisors and a skilled site workforce under one roof.'),
               ('what', '02', 'What we do', 'Engineering design, construction &amp; civil works, project management, equipment rental and technical consultancy.'),
               ('how', '03', 'How we work', 'Plan precisely, execute safely and communicate transparently, with quality checks from survey to handover.')]
    pl = ''.join(f'''<div class="pillar reveal">
          <span class="pillar__icon">{PILLAR[k]}</span>
          <div><div class="pillar__title"><span class="t-label-s">{n}</span><h3 class="t-h5 c-head">{t}</h3></div><p class="t-body-m">{d}</p></div>
        </div>''' for k, n, t, d in pillars)
    return f'''<section class="section" aria-label="About Novex Engineering">
  <div class="container">
    <div class="statement">
      {eyebrow('About Novex Engineering')}
      <p class="statement__text t-h2" data-scroll-words>We deliver safe, precise and cost-effective engineering &amp; construction. Led by licensed engineers and a skilled site workforce — one team, one point of accountability.</p>
    </div>
    <div class="about-row">
      {visual}
      <div class="pillars">
        {pl}
        {btn('Ask for a Quote', 'contact.html', 'navy')}
      </div>
    </div>
  </div>
</section>
'''


def services_grid(head_tag='h2'):
    cats = [
        ('white', '01', 'Engineering &amp; Design', 'Structural, civil and MEP design, drawings and calculations — plus feasibility studies, design reviews and expert technical advice.', 't-body-m', 'services.html#engineering'),
        ('navy', '02', 'Construction &amp; Site Works', 'Foundations, RCC and steel structures, roads and site development — backed by on-site engineers and technical support.', 't-body-m', 'services.html#construction'),
        ('coral', '03', 'Project Management', 'Planning, scheduling, cost control and quality supervision that keep complex projects on track.', 't-body-s', 'services.html#management'),
    ]
    imgs = [('team.jpg', 'Engineers reviewing drawings in a site office'), ('p-uttara.jpg', 'Commercial tower in Dhaka'), ('safety.jpg', 'Steel worker with safety harness')]

    def cat(i):
        s, n, t, d, ts, h = cats[i]
        return f'''<a class="scat scat--{s} reveal" href="{h}">
        <div><div class="scat__row">{ISO[i]}<span class="t-label-s">{n}</span></div><h3 class="t-h5">{t}</h3></div>
        <div><p class="{ts}">{d}</p><span class="scat__link t-label-s">Learn More {icon('arrow', 16)}</span></div>
      </a>'''

    def im(i):
        return f'<div class="sgrid__img reveal">{img(imgs[i][0], imgs[i][1])}</div>'
    return f'''<section class="section section--off" aria-label="Our services">
  <div class="container">
    <div class="sec-head sec-head--center">
      <div class="sec-head__title">
        {eyebrow('Our Services', pill=True)}
        <{head_tag} class="t-h2 c-brand">From Concept to Completion, We Engineer Every Detail</{head_tag}>
        <p class="t-body-l" style="max-width:640px">From the first survey to final handover, our teams cover every discipline your project needs — with one point of accountability.</p>
      </div>
    </div>
    <div class="sgrid">{im(0)}{cat(0)}{im(1)}{cat(1)}{im(2)}{cat(2)}</div>
    <div class="center-cta">{btn('Discuss Your Project', 'contact.html', 'navy', 'btn--lg')}</div>
  </div>
</section>
'''


def write(name, html):
    with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', name, len(html))


# ================================================================ pages
def page_index():
    hero_media = img('hero.jpg', '', 'hero__bg', eager=True)
    if video_exists('hero.mp4'):
        hero_media = (f'<video class="hero__bg" data-bg autoplay muted loop playsinline preload="auto" poster="{IMG}hero-poster.jpg">'
                      f'<source src="assets/video/hero.mp4" type="video/mp4"></video>')
    collage = f'''<div class="collage reveal">
        {img('aerial.jpg', 'Aerial view of foundation works on a Novex site', 'collage__site')}
        <div class="collage__eng">{img('engineers.jpg', 'Novex engineers reviewing plans on site')}</div>
        <div class="badge-xp"><div class="badge-xp__num"><span class="t-h1" data-count="25">25</span><span class="t-h4">+</span></div><p class="t-body-s">Years of industrial<br>experience</p></div>
      </div>'''
    feat = [P_BY['Uttara Corporate Tower'], P_BY['Gazipur Industrial Complex'], P_BY['Savar Logistics Warehouse']]
    slider = ''.join(pcard(p, featured=True, extra_tags=(p['title'].startswith('Gazipur')), active=(i == 1)) for i, p in enumerate(feat))
    why = [('team.jpg', '01', 'Experienced Engineering Team', 'Licensed civil, structural and MEP engineers with hands-on industrial, commercial and infrastructure project experience.'),
           ('aerial.jpg', '02', 'Quality-Focused Execution', 'Inspection and test plans, material checks and stage-wise QA — every project is built right the first time.'),
           ('safety.jpg', '03', 'Safety &amp; On-Time Delivery', 'Trained crews, site safety plans and realistic schedules with daily reporting — so handover dates are met safely.')]
    whyc = ''.join(f'''<article class="why-card reveal">{img(i, '')}<span class="t-over">{n}</span><h3 class="t-h5">{t}</h3><p class="t-body-s">{d}</p></article>''' for i, n, t, d in why)
    html = head('Novex Engineering LTD — Engineering, Construction & Project Management in Bangladesh',
                'Novex Engineering LTD delivers engineering design, construction & civil works, project management and site support across Dhaka and Bangladesh.', 'index.html')
    html += '<body>\n' + preloader() + navbar('Home') + f'''<main>
<section class="hero" aria-label="Introduction">
  <div class="hero__card">
    {hero_media}
    <div class="hero__overlay"></div>
    <div class="hero__copy" data-intro>
      <h1 class="t-display">Engineering you<br>can {typing('build on.', ['trust.', 'rely on.'])}</h1>
      <p class="hero__lead t-body-l">Engineering services, construction &amp; civil works, project management and site support — delivered with precision, safety and on-time execution.</p>
      <div class="hero__actions">
        {btn('Get a Quote', 'contact.html', 'coral')}
        {call_block()}
      </div>
    </div>
    <div class="hero__media" aria-hidden="true">
      <div class="hero__circle"></div>
      {img('founders.webp', 'Novex Engineering founders', 'hero__founders', eager=True)}
    </div>
    <div class="trusted">
      <span class="trusted__label t-over">Trusted by<br>industry leaders</span>
      <div class="marquee"><div class="marquee__track">{logo_group()}{logo_group(True)}</div></div>
    </div>
  </div>
</section>
{statement_and_pillars(collage)}
<section class="section section--off" aria-label="Completed projects">
  <div class="container">
    <div class="proj-head">
      <div class="sec-head__title">
        {eyebrow('Completed projects')}
        <h2 class="t-h2 c-head">Projects delivered across<br>{typing('Dhaka & beyond', ['Gazipur & Savar', 'all of Bangladesh'])}</h2>
      </div>
      <div class="slider-ctrl">
        <span class="count t-label-s">(05) Completed projects</span>
        <button class="circle-btn" type="button" aria-label="Previous project" data-prev>{icon('left', 20)}</button>
        <button class="circle-btn circle-btn--dark" type="button" aria-label="Next project" data-next>{icon('arrow', 20)}</button>
      </div>
    </div>
    <div class="pslider" data-slider>{slider}</div>
    <div class="center-cta">{btn('See All Projects', 'projects.html', 'navy')}</div>
  </div>
</section>
<div class="section" style="padding-bottom:0">{estimate()}</div>
<div style="height:var(--section-y)"></div>
{services_grid()}
<div class="spacer-120"></div>
{track_record()}
<section class="section" aria-label="Why choose us">
  <div class="container">
    <div class="sec-head why-head">
      <div class="sec-head__title">
        {eyebrow('Why Choose Us', pill=True)}
        <h2 class="t-h3">Built on experience. Driven by quality.</h2>
      </div>
      <div class="sec-head__aside">
        <p class="t-body-m">We combine engineering depth with disciplined site execution — so clients get predictable timelines, safe job sites and structures built to last.</p>
        <div style="margin-top:24px">{btn('Talk to Us', 'contact.html', 'navy', 'btn--sm')}</div>
      </div>
    </div>
    <div class="why-grid">{whyc}</div>
  </div>
</section>
{cta()}
</main>
''' + footer()
    write('index.html', html)


def page_about():
    visual = f'<div class="founders-card reveal">{img("about-founders.jpg", "Novex Engineering founders on site")}</div>'
    values = [('shield', 'Safety first', 'Trained crews, site safety plans and zero-compromise HSE on every job.'),
              ('award', 'Quality', 'Stage-wise QA, material checks and engineering that is built right the first time.'),
              ('handshake', 'Integrity', 'Transparent communication, honest estimates and one accountable point of contact.'),
              ('clock', 'On time', 'Realistic schedules and daily reporting so handover dates are met.')]
    vals = ''.join(f'<div class="value reveal"><span class="soft-icon">{icon(i, 22, 1.75)}</span><h3 class="t-h5 c-head">{t}</h3><p class="t-body-m">{d}</p></div>' for i, t, d in values)
    mv = [('aerial.jpg', 'target', 'Our mission', 'To deliver safe, precise and cost-effective engineering and construction solutions that clients can rely on for decades.'),
          ('office.jpg', 'eye', 'Our vision', "To be Bangladesh's most trusted engineering partner for industrial, commercial and infrastructure development.")]
    mvc = ''.join(f'<article class="mv-card reveal">{img(im, "")}<div class="mv-card__body"><div class="mv-card__title"><span class="soft-icon">{icon(ic, 22, 1.75)}</span><h3 class="t-h4 c-head">{t}</h3></div><p class="t-body-m">{d}</p></div></article>' for im, ic, t, d in mv)
    html = head('About Novex Engineering LTD — Engineering & Construction Company in Bangladesh',
                'A multidisciplinary engineering and construction company built on precision, safety and trust.', 'about.html')
    html += '<body>\n' + preloader() + navbar('About') + f'''<main>
{page_hero('About Novex', 'A multidisciplinary engineering and construction company built on precision, safety and trust.', 'About', 'engineers.jpg')}
{statement_and_pillars(visual)}
<section class="section section--off" aria-label="Mission and vision">
  <div class="container">
    <div class="sec-head">
      <div class="sec-head__title">{eyebrow('Mission & vision')}<h2 class="t-h2 c-head">Purpose that guides<br>every project.</h2></div>
      <p class="sec-head__aside t-body-m">We exist to make engineering and construction predictable for our clients — clear scope, safe sites and structures that last.</p>
    </div>
    <div class="mv-grid">{mvc}</div>
  </div>
</section>
<section class="section" aria-label="Our values">
  <div class="container">
    <div class="sec-head"><div class="sec-head__title">{eyebrow('Our values')}<h2 class="t-h2 c-head">What we stand for<br>on every site.</h2></div></div>
    <div class="values">{vals}</div>
  </div>
</section>
{track_record()}
<div class="spacer-120"></div>
{cta()}
</main>
''' + footer()
    write('about.html', html)


def page_services():
    rows = [
        ('engineering', '01', 'Engineering &amp; Design', 'Structural, civil and MEP design, drawings and calculations prepared to code — plus feasibility studies and design reviews.',
         ['Structural &amp; RCC design', 'MEP &amp; utility design', 'Feasibility &amp; design review'], 'team.jpg'),
        ('construction', '02', 'Construction &amp; Civil Works', 'Foundations, RCC and steel structures, roads and site development executed by experienced crews and on-site engineers.',
         ['Foundations &amp; RCC works', 'Steel &amp; PEB structures', 'Roads, drainage &amp; site development'], 'safety.jpg'),
        ('management', '03', 'Project Management', 'Planning, scheduling, cost control and quality supervision that keep complex projects on time and on budget.',
         ['Scheduling &amp; cost control', 'Quality &amp; safety supervision', 'Daily site reporting'], 'p-uttara.jpg'),
        ('support', '04', 'Site Support', 'On-site engineers, supervisors and technical crews for contractors and project owners who need extra hands.',
         ['Site engineers &amp; supervisors', 'Setting-out &amp; surveys', 'Material testing coordination'], 'aerial.jpg'),
        ('consultancy', '05', 'Technical Consultancy', 'Structural assessments, design reviews and expert advice to de-risk decisions before you build.',
         ['Structural assessment', 'Value engineering', 'Tender &amp; BOQ support'], 'office.jpg'),
    ]
    out = ''
    for i, (anchor, n, t, d, inc, im) in enumerate(rows):
        lis = ''.join(f'<li class="t-label-l"><span class="soft-icon">{icon("check", 14, 2.4)}</span>{x}</li>' for x in inc)
        out += f'''<article class="srv{' srv--rev' if i % 2 else ''}" id="{anchor}">
      <div class="srv__img reveal">{img(im, '')}</div>
      <div class="srv__text reveal">
        <span class="t-label-m c-coral">{n}</span>
        <h2 class="t-h3 c-head">{t}</h2>
        <p class="t-body-l">{d}</p>
        <ul class="includes">{lis}</ul>
        {btn('Get a quote', 'contact.html', 'navy')}
      </div>
    </article>'''
    steps = [('Consult &amp; survey', 'We visit the site, understand the scope and survey the ground.'),
             ('Design &amp; plan', 'Engineering design, BOQ, schedule and a transparent estimate.'),
             ('Build &amp; supervise', 'Experienced crews execute with daily QA and safety checks.'),
             ('Handover &amp; support', 'Inspection, documentation and after-handover support.')]
    st = ''.join(f'<div class="step reveal"><div class="step__top"><span class="t-h2">0{i+1}</span><span class="c-brand">{icon("arrowUR", 20)}</span></div><h3 class="t-h5 c-head">{t}</h3><p class="t-body-m">{d}</p></div>' for i, (t, d) in enumerate(steps))
    html = head('Services — Engineering, Construction & Project Management | Novex Engineering',
                'Engineering design, construction & civil works, project management, site support and technical consultancy — one accountable team from survey to handover.', 'services.html')
    html += '<body>\n' + preloader() + navbar('Services') + f'''<main>
{page_hero('Our services', 'Engineering, construction, project management and equipment rental — one accountable team from survey to handover.', 'Services', 'steel.jpg')}
{services_grid()}
<section class="section" aria-label="Service details">
  <div class="container"><div class="srv-list">{out}</div></div>
</section>
<section class="section section--off" aria-label="How we work">
  <div class="container">
    <div class="sec-head">
      <div class="sec-head__title">{eyebrow('Our process')}<h2 class="t-h2 c-head">From first call<br>to final handover.</h2></div>
      <p class="sec-head__aside t-body-m">A clear, four-step process so you always know what happens next — and who is accountable.</p>
    </div>
    <div class="steps">{st}</div>
  </div>
</section>
<div class="section" style="padding-bottom:0">{estimate()}</div>
</main>
''' + footer()
    write('services.html', html)


def page_projects():
    filters = [('all', 'All'), ('industrial', 'Industrial'), ('commercial', 'Commercial'), ('residential', 'Residential'),
               ('infrastructure', 'Infrastructure'), ('civil', 'Civil works')]
    fl = ''.join(f'<button class="filter{" is-active" if k == "all" else ""}" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in filters)
    cards = ''.join(pcard(p) for p in PROJECTS)
    html = head('Projects — Industrial, Commercial & Infrastructure Work | Novex Engineering',
                'Industrial, commercial, residential and infrastructure projects delivered by Novex Engineering across Dhaka and beyond.', 'projects.html')
    html += '<body>\n' + preloader() + navbar('Projects') + f'''<main>
{page_hero('Our projects', 'Industrial, commercial, residential and infrastructure work delivered across Dhaka and beyond.', 'Projects', 'p-gazipur.jpg')}
<section class="section" aria-label="All projects">
  <div class="container">
    <div class="sec-head"><div class="sec-head__title">{eyebrow('Completed projects')}<h2 class="t-h2 c-head">Built across Dhaka<br>&amp; beyond.</h2></div></div>
    <div class="filters" role="group" aria-label="Filter projects">{fl}</div>
    <div class="pgrid">{cards}</div>
  </div>
</section>
{track_record()}
<div class="spacer-120"></div>
{cta()}
</main>
''' + footer()
    write('projects.html', html)


def page_project_gazipur():
    checklist = ['RCC pile foundations designed from the soil investigation report', 'Pre-engineered steel structure for faster erection',
                 'Reinforced industrial floor slab with planned joints', 'Internal roads and storm-water drainage before the monsoon']
    cl = ''.join(f'<li class="t-body-l"><span class="soft-icon">{icon("check", 12, 2.6)}</span><span>{x}</span></li>' for x in checklist)
    related = ''.join(pcard(P_BY[t]) for t in ['Savar Logistics Warehouse', 'Keraniganj Road Paving', 'Tongi Flyover Approach Works'])
    html = head('Gazipur Industrial Complex — Project Story | Novex Engineering',
                'How Novex Engineering built a fast-track pre-engineered steel factory on soft ground in Kashimpur, Gazipur.', 'project-gazipur-industrial-complex.html')
    html += '<body>\n' + preloader() + navbar('Projects', light=True) + f'''<main>
<header class="article-head container">
  <nav class="crumbs t-body-s" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="projects.html">Projects</a><span aria-hidden="true">/</span><span aria-current="page">Gazipur Industrial Complex</span></nav>
  <div class="catline t-body-s"><span class="cat-pill">Industrial</span><span>Completed · March 2025</span></div>
  <h1 class="t-h1">How we built a fast-track steel<br>factory on soft ground in Gazipur</h1>
  <p class="lede t-body-l">A full design-build story — from soil survey and pile foundations to steel erection and handover — for a growing export manufacturer in Kashimpur.</p>
  <div class="meta-row t-body-s"><span>{icon('pin', 16, 1.75)}Kashimpur, Gazipur</span><span>{icon('cal', 16, 1.75)}2024 – 2025</span><span>{icon('clock', 16, 1.75)}6 min read</span></div>
</header>
<div class="container"><div class="cover">{img('p-gazipur.jpg', 'Completed Gazipur Industrial Complex steel factory', eager=True)}</div></div>
<article class="article container">
  <h2 class="t-h4">The brief</h2>
  <p class="t-body-l">An export-focused manufacturer needed a production-ready factory in Kashimpur within 14 months. The plot was low-lying, the start date was fixed by buyer contracts, and the client wanted one accountable team from survey to handover.</p>
  <p class="t-body-l">Novex took on the full package under a single contract — topographic and soil survey, structural and foundation design, civil works, steel erection, MEP coordination and project management.</p>
  <h2 class="t-h4">The challenge</h2>
  <p class="t-body-l">The soil study showed soft, waterlogged ground with poor bearing capacity in the top layers. On top of that, the production floor had to carry heavy machinery loads, and monsoon season would cut into the build window.</p>
  <figure>{img('aerial.jpg', 'Early site works on the Kashimpur plot')}<figcaption class="t-body-s">Early site works — clearing, levelling and pile layout on the Kashimpur plot.</figcaption></figure>
  <h2 class="t-h4">Our approach</h2>
  <p class="t-body-l">We ran design and construction in parallel with weekly milestones, so the foundation crew could start while the steel package was still being detailed.</p>
  <ul class="checklist">{cl}</ul>
  <div class="pull"><blockquote class="t-h5">“Running design and build side by side was the only way to hit the date. Weekly milestones kept everyone honest.”</blockquote><p class="t-body-s">— Project Manager, Novex Engineering</p></div>
  <h2 class="t-h4">Building it</h2>
  <p class="t-body-l">Steel erection started in month six. Our site engineers supervised every lift, bolt-tightening sequence and QA check, while the MEP contractor worked in the bays we had already handed over.</p>
  <div class="img-pair">{img('safety.jpg', 'Steel erection with safety harness')}{img('engineers.jpg', 'Site engineers checking drawings')}</div>
  <h2 class="t-h4">The result</h2>
  <p class="t-body-l">The factory was handed over on schedule, with zero lost-time incidents across the build. The client started production the following month.</p>
  <div class="tags-row"><span>Industrial</span><span>Steel structure</span><span>Pile foundation</span><span>Design &amp; build</span></div>
  <nav class="prevnext" aria-label="More projects">
    <a href="projects.html"><span class="circle-btn">{icon('left', 20)}</span><span><span class="t-over" style="display:block">Previous project</span><span class="t-label-l c-head">Tongi Flyover Approach Works</span></span></a>
    <a class="next" href="projects.html"><span><span class="t-over" style="display:block">Next project</span><span class="t-label-l c-head">Uttara Corporate Tower</span></span><span class="circle-btn circle-btn--dark">{icon('arrow', 20)}</span></a>
  </nav>
</article>
<section class="section section--off" aria-label="Related projects">
  <div class="container">
    <div class="related-head"><div class="sec-head__title">{eyebrow('More projects')}<h2 class="t-h2 c-head">Related projects</h2></div>{btn('All projects', 'projects.html', 'dark')}</div>
    <div class="pgrid">{related}</div>
  </div>
</section>
<div class="spacer-120"></div>
{cta()}
</main>
''' + footer()
    write('project-gazipur-industrial-complex.html', html)


def page_contact():
    faq = [('How quickly can you send an estimate?', 'After a short call and site details, we usually share a scope and estimate within 2–3 business days.', True),
           ('Do you work outside Dhaka?', 'Yes. Our corporate office is in Kashimpur, Gazipur and our workshop is in Dhaka, and we take on projects across Bangladesh. Call us with your site location and we will confirm.', False),
           ('Can I rent equipment without a full project?', 'Yes. Equipment rental is one of our services. Tell us what you need, for how long and where, and we will share availability and rates.', False),
           ('Do you provide design only?', 'Yes. Our engineering team can deliver structural, civil and MEP design, drawings and design reviews as a standalone service.', False)]
    fq = ''.join(f'<details{" open" if o else ""}><summary class="t-h5">{escape(q)}<span class="faq__icon">{icon("plus", 18)}</span></summary><p class="t-body-m">{escape(a)}</p></details>' for q, a, o in faq)
    html = head('Contact Novex Engineering LTD — Get a Quote',
                'Tell us about your project — an engineer will get back to you within one business day. Call +880 1727-333449.', 'contact.html')
    html += '<body>\n' + preloader() + navbar('Contact') + f'''<main>
{page_hero('Contact us', 'Tell us about your project — an engineer will get back to you within one business day.', 'Contact', 'skyline.jpg')}
<section class="section" style="padding-bottom:0" aria-label="Get in touch">
  <div class="container">
    <div class="ccards">
      <div class="ccard reveal"><span class="icon-circle">{icon('phone', 24, 1.75)}</span><div class="ccard__text"><span class="t-over">Call us</span><a class="t-label-l" href="tel:{PHONE1_TEL}">{PHONE1}</a><a class="t-label-l" href="tel:{PHONE2_TEL}">{PHONE2}</a></div></div>
      <div class="ccard reveal"><span class="icon-circle">{icon('mail', 24, 1.75)}</span><div class="ccard__text"><span class="t-over">Email</span><a class="t-label-l" href="mailto:{EMAIL}">{EMAIL}</a><span class="t-body-s c-muted">www.novexengg.com</span></div></div>
      <div class="ccard reveal"><span class="icon-circle">{icon('building', 24, 1.75)}</span><div class="ccard__text"><span class="t-over">Corporate office</span><span class="t-body-m c-head">Plot-140, Road-07, Polash Housing Ltd, Dakhsin Panishail, Kashimpur, Gazipur</span></div></div>
    </div>
  </div>
</section>
<section class="section" aria-label="Send an inquiry">
  <div class="container">
    <div class="form-map">
      <form class="form" data-contact-form action="" method="post" novalidate>
        {eyebrow('Send an inquiry')}
        <h2 class="t-h3">Let’s talk about<br>your project.</h2>
        <div class="form__grid">
          <div class="field"><label class="t-label-s" for="f-name">Full name</label><input id="f-name" name="name" type="text" placeholder="Your full name" autocomplete="name" required></div>
          <div class="field"><label class="t-label-s" for="f-email">Email</label><input id="f-email" name="email" type="email" placeholder="you@company.com" autocomplete="email"></div>
          <div class="field"><label class="t-label-s" for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" placeholder="01XXX-XXXXXX" autocomplete="tel"></div>
          <div class="field"><label class="t-label-s" for="f-company">Company</label><input id="f-company" name="company" type="text" placeholder="Company name" autocomplete="organization"></div>
          <div class="field field--full"><span class="t-label-s field__label" id="f-type-label">Project type</span>
            {select_field()}</div>
          <div class="field field--full"><label class="t-label-s" for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="Tell us about scope, location and timeline"></textarea></div>
        </div>
        <button class="btn btn--coral btn--block" type="submit">Send inquiry<span class="btn__icon">{icon('arrow', 18)}</span></button>
        <p class="form__note t-body-s">We reply within one business day. Your details are never shared.</p>
        <p class="form__status t-body-s" role="status" aria-live="polite"></p>
      </form>
      <div class="map">
        {img("map.jpg", "")}
        <iframe class="map__frame" title="Novex Engineering corporate office on Google Maps" src="https://maps.google.com/maps?q={MAPQ}&amp;z=15&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
        <div class="map__label map__label--corner"><span class="map__dot"></span><div><div class="t-label-m c-head">Novex Engineering LTD</div><div class="t-body-s">Corporate office · Kashimpur, Gazipur</div></div></div>
        <a class="btn btn--sm map__open" style="background:#fff;color:var(--head)" href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" target="_blank" rel="noopener">Open in Google Maps<span class="btn__icon" style="background:var(--head);color:#fff">{icon('arrowUR', 16)}</span></a>
      </div>
    </div>
  </div>
</section>
<section class="section section--off" aria-label="Frequently asked questions">
  <div class="container">
    <div class="sec-head"><div class="sec-head__title">{eyebrow('FAQ')}<h2 class="t-h2 c-head">Questions we<br>often get.</h2></div></div>
    <div class="faq">{fq}</div>
  </div>
</section>
</main>
''' + footer().replace('<footer class="footer">', '<footer class="footer" style="margin-top:0">')
    write('contact.html', html)


if __name__ == '__main__':
    page_index()
    page_about()
    page_services()
    page_projects()
    page_project_gazipur()
    page_contact()
