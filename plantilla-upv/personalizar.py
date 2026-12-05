#!/usr/bin/env python3
"""Generador de SVGs Editorial Institucional UPV para perfiles de GitHub.

Sin dependencias externas (solo biblioteca estándar de Python 3).
Paleta oficial UPV Refinado: morado #531458, dorado #A97C3E, marfil #FAF7F2.
"""
import argparse
from html import escape
from pathlib import Path

THEMES = {
    'light': {
        'bg': '#FAF7F2',
        'surface': '#F2ECE2',
        'border': '#DED4C5',
        'spine': '#531458',
        'gold': '#A97C3E',
        'gold_soft': '#C69C5E',
        'ink': '#1C171E',
        'muted': '#5C5160',
        'handle': '#531458',
        'plate_hdr': '#531458',
        'plate_hdr_text': '#FAF7F2',
        'monogram': '#531458',
        'grid': '#531458',
        'grid_opacity': '0.055',
    },
    'dark': {
        'bg': '#130F16',
        'surface': '#1C1621',
        'border': '#34283C',
        'spine': '#6E1F75',
        'gold': '#C89B54',
        'gold_soft': '#E0BA78',
        'ink': '#F5EFE6',
        'muted': '#B7A9BC',
        'handle': '#D7AEE0',
        'plate_hdr': '#531458',
        'plate_hdr_text': '#F5EFE6',
        'monogram': '#F5EFE6',
        'grid': '#C89B54',
        'grid_opacity': '0.11',
    },
}


def render_banner(nombre: str, usuario: str, carrera: str, programa_largo: str,
                  enfoque: str, modalidad: str, theme_name: str) -> str:
    t = THEMES[theme_name]
    n = escape(nombre)
    u = escape(usuario if usuario.startswith('@') else f'@{usuario}')
    c = escape(carrera)
    p = escape(programa_largo)
    e = escape(enfoque)
    m = escape(modalidad)
    name_size = 38 if len(nombre) <= 28 else (33 if len(nombre) <= 35 else 28)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 220" width="1000" height="220" role="img" aria-label="Perfil UPV de {n}">
  <defs>
    <clipPath id="card-clip-{theme_name}">
      <rect x="0.5" y="0.5" width="999" height="219" rx="8" />
    </clipPath>
  </defs>

  <g clip-path="url(#card-clip-{theme_name})">
    <!-- Lienzo editorial -->
    <rect x="0" y="0" width="1000" height="220" fill="{t['bg']}" />

    <!-- Retícula geométrica sutil de plano académico (sin neón ni ruido) -->
    <g stroke="{t['grid']}" stroke-opacity="{t['grid_opacity']}" fill="none" stroke-width="1">
      <line x1="48" y1="22" x2="752" y2="22" />
      <line x1="48" y1="198" x2="752" y2="198" />
      <circle cx="870" cy="110" r="126" />
      <circle cx="870" cy="110" r="158" />
      <line x1="744" y1="0" x2="744" y2="220" />
    </g>

    <!-- Lomo institucional izquierdo UPV -->
    <rect x="0" y="0" width="14" height="220" fill="{t['spine']}" />
    <rect x="20" y="24" width="2" height="172" fill="{t['gold']}" />

    <!-- Bloque tipográfico editorial -->
    <text x="48" y="54" fill="{t['gold']}" font-family="system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="11.5" font-weight="600" letter-spacing="2.2">UNIVERSIDAD POLITÉCNICA DE VICTORIA · CIUDAD VICTORIA, TAMPS.</text>

    <text x="48" y="106" fill="{t['ink']}" font-family="Georgia, Cambria, 'Times New Roman', Times, serif" font-size="{name_size}" font-weight="700" letter-spacing="-0.3">{n}</text>

    <!-- Filete dorado y línea divisoria -->
    <rect x="48" y="123" width="68" height="2.5" rx="1" fill="{t['gold']}" />
    <line x1="124" y1="124.2" x2="720" y2="124.2" stroke="{t['border']}" stroke-width="1" />

    <!-- Usuario y programa académico -->
    <text x="48" y="153" fill="{t['handle']}" font-family="ui-monospace, 'SFMono-Regular', 'Cascadia Code', Consolas, monospace" font-size="13.5" font-weight="600">{u}  ·  {c} — {p}</text>

    <!-- Áreas de enfoque -->
    <text x="48" y="180" fill="{t['muted']}" font-family="system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="13" font-weight="400">{e}</text>

    <!-- Placa institucional derecha UPV -->
    <g>
      <rect x="784" y="34" width="174" height="152" rx="6" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
      <path d="M 790 34 H 952 A 6 6 0 0 1 958 40 V 66 H 784 V 40 A 6 6 0 0 1 790 34 Z" fill="{t['plate_hdr']}" />
      <text x="871" y="54" text-anchor="middle" fill="{t['plate_hdr_text']}" font-family="ui-monospace, 'SFMono-Regular', Consolas, monospace" font-size="10.5" font-weight="600" letter-spacing="1.8">UPV · TAMPS.</text>

      <!-- Monograma UPV -->
      <text x="871" y="114" text-anchor="middle" fill="{t['monogram']}" font-family="Georgia, Cambria, 'Times New Roman', serif" font-size="36" font-weight="700" letter-spacing="3">UPV</text>

      <!-- Filete dorado centrado -->
      <rect x="826" y="126" width="90" height="1.5" rx="0.75" fill="{t['gold']}" />

      <!-- Carrera / Modalidad -->
      <text x="871" y="148" text-anchor="middle" fill="{t['gold']}" font-family="ui-monospace, 'SFMono-Regular', Consolas, monospace" font-size="11.5" font-weight="700" letter-spacing="1.2">{c} · {m}</text>
      <text x="871" y="169" text-anchor="middle" fill="{t['muted']}" font-family="system-ui, -apple-system, 'Segoe UI', sans-serif" font-size="9.5" font-weight="600" letter-spacing="2">EST. 2006</text>
    </g>
  </g>

  <!-- Borde exterior fino -->
  <rect x="0.5" y="0.5" width="999" height="219" rx="8" fill="none" stroke="{t['border']}" stroke-width="1" />
</svg>
'''


def render_divider(theme_name: str) -> str:
    t = THEMES[theme_name]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 22" width="1000" height="22" role="presentation">
  <line x1="0" y1="11" x2="462" y2="11" stroke="{t['border']}" stroke-width="1" />
  <rect x="470" y="9.75" width="16" height="2.5" rx="1.25" fill="{t['spine']}" />
  <polygon points="500,5.5 505.5,11 500,16.5 494.5,11" fill="{t['gold']}" />
  <rect x="514" y="9.75" width="16" height="2.5" rx="1.25" fill="{t['spine']}" />
  <line x1="538" y1="11" x2="1000" y2="11" stroke="{t['border']}" stroke-width="1" />
</svg>
'''


def render_footer(theme_name: str, right_label: str = 'Diseño Editorial UPV · Plantilla libre para la comunidad') -> str:
    t = THEMES[theme_name]
    rl = escape(right_label)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 58" width="1000" height="58" role="img" aria-label="Pie institucional Universidad Politécnica de Victoria">
  <defs>
    <clipPath id="footer-clip-{theme_name}">
      <rect x="0.5" y="0.5" width="999" height="57" rx="6" />
    </clipPath>
  </defs>
  <g clip-path="url(#footer-clip-{theme_name})">
    <rect x="0" y="0" width="1000" height="58" fill="{t['bg']}" />
    <rect x="0" y="0" width="10" height="58" fill="{t['spine']}" />
    <rect x="14" y="10" width="2" height="38" fill="{t['gold']}" />
    <rect x="10" y="0" width="990" height="2" fill="{t['gold']}" />
  </g>
  <rect x="0.5" y="0.5" width="999" height="57" rx="6" fill="none" stroke="{t['border']}" stroke-width="1" />
  <text x="30" y="34" fill="{t['muted']}" font-family="system-ui, -apple-system, 'Segoe UI', sans-serif" font-size="11" font-weight="600" letter-spacing="1.6">UNIVERSIDAD POLITÉCNICA DE VICTORIA · TAMAULIPAS, MÉXICO</text>
  <text x="974" y="34" text-anchor="end" fill="{t['gold']}" font-family="ui-monospace, 'SFMono-Regular', Consolas, monospace" font-size="11" font-weight="600">{rl}</text>
</svg>
'''


def render_badge(label: str, value: str, accent: str = '#531458', value_bg: str = '#1C1621',
                 gold: str = '#C89B54') -> str:
    # Estimación conservadora de ancho para evitar recortes en cualquier sistema
    left_w = max(54, int(len(label) * 7.6) + 22)
    right_w = max(62, int(len(value) * 7.6) + 24)
    total_w = left_w + right_w + 2
    l_esc = escape(label)
    v_esc = escape(value)
    lx = left_w / 2
    rx = left_w + 2 + right_w / 2

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} 28" width="{total_w}" height="28" role="img" aria-label="{l_esc}: {v_esc}">
  <defs>
    <clipPath id="bclip">
      <rect x="0.5" y="0.5" width="{total_w - 1}" height="27" rx="4" />
    </clipPath>
  </defs>
  <g clip-path="url(#bclip)">
    <rect x="0" y="0" width="{left_w}" height="28" fill="{accent}" />
    <rect x="{left_w}" y="0" width="2" height="28" fill="{gold}" />
    <rect x="{left_w + 2}" y="0" width="{right_w}" height="28" fill="{value_bg}" />
  </g>
  <rect x="0.5" y="0.5" width="{total_w - 1}" height="27" rx="4" fill="none" stroke="#3D2E46" stroke-width="1" />
  <text x="{lx:.1f}" y="18" text-anchor="middle" fill="#FAF7F2" font-family="ui-monospace, 'SFMono-Regular', Consolas, monospace" font-size="10.5" font-weight="700" letter-spacing="0.9">{l_esc}</text>
  <text x="{rx:.1f}" y="18" text-anchor="middle" fill="#F5EFE6" font-family="system-ui, -apple-system, 'Segoe UI', sans-serif" font-size="11.5" font-weight="600">{v_esc}</text>
</svg>
'''


DEGREE_BADGES = {
    'upv-itiid.svg': ('UPV', 'ITIID'),
    'upv-bis.svg': ('MODELO', 'BIS · Bilingüe'),
    'upv-isa.svg': ('UPV', 'ISA · Automotriz'),
    'upv-im.svg': ('UPV', 'IM · Mecatrónica'),
    'upv-ima.svg': ('UPV', 'IMA · Manufactura'),
    'upv-pymes.svg': ('UPV', 'LAyGE · PyMES'),
    'upv-comercio.svg': ('UPV', 'LCIA · Comercio'),
}


def generate_kit(out_dir: Path, nombre: str, usuario: str, carrera: str,
                 programa_largo: str, enfoque: str, modalidad: str,
                 anterior: str | None = None, include_all_degrees: bool = False) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    badges_dir = out_dir / 'badges'
    badges_dir.mkdir(parents=True, exist_ok=True)

    for theme in ('light', 'dark'):
        (out_dir / f'banner-{theme}.svg').write_text(
            render_banner(nombre, usuario, carrera, programa_largo, enfoque, modalidad, theme),
            encoding='utf-8',
        )
        (out_dir / f'divider-{theme}.svg').write_text(render_divider(theme), encoding='utf-8')
        (out_dir / f'footer-{theme}.svg').write_text(render_footer(theme), encoding='utf-8')

    handle_clean = usuario.lstrip('@')
    (badges_dir / 'github-perfil.svg').write_text(
        render_badge('GITHUB', f'@{handle_clean}'), encoding='utf-8'
    )
    (badges_dir / 'plantilla-upv.svg').write_text(
        render_badge('DISEÑO UPV', 'Usar plantilla', accent='#8E642A', value_bg='#1C1621', gold='#FAF7F2'),
        encoding='utf-8',
    )
    if anterior:
        prev_clean = anterior.lstrip('@')
        (badges_dir / 'cuenta-anterior.svg').write_text(
            render_badge('ANTERIOR', f'@{prev_clean}', accent='#3A3140', value_bg='#1C1621', gold='#A97C3E'),
            encoding='utf-8',
        )

    if include_all_degrees:
        for fname, (lbl, val) in DEGREE_BADGES.items():
            (badges_dir / fname).write_text(render_badge(lbl, val), encoding='utf-8')
    else:
        (badges_dir / 'upv-carrera.svg').write_text(render_badge('UPV', carrera), encoding='utf-8')
        (badges_dir / 'upv-bis.svg').write_text(render_badge('MODELO', 'BIS · Bilingüe'), encoding='utf-8')


def main() -> None:
    parser = argparse.ArgumentParser(description='Genera SVGs Editorial UPV para tu perfil de GitHub.')
    parser.add_argument('--nombre', required=True, help='Tu nombre completo')
    parser.add_argument('--usuario', required=True, help='Tu usuario de GitHub (sin o con @)')
    parser.add_argument('--carrera', default='ITIID', help='Siglas de tu carrera (ej. ITIID, IM, ISA, PyMES)')
    parser.add_argument('--programa', default='Ingeniería en Tecnologías de la Información', help='Nombre corto del programa')
    parser.add_argument('--enfoque', default='Desarrollo de Software · Redes · Cloud · Datos', help='Línea de áreas o intereses')
    parser.add_argument('--modalidad', default='BIS', help='Modalidad o etiqueta en placa derecha (ej. BIS, UPV)')
    parser.add_argument('--anterior', default=None, help='Opcional: usuario anterior de GitHub para badge de referencia')
    parser.add_argument('--salida', default='assets/upv', help='Carpeta destino para los SVGs')
    parser.add_argument('--todas-carreras', action='store_true', help='Genera también todos los badges de carreras UPV')
    args = parser.parse_args()

    generate_kit(
        out_dir=Path(args.salida),
        nombre=args.nombre,
        usuario=args.usuario,
        carrera=args.carrera,
        programa_largo=args.programa,
        enfoque=args.enfoque,
        modalidad=args.modalidad,
        anterior=args.anterior,
        include_all_degrees=args.todas_carreras,
    )
    print(f'Kit UPV generado en: {Path(args.salida).resolve()}')


if __name__ == '__main__':
    main()
