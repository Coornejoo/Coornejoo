# Plantilla abierta `jaguar-fetch` — Comunidad UPV

Terminal viva en **SVG puro animado (CSS + SMIL)** con el **Jaguar geométrico de la Universidad Politécnica de Victoria (UPV)**, paleta oficial púrpura/acero, modo claro y oscuro automáticos, y **telemetría real actualizada todos los días por GitHub Actions**.

- **Sin `vercel.app` ni servicios externos caídos:** los SVGs se compilan dentro de tu propio repositorio.
- **Sin `foreignObject`:** SVG 100% compatible con Chrome, Firefox, Edge, Safari, iOS y Android.
- **Cero secretos o tokens por configurar:** usa el `GITHUB_TOKEN` integrado de GitHub Actions y Python 3 estándar sin instalar librerías.

---

## Cómo tenerlo en tu perfil en 3 pasos

### 1. Haz Fork y renómbralo a tu usuario
Haz **Fork** de este repositorio y ponle exactamente **tu nombre de usuario de GitHub** como nombre del repositorio (por ejemplo `TuUsuario/TuUsuario`), dejándolo público.

### 2. Edita un solo archivo: `perfil.json`
Cambia tus datos en [`perfil.json`](perfil.json) y guarda el commit en `main`:

```json
{
  "usuario": "TuUsuario",
  "nombre": "Tu Nombre Completo",
  "carrera": "ITIID",
  "programa": "Ing. en TI e Innovación Digital",
  "modalidad": "BIS",
  "institucion": "Universidad Politécnica de Victoria (UPV)",
  "campus": "TECNOTAM · 23.7294°N 99.0764°W",
  "ciudad": "Ciudad Victoria, Tamaulipas",
  "enfoque": "Desarrollo · Redes · Datos · Cloud",
  "stack": "Python · JavaScript · SQL · Git · Linux",
  "cuenta_anterior": "",
  "nota_estado": "disponible para proyectos y estadías",
  "excluir_repos": ["TuUsuario"]
}
```

Siglas sugeridas por programa UPV:
- `ITIID` — Ing. en TI e Innovación Digital
- `ISA` — Ing. en Sistemas Automotrices
- `IM` — Ing. en Mecatrónica
- `IMA` — Ing. en Manufactura Avanzada
- `LAyGE` — Lic. en Administración y Gestión Empresarial (PyMES)
- `LCIA` — Lic. en Comercio Internacional y Aduanas

### 3. Activa GitHub Actions
Entra a la pestaña **Actions** de tu fork, habilita los workflows y ejecuta **Actualizar jaguar-fetch UPV** (o simplemente guarda tu cambio en `perfil.json`). En ~10 segundos regenerará `assets/jaguar-fetch-dark.svg` y `assets/jaguar-fetch-light.svg` con tus repos y lenguajes reales, y los actualizará cada día automáticamente.

*(Opcional: también puedes correr `python3 scripts/generar_jaguar_fetch.py` localmente antes de subir.)*

Uso libre y modificable para estudiantes, docentes y egresados de la UPV.
