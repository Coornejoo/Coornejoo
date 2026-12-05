#!/usr/bin/env python3
"""Motor `jaguar-fetch` — genera SVGs animados (claro y oscuro) con identidad UPV
y métricas reales de GitHub. Cero dependencias externas (Python 3 estándar).
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

THEMES = {
    'dark': {
        'bg': '#0B090F',
        'chrome': '#13101A',
        'panel': '#110E18',
        'border': '#2B2236',
        'sep': '#332842',
        'ink': '#EDE9F2',
        'muted': '#8E849C',
        'dim': '#5E556B',
        'prompt': '#C084FC',
        'key': '#A855F7',
        'accent': '#D4A45A',
        'live': '#4ADE80',
        'wire': '#C084FC',
        'poly_dark': '#241333',
        'poly_mid': '#3E1C54',
        'poly_hi': '#5E2363',
        'poly_light': '#7C3285',
        'poly_steel': '#2D2938',
        'nose': '#160B1F',
        'eye_bg': '#120818',
        'eye': '#F5B942',
        'bar_bg': '#1E1829',
        'trace': '#4C2863',
        'packet': '#F5B942',
    },
    'light': {
        'bg': '#F7F5FA',
        'chrome': '#ECE7F2',
        'panel': '#F2EEF7',
        'border': '#D4CADF',
        'sep': '#C6BAD6',
        'ink': '#1B1523',
        'muted': '#574E63',
        'dim': '#7D728A',
        'prompt': '#5E2363',
        'key': '#5E2363',
        'accent': '#946522',
        'live': '#15803D',
        'wire': '#5E2363',
        'poly_dark': '#3B1440',
        'poly_mid': '#5E2363',
        'poly_hi': '#7A3482',
        'poly_light': '#9A54A3',
        'poly_steel': '#645D70',
        'nose': '#260C2A',
        'eye_bg': '#220C26',
        'eye': '#E5A024',
        'bar_bg': '#E3DCEB',
        'trace': '#B9A4CC',
        'packet': '#5E2363',
    },
}

LANG_COLORS = {
    'Python': '#7C3AED',
    'JavaScript': '#D4A45A',
    'TypeScript': '#3B82F6',
    'HTML': '#C05621',
    'CSS': '#9333EA',
    'Lua': '#6366F1',
    'Rust': '#B45309',
    'PHP': '#6D7AA8',
    'Java': '#B91C1C',
    'Kotlin': '#8B5CF6',
    'C++': '#4F46E5',
    'C': '#64748B',
    'C#': '#15803D',
    'Shell': '#22C55E',
    'SQL': '#0284C7',
    'PLpgSQL': '#0284C7',
    'Go': '#0EA5E9',
    'Other': '#71717A',
}

PALETTE_SWATCHES = [
    '#241333', '#3E1C54', '#5E2363', '#7C3285',
    '#A855F7', '#A97C3E', '#D4A45A', '#64748B',
]


def load_token() -> str | None:
    for env_key in ('GH_TOKEN', 'GITHUB_TOKEN'):
        val = os.environ.get(env_key, '').strip()
        if val:
            return val
    local_token = Path.home() / '.config' / 'github' / 'token'
    if local_token.exists():
        val = local_token.read_text(encoding='utf-8').strip()
        if val:
            return val
    return None


def gh_get(url: str, token: str | None) -> object:
    headers = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'jaguar-fetch-upv',
    }
    if token:
        headers['Authorization'] = f'Bearer {token}'
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode('utf-8'))


def fetch_metrics(usuario: str, exclude: set[str]) -> dict:
    token = load_token()
    exclude_lower = {x.lower() for x in exclude}
    now_str = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')

    try:
        user_info = gh_get(f'https://api.github.com/users/{usuario}', token)
        public_repos = int(user_info.get('public_repos', 0))
        followers = int(user_info.get('followers', 0))
    except Exception:
        public_repos = 0
        followers = 0

    repos = []
    try:
        repos = gh_get(
            f'https://api.github.com/users/{usuario}/repos?per_page=100&type=owner&sort=pushed',
            token,
        )
        if not isinstance(repos, list):
            repos = []
    except Exception:
        repos = []

    langs: Counter[str] = Counter()
    stars = 0
    active_repo = usuario
    non_excluded = [r for r in repos if str(r.get('name', '')).lower() not in exclude_lower]

    if non_excluded:
        # Usa la fecha real del último commit (preservada tras migraciones) en lugar del pushed_at de la subida inicial
        best_date = ''
        best_name = non_excluded[0].get('name', usuario)
        for r in non_excluded:
            rname = r.get('name', '')
            if len(rname) <= 2:
                continue
            try:
                commits = gh_get(f"https://api.github.com/repos/{usuario}/{rname}/commits?per_page=1", token)
                if isinstance(commits, list) and commits:
                    cdate = commits[0].get('commit', {}).get('committer', {}).get('date', '') or ''
                    if cdate > best_date:
                        best_date = cdate
                        best_name = rname
            except Exception:
                continue
        active_repo = best_name

    for r in non_excluded:
        stars += int(r.get('stargazers_count', 0))
        lang_url = r.get('languages_url')
        if not lang_url:
            continue
        try:
            ldata = gh_get(lang_url, token)
            if isinstance(ldata, dict):
                for k, v in ldata.items():
                    langs[k] += int(v)
        except Exception:
            continue

    total_bytes = sum(langs.values())
    top_langs: list[tuple[str, float]] = []
    if total_bytes > 0:
        for k, v in langs.most_common(5):
            top_langs.append((k, round(v * 100.0 / total_bytes, 1)))
    else:
        top_langs = [('Python', 40.0), ('JavaScript', 30.0), ('HTML', 15.0), ('CSS', 15.0)]

    return {
        'public_repos': public_repos or len(repos),
        'stars': stars,
        'followers': followers,
        'lang_count': len(langs),
        'active_repo': active_repo,
        'top_langs': top_langs,
        'synced_at': now_str,
    }


def clip_text(text: str, max_len: int) -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len - 1].rstrip() + '…'


def jaguar_polygons(t: dict[str, str]) -> str:
    """Jaguar geométrico simétrico original de la UPV (eje central x=184, y=82..282)."""
    return f'''    <g class="jaguar-fill">
      <!-- Orejas felinas anchas de Jaguar -->
      <polygon points="116,118 94,90 108,82 144,98" fill="{t['poly_hi']}" />
      <polygon points="252,118 274,90 260,82 224,98" fill="{t['poly_hi']}" />
      <polygon points="115,113 102,94 112,89 135,102" fill="{t['poly_dark']}" />
      <polygon points="253,113 266,94 256,89 233,102" fill="{t['poly_dark']}" />

      <!-- Corona y frente -->
      <polygon points="144,98 184,86 224,98 212,128 184,138 156,128" fill="{t['poly_mid']}" />
      <polygon points="164,104 184,94 204,104 184,126" fill="{t['poly_light']}" />

      <!-- Sienes y pómulos anchos de felino -->
      <polygon points="116,118 144,98 156,128 136,154 96,148" fill="{t['poly_hi']}" />
      <polygon points="252,118 224,98 212,128 232,154 272,148" fill="{t['poly_hi']}" />
      <polygon points="96,148 136,154 128,186 80,192" fill="{t['poly_mid']}" />
      <polygon points="272,148 232,154 240,186 288,192" fill="{t['poly_mid']}" />
      <polygon points="80,192 128,186 138,214 106,226" fill="{t['poly_dark']}" />
      <polygon points="288,192 240,186 230,214 262,226" fill="{t['poly_dark']}" />

      <!-- Cejas depredadoras -->
      <polygon points="136,154 156,128 184,138 168,162" fill="{t['poly_light']}" />
      <polygon points="232,154 212,128 184,138 200,162" fill="{t['poly_light']}" />

      <!-- Puente nasal -->
      <polygon points="168,162 184,138 200,162 196,204 184,210 172,204" fill="{t['poly_mid']}" />
      <polygon points="175,164 184,146 193,164 184,200" fill="{t['poly_hi']}" />

      <!-- Mejillas internas bajo ojos + cierre lateral del hocico -->
      <polygon points="128,186 168,162 172,204 138,214" fill="{t['poly_steel']}" />
      <polygon points="240,186 200,162 196,204 230,214" fill="{t['poly_steel']}" />
      <polygon points="106,226 128,186 138,214 112,224" fill="{t['poly_dark']}" />
      <polygon points="262,226 240,186 230,214 256,224" fill="{t['poly_dark']}" />
      <polygon points="126,240 162,244 160,274" fill="{t['poly_dark']}" />
      <polygon points="242,240 206,244 208,274" fill="{t['poly_dark']}" />

      <!-- Almohadillas del hocico -->
      <polygon points="138,214 172,204 174,224 162,244 126,240 112,224" fill="{t['poly_hi']}" />
      <polygon points="230,214 196,204 194,224 206,244 242,240 256,224" fill="{t['poly_hi']}" />

      <!-- Nariz y línea de boca (cierre limpio en modo claro y oscuro) -->
      <polygon points="162,244 174,222 184,227 194,222 206,244 184,235" fill="{t['nose']}" />
      <polygon points="164,204 184,199 204,204 194,222 184,227 174,222" fill="{t['nose']}" />

      <!-- Mandíbula / mentón angular -->
      <polygon points="138,242 162,244 184,234 206,244 230,242 208,274 184,284 160,274" fill="{t['poly_dark']}" />
      <polygon points="162,244 184,236 206,244 198,266 184,274 170,266" fill="{t['poly_mid']}" />

      <!-- Marcas geométricas de jaguar (rosetas en frente y mejillas) -->
      <polygon points="184,104 190,112 184,120 178,112" fill="{t['accent']}" opacity="0.85" />
      <polygon points="104,162 118,166 112,175 98,170" fill="{t['poly_dark']}" opacity="0.85" />
      <polygon points="264,162 250,166 256,175 270,170" fill="{t['poly_dark']}" opacity="0.85" />

      <!-- Ojos rasgados de Jaguar con brillo dorado -->
      <polygon points="122,160 162,166 154,180 128,176" fill="{t['eye_bg']}" />
      <polygon points="246,160 206,166 214,180 240,176" fill="{t['eye_bg']}" />
      <polygon class="jaguar-eye" points="130,165 156,169 150,176 133,173" fill="{t['eye']}" />
      <polygon class="jaguar-eye" points="238,165 212,169 218,176 235,173" fill="{t['eye']}" />
    </g>

    <!-- Trazo vectorial base + pulso luminoso continuo recorriendo el contorno del Jaguar -->
    <g fill="none" stroke-linejoin="round" stroke-linecap="round">
      <path stroke="{t['wire']}" stroke-width="1.35" opacity="0.72" d="M 184,86 L 144,98 L 108,82 L 94,90 L 116,118 L 96,148 L 80,192 L 106,226 L 126,240 L 160,274 L 184,284 L 208,274 L 242,240 L 262,226 L 288,192 L 272,148 L 252,118 L 274,90 L 260,82 L 224,98 Z" />
      <path class="jaguar-orbit" stroke="{t['accent']}" stroke-width="2.2" d="M 184,86 L 144,98 L 108,82 L 94,90 L 116,118 L 96,148 L 80,192 L 106,226 L 126,240 L 160,274 L 184,284 L 208,274 L 242,240 L 262,226 L 288,192 L 272,148 L 252,118 L 274,90 L 260,82 L 224,98 Z" />
      <path stroke="{t['wire']}" stroke-width="1" opacity="0.45" d="M 144,98 L 156,128 L 184,138 L 212,128 L 224,98 M 156,128 L 168,162 L 172,204 L 184,210 L 196,204 L 200,162 L 212,128 M 136,154 L 168,162 M 232,154 L 200,162 M 138,214 L 172,204 M 230,214 L 196,204 M 162,244 L 184,234 L 206,244" />
    </g>'''


def render_svg(cfg: dict, metrics: dict, theme_name: str) -> str:
    t = THEMES[theme_name]
    user = escape(cfg['usuario'])
    user_lower = escape(cfg['usuario'].lower())
    nombre = escape(clip_text(cfg['nombre'], 56))
    inst = escape(clip_text(cfg['institucion'], 56))
    degree = escape(clip_text(f"{cfg['carrera']} · {cfg['modalidad']} — {cfg['programa']}", 56))
    focus = escape(clip_text(cfg['enfoque'], 56))
    stack = escape(clip_text(cfg['stack'], 56))
    status = escape(clip_text(cfg.get('nota_estado', 'activo en GitHub'), 56))
    campus = escape(cfg['campus'])
    ciudad = escape(cfg['ciudad'].upper())

    repo_parts = [f"{metrics['public_repos']} públicos"]
    if metrics.get('lang_count', 0) > 0:
        repo_parts.append(f"{metrics['lang_count']} lenguajes")
    if metrics['stars'] > 0:
        repo_parts.append(f"{metrics['stars']} stars")
    if metrics['followers'] > 0:
        repo_parts.append(f"{metrics['followers']} seguidores")
    repos_line = escape(' · '.join(repo_parts))
    active_line = escape(clip_text(f"{cfg['usuario']}/{metrics['active_repo']}", 46))
    synced = escape(metrics['synced_at'])

    # Barra segmentada de lenguajes reales (x=496..946 -> ancho total 450px)
    bar_x = 496.0
    bar_y = 331.0
    bar_w = 450.0
    bar_h = 10.0
    top_langs = metrics['top_langs']
    pct_sum = sum(p for _, p in top_langs) or 100.0

    bar_rects = []
    legend_items = []
    cur_x = bar_x
    leg_x = 390.0
    for idx, (lang, pct) in enumerate(top_langs):
        seg_w = round((pct / pct_sum) * bar_w, 1)
        if idx == len(top_langs) - 1:
            seg_w = round(max(2.0, (bar_x + bar_w) - cur_x), 1)
        color = LANG_COLORS.get(lang, LANG_COLORS['Other'])
        bar_rects.append(
            f'      <rect class="lang-seg" x="{cur_x:.1f}" y="{bar_y:.1f}" width="{seg_w:.1f}" height="{bar_h:.1f}" fill="{color}" />'
        )
        cur_x += seg_w

        short_lang = 'JS' if lang == 'JavaScript' else ('TS' if lang == 'TypeScript' else lang)
        lbl = f'{short_lang} {pct:.1f}%'
        if leg_x + len(lbl) * 7.2 + 20 <= 956:
            legend_items.append(
                f'    <rect x="{leg_x:.1f}" y="355" width="8" height="8" rx="1.5" fill="{color}" />\n'
                f'    <text x="{leg_x + 12:.1f}" y="363" fill="{t["muted"]}" font-size="11">{escape(lbl)}</text>'
            )
            leg_x += len(lbl) * 7.1 + 26

    swatches = []
    for i, sw in enumerate(PALETTE_SWATCHES):
        sx = 34 + i * 24
        swatches.append(f'    <rect x="{sx}" y="400" width="18" height="12" rx="2" fill="{sw}" />')

    rows = [
        ('user', nombre, 136, '0.15s', t['ink']),
        ('school', inst, 159, '0.25s', t['ink']),
        ('degree', degree, 182, '0.35s', t['accent']),
        ('focus', focus, 205, '0.45s', t['ink']),
        ('stack', stack, 228, '0.55s', t['muted']),
        ('status', status, 251, '0.65s', t['muted']),
    ]
    rows_svg = '\n'.join(
        f'''    <g class="row" style="animation-delay:{delay}">
      <text x="390" y="{y}" fill="{t['key']}" font-size="12.5" font-weight="700">{k}</text>
      <text x="478" y="{y}" fill="{t['dim']}" font-size="12.5">:</text>
      <text x="496" y="{y}" fill="{val_fill}" font-size="12.5">{v}</text>
    </g>'''
        for k, v, y, delay, val_fill in rows
    )

    pulse_path = 'M 390,406 L 456,406 L 468,396 L 480,416 L 492,400 L 502,406 L 610,406 L 622,394 L 634,418 L 646,399 L 656,406 L 772,406'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 432" width="980" height="432" role="img" aria-label="jaguar-fetch UPV terminal para {user}">
  <style>
    text {{
      font-family: ui-monospace, 'SFMono-Regular', 'JetBrains Mono', 'Cascadia Code', Menlo, Consolas, monospace;
    }}
    .cursor {{
      animation: blink 1.05s step-end infinite;
    }}
    .live-dot {{
      animation: live-pulse 2.2s ease-in-out infinite;
    }}
    .jaguar-orbit {{
      stroke-dasharray: 85 950;
      stroke-dashoffset: 1035;
      animation: trace-orbit 4.8s linear infinite;
    }}
    .jaguar-eye {{
      animation: eye-glint 3.2s ease-in-out infinite;
    }}
    @keyframes blink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes live-pulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.25; }}
    }}
    @keyframes trace-orbit {{
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes eye-glint {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.62; }}
    }}
  </style>

  <defs>
    <clipPath id="win-clip-{theme_name}">
      <rect x="0.5" y="0.5" width="979" height="431" rx="8" />
    </clipPath>
    <clipPath id="bar-clip-{theme_name}">
      <rect x="496" y="331" width="450" height="10" rx="3" />
    </clipPath>
  </defs>

  <g clip-path="url(#win-clip-{theme_name})">
    <!-- Fondo terminal -->
    <rect x="0" y="0" width="980" height="432" fill="{t['bg']}" />

    <!-- Barra superior de terminal -->
    <rect x="0" y="0" width="980" height="34" fill="{t['chrome']}" />
    <line x1="0" y1="34" x2="980" y2="34" stroke="{t['border']}" stroke-width="1" />

    <!-- Controles sobrios monocromáticos (sin clichés arcoíris) -->
    <circle cx="22" cy="17" r="4.5" fill="none" stroke="{t['dim']}" stroke-width="1.4" />
    <circle cx="38" cy="17" r="4.5" fill="none" stroke="{t['dim']}" stroke-width="1.4" />
    <circle cx="54" cy="17" r="4.5" fill="{t['key']}" />

    <text x="76" y="21" fill="{t['muted']}" font-size="11.5" font-weight="600">{user_lower}@upv-tecnotam: ~/jaguar-fetch</text>

    <!-- Indicador LIVE -->
    <circle class="live-dot" cx="848" cy="17" r="3.8" fill="{t['live']}" />
    <text x="859" y="21" fill="{t['muted']}" font-size="10.5" font-weight="700" letter-spacing="1.2">LIVE · UPV</text>

    <!-- Línea de comando -->
    <text x="24" y="60" fill="{t['prompt']}" font-size="13" font-weight="700">❯</text>
    <text x="40" y="60" fill="{t['ink']}" font-size="13">jaguar-fetch --campus tecnotam --live</text>
    <rect class="cursor" x="342" y="48.5" width="8" height="14" rx="1" fill="{t['accent']}" />

    <!-- Panel izquierdo: Jaguar geométrico UPV -->
{jaguar_polygons(t)}

    <!-- Sello institucional bajo el Jaguar -->
    <text x="184" y="314" text-anchor="middle" fill="{t['ink']}" font-size="13.5" font-weight="700" letter-spacing="4">JAGUARES // UPV</text>
    <text x="184" y="335" text-anchor="middle" fill="{t['accent']}" font-size="10.5" font-weight="600" letter-spacing="0.8">{campus}</text>
    <text x="184" y="353" text-anchor="middle" fill="{t['muted']}" font-size="10" letter-spacing="1.8">{ciudad}</text>

    <!-- Separador vertical punteado -->
    <line x1="368" y1="78" x2="368" y2="374" stroke="{t['sep']}" stroke-width="1" stroke-dasharray="3 4" />

    <!-- Encabezado derecho neofetch -->
    <text x="390" y="96" fill="{t['prompt']}" font-size="15" font-weight="700">{user}</text>
    <text x="{390 + len(cfg['usuario']) * 9.3:.1f}" y="96" fill="{t['muted']}" font-size="15">@upv.edu.mx</text>
    <line x1="390" y1="108" x2="950" y2="108" stroke="{t['sep']}" stroke-width="1" />

    <!-- Filas de perfil -->
{rows_svg}

    <!-- Separador telemetría en vivo -->
    <text x="390" y="276" fill="{t['dim']}" font-size="10.5" font-weight="700" letter-spacing="1.4">── LIVE TELEMETRY (GITHUB ACTIONS)</text>
    <line x1="654" y1="272.5" x2="950" y2="272.5" stroke="{t['sep']}" stroke-width="1" />

    <g class="row" style="animation-delay:0.75s">
      <text x="390" y="299" fill="{t['key']}" font-size="12.5" font-weight="700">repos</text>
      <text x="478" y="299" fill="{t['dim']}" font-size="12.5">:</text>
      <text x="496" y="299" fill="{t['ink']}" font-size="12.5">{repos_line}</text>
    </g>

    <g class="row" style="animation-delay:0.85s">
      <text x="390" y="320" fill="{t['key']}" font-size="12.5" font-weight="700">active</text>
      <text x="478" y="320" fill="{t['dim']}" font-size="12.5">:</text>
      <text x="496" y="320" fill="{t['accent']}" font-size="12.5" font-weight="600">{active_line}</text>
    </g>

    <text x="390" y="340" fill="{t['key']}" font-size="12.5" font-weight="700">langs</text>
    <text x="478" y="340" fill="{t['dim']}" font-size="12.5">:</text>
    <rect x="496" y="331" width="450" height="10" rx="3" fill="{t['bar_bg']}" />
    <g clip-path="url(#bar-clip-{theme_name})">
      <g class="bar-wrap">
{chr(10).join(bar_rects)}
      </g>
    </g>

    <!-- Leyenda de lenguajes reales -->
{chr(10).join(legend_items)}

    <!-- Barra inferior: paleta UPV + pulso de red animado (SMIL animateMotion) -->
    <line x1="0" y1="384" x2="980" y2="384" stroke="{t['border']}" stroke-width="1" />
    <rect x="0" y="385" width="980" height="47" fill="{t['panel']}" />

{chr(10).join(swatches)}
    <text x="234" y="410" fill="{t['dim']}" font-size="10" font-weight="700" letter-spacing="1.2">UPV · PALETTE</text>

    <!-- Traza de señal de red con paquete viajando en bucle -->
    <path id="net-trace-{theme_name}" d="{pulse_path}" fill="none" stroke="{t['trace']}" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" />
    <circle r="3.2" fill="{t['packet']}">
      <animateMotion dur="3.4s" repeatCount="indefinite" path="{pulse_path}" />
    </circle>

    <text x="952" y="410" text-anchor="end" fill="{t['muted']}" font-size="10.5">sync: {synced}</text>
  </g>

  <rect x="0.5" y="0.5" width="979" height="431" rx="8" fill="none" stroke="{t['border']}" stroke-width="1" />
</svg>
'''


def main() -> None:
    cfg = json.loads((ROOT / 'perfil.json').read_text(encoding='utf-8'))
    exclude = set(cfg.get('excluir_repos', []))
    metrics = fetch_metrics(cfg['usuario'], exclude)

    out_dir = ROOT / 'assets'
    out_dir.mkdir(parents=True, exist_ok=True)
    for theme in ('dark', 'light'):
        svg = render_svg(cfg, metrics, theme)
        (out_dir / f'jaguar-fetch-{theme}.svg').write_text(svg, encoding='utf-8')

    print(json.dumps({'ok': True, 'usuario': cfg['usuario'], 'metrics': metrics}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
