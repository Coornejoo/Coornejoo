# Plantilla Editorial UPV para Perfiles de GitHub

Kit abierto con identidad visual de la **Universidad Politécnica de Victoria (UPV)** pensado para estudiantes y egresados que buscan un perfil sobrio, universitario y propio — sin generadores genéricos ni servicios externos que se caen.

- **Paleta institucional:** morado UPV `#531458`, dorado `#A97C3E`, marfil `#FAF7F2` (modo claro) y obsidiana cálida `#130F16` con oro `#C89B54` (modo oscuro).
- **Adaptación automática:** todos los SVGs tienen variante `light` y `dark` mediante `<picture>` nativo de GitHub.
- **Sin dependencias externas:** los archivos `.svg` viven dentro de tu propio repositorio y el script personalizador usa solo la biblioteca estándar de Python 3.

---

## Vista previa de la plantilla

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg" />
  <img src="assets/banner-light.svg" width="100%" alt="Vista previa de banner Editorial UPV" />
</picture>

<br />

### Badges de carreras UPV incluidos

| Programa | Badge | Archivo |
| :--- | :---: | :--- |
| Ing. en Tecnologías de la Información e Innovación Digital | ![UPV ITIID](assets/badges/upv-itiid.svg) | `assets/badges/upv-itiid.svg` |
| Ing. en Sistemas Automotrices | ![UPV ISA](assets/badges/upv-isa.svg) | `assets/badges/upv-isa.svg` |
| Ing. en Mecatrónica | ![UPV IM](assets/badges/upv-im.svg) | `assets/badges/upv-im.svg` |
| Ing. en Manufactura Avanzada | ![UPV IMA](assets/badges/upv-ima.svg) | `assets/badges/upv-ima.svg` |
| Lic. en Administración y Gestión Empresarial (PyMES) | ![UPV PyMES](assets/badges/upv-pymes.svg) | `assets/badges/upv-pymes.svg` |
| Lic. en Comercio Internacional y Aduanas | ![UPV Comercio](assets/badges/upv-comercio.svg) | `assets/badges/upv-comercio.svg` |
| Modelo Bilingüe Internacional y Sustentable | ![Modelo BIS](assets/badges/upv-bis.svg) | `assets/badges/upv-bis.svg` |

---

## Cómo usarla en 3 pasos

### 1. Crea tu repositorio de perfil en GitHub
Crea un repositorio público con el **mismo nombre exacto que tu usuario de GitHub** (por ejemplo `TuUsuario/TuUsuario`).

### 2. Genera o edita tus SVGs

**Opción A — En un comando con Python 3 (recomendado):**

```bash
python3 plantilla-upv/personalizar.py \
  --nombre "Tu Nombre Completo" \
  --usuario "TuUsuario" \
  --carrera "ITIID" \
  --programa "Ingeniería en Tecnologías de la Información" \
  --enfoque "Desarrollo de Software · Redes · Cloud · Datos" \
  --modalidad "BIS" \
  --salida "assets/upv"
```

**Opción B — Sin Python (edición directa):**
Copia la carpeta `plantilla-upv/assets/` a `assets/upv/` en tu repo, abre `banner-light.svg` y `banner-dark.svg` en cualquier editor de texto y sustituye `Tu Nombre Completo`, `@TuUsuario`, `ITIID` y la línea de enfoque.

### 3. Copia el README base y súbelo
Copia [`README-PLANTILLA.md`](README-PLANTILLA.md) a la raíz de tu repositorio como `README.md`, completa tus secciones (proyectos, stack y enlaces) y haz `git push` a `main`.

---

## Tokens de color de referencia

| Rol | Modo claro | Modo oscuro |
| :--- | :--- | :--- |
| Lienzo | `#FAF7F2` | `#130F16` |
| Superficie placa | `#F2ECE2` | `#1C1621` |
| Borde / filete | `#DED4C5` | `#34283C` |
| Morado UPV | `#531458` | `#6E1F75` |
| Dorado UPV | `#A97C3E` | `#C89B54` |
| Texto principal | `#1C171E` | `#F5EFE6` |
| Texto secundario | `#5C5160` | `#B7A9BC` |

Libre de uso y modificación para cualquier estudiante, docente o egresado de la UPV.
