# POS Color Theme

Odoo 18 addon that lets each POS configuration define a simple color theme for
the POS frontend.

## Usage

### Odoo.sh

1. Commit the complete `Custom Modules/pos_color_theme` folder to the Odoo.sh
   Git repository.
2. Push the branch and wait for the Odoo.sh build to finish.
3. Update the Apps list and install `POS Color Theme`.
4. Go to POS settings, select a POS configuration, and enable `POS Color Theme`.
5. Choose a palette. Each palette includes a main color and a matching subcolor.
6. Save, then reload the POS session.

Odoo.sh automatically detects addon folders inside the repository, including
addons grouped under category folders such as `Custom Modules`.

### Local Odoo

Add `Custom Modules` to the Odoo addons path, update the Apps list, and install
`POS Color Theme`.

The module changes only main theme surfaces such as headers, primary buttons,
selected states, and accent highlights.

No extra Python package, system package, CDN, or build step is required.

## Selling On Odoo Apps

The manifest is prepared for a paid proprietary app:

- License: `OPL-1`
- Price: `19.00`
- Currency: `USD`
- Author: `7.z`
- Public app description: `static/description/index.html`

Support email: `hamzaturki77@gmail.com`

## Available Palettes

- Soft Teal + Sky
- Deep Navy + Aqua
- Charcoal + Mint
- Indigo + Lavender
- Forest + Sage
- Plum + Warm Sand
