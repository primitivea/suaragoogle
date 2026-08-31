# Configuration file for the Sphinx documentation builder.
#
# Dokumentasi Sphinx untuk proyek "Suara Google Indonesia"
# Topik: Text-to-Speech (TTS) Google, Sound of Text, dan tutorial
#        nada dering/notifikasi WhatsApp berbasis suara Google.

# -- Project information -----------------------------------------------------

project = 'Suara Google Indonesia'
author = 'Tim Editorial Suara Google'
copyright = '2024–2026, Tim Editorial Suara Google. Lisensi CC BY-SA 4.0.'
title = 'Suara Google Indonesia — Panduan Lengkap Sound of Text & TTS'
description = (
    'Dokumentasi terlengkap seputar teknologi Text-to-Speech (TTS) Google '
    'di Indonesia: cara download suara Google Translate, sound of text '
    'WhatsApp, nada dering karakter, dan notifikasi sebut nama pengirim.'
)
keywords = [
    'suara google', 'sound of text', 'tts', 'text to speech',
    'google translate', 'nada dering wa', 'notifikasi wa',
    'doraemon', 'spongebob', 'sound of text indonesia',
    'voice of text', 'tutorial suara google',
]

release = '1.0.0'
version = '1.0'

# Bahasa dokumentasi (kode ISO 639-1)
language = 'id'

# Halaman indeks utama
root_doc = 'index'

# -- General configuration ---------------------------------------------------

extensions = [
    'myst_parser',
    'sphinx_copybutton',
    'sphinx.ext.todo',
    'sphinx.ext.viewcode',
]

# Ekstensi file sumber yang diproses
source_suffix = {
    '.md': 'markdown',
}

# Template untuk path agar dapat menggunakan {filename} dll.
templates_path = ['_templates']

# Exclude pattern standar Sphinx + file internal
# Catatan: README.md tetap di-build agar halaman "Tentang Situs"
#           dapat diakses di Read the Docs.
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# Suppress warning untuk cross-reference yang belum ada (kompilasi lebih ramah)
suppress_warnings = ['ref.python']

# -- MyST Parser configuration ----------------------------------------------

myst_enable_extensions = [
    'colon_fence',      # ::: untuk blok khusus
    'deflist',          # Definition list
    'dollarmath',       # $$ untuk math
    'html_image',       # Gambar inline HTML
    'replacements',     # Variabel/substitusi
    'smartquotes',      # Tipografi kutip cerdas
    'substitution',     # Substitusi variabel
]

myst_heading_anchors = 3           # Buat anchor sampai H3
myst_footnote_transition = True

# -- Options for HTML output -------------------------------------------------

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

html_theme_options = {
    'collapse_navigation': False,
    'navigation_depth': 3,
    'titles_only': False,
    'prev_next_buttons_location': 'both',
    'style_nav_header_background': '#1a73e8',  # Warna khas Google
}

html_logo = '_static/logo.svg'
html_favicon = '_static/favicon.ico'

# Sidebar logo & judul
html_title = 'Suara Google Indonesia'

# Konten tambahan di sidebar (HTML mentah)
html_sidebars = {
    '**': [
        'globaltoc.html',
        'relations.html',
        'sourcelink.html',
        'searchbox.html',
    ],
}

# Pengaturan index.html statis (opsional, diabaikan bila tidak ada)
html_additional_pages = {}

# -- SEO & Metadata HTML -----------------------------------------------------

html_meta = {
    'description': (
        'Panduan terlengkap teknologi Text-to-Speech (TTS) Google di '
        'Indonesia: cara download suara Google Translate, sound of text '
        'WA, nada dering Doraemon, dan notifikasi sebut nama pengirim.'
    ),
    'keywords': (
        'suara google, sound of text, tts, google translate, '
        'nada dering wa, notifikasi wa, doraemon, voice of text'
    ),
    'author': 'Tim Editorial Suara Google',
    'viewport': 'width=device-width, initial-scale=1',
    'robots': 'index, follow',
    'og:type': 'website',
    'og:title': 'Suara Google Indonesia — Panduan Sound of Text & TTS',
    'og:description': (
        'Tutorial terlengkap seputar teknologi Text-to-Speech (TTS) '
        'Google: download suara Google Translate, sound of text WA, '
        'dan notifikasi sebut nama pengirim.'
    ),
    'og:locale': 'id_ID',
}

# -- extlinks: link otomatis dengan alias ------------------------------------

extlinks = {
    'rtd': ('https://suaragoogle.readthedocs.io/id/latest/%s', None),
    'github': ('https://github.com/suaragoogle/docs/%s', '%s'),
}

# -- Todo extension: render catatan TODO ------------------------------------

todo_include_todos = True
