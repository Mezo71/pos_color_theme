# -*- coding: utf-8 -*-

import re

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


HEX_COLOR_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")

POS_THEME_PALETTES = {
    "teal_blue": {
        "label": "Soft Teal + Sky",
        "primary": "#175C56",
        "secondary": "#4C8FD9",
        "text": "#FFFFFF",
    },
    "navy_cyan": {
        "label": "Deep Navy + Aqua",
        "primary": "#263D63",
        "secondary": "#4FA6A8",
        "text": "#FFFFFF",
    },
    "slate_emerald": {
        "label": "Charcoal + Mint",
        "primary": "#2F3E46",
        "secondary": "#52A884",
        "text": "#FFFFFF",
    },
    "indigo_violet": {
        "label": "Indigo + Lavender",
        "primary": "#45416D",
        "secondary": "#8B7CC3",
        "text": "#FFFFFF",
    },
    "green_lime": {
        "label": "Forest + Sage",
        "primary": "#315C45",
        "secondary": "#8FAE69",
        "text": "#FFFFFF",
    },
    "rose_amber": {
        "label": "Plum + Warm Sand",
        "primary": "#5E4B56",
        "secondary": "#C6A15B",
        "text": "#FFFFFF",
    },
}

POS_THEME_PALETTE_SELECTION = [
    (key, palette["label"]) for key, palette in POS_THEME_PALETTES.items()
]


def get_pos_theme_palette_values(palette_key):
    palette = POS_THEME_PALETTES.get(palette_key) or POS_THEME_PALETTES["teal_blue"]
    return {
        "pos_theme_primary_color": palette["primary"],
        "pos_theme_secondary_color": palette["secondary"],
        "pos_theme_text_color": palette["text"],
    }


class PosConfig(models.Model):
    _inherit = "pos.config"

    pos_theme_enabled = fields.Boolean(
        string="Enable POS Color Theme",
        help="Apply the configured colors to the POS frontend for this POS configuration.",
    )
    pos_theme_palette = fields.Selection(
        selection=POS_THEME_PALETTE_SELECTION,
        string="POS Color Palette",
        default="teal_blue",
        required=True,
        help="Choose a ready-made palette with a main color and matching subcolor.",
    )
    pos_theme_primary_color = fields.Char(
        string="Primary POS Color",
        default="#175C56",
        help="Main POS color in #RRGGBB format. Example: #175C56.",
    )
    pos_theme_secondary_color = fields.Char(
        string="Secondary POS Color",
        default="#4C8FD9",
        help="Accent/highlight color in #RRGGBB format. Example: #4C8FD9.",
    )
    pos_theme_text_color = fields.Char(
        string="POS Text Color",
        default="#FFFFFF",
        help="Text color used on themed buttons and header areas in #RRGGBB format.",
    )

    @api.onchange("pos_theme_palette")
    def _onchange_pos_theme_palette(self):
        for config in self:
            values = get_pos_theme_palette_values(config.pos_theme_palette)
            config.pos_theme_primary_color = values["pos_theme_primary_color"]
            config.pos_theme_secondary_color = values["pos_theme_secondary_color"]
            config.pos_theme_text_color = values["pos_theme_text_color"]

    @api.constrains(
        "pos_theme_primary_color",
        "pos_theme_secondary_color",
        "pos_theme_text_color",
    )
    def _check_pos_theme_colors(self):
        for config in self:
            for field_name in (
                "pos_theme_primary_color",
                "pos_theme_secondary_color",
                "pos_theme_text_color",
            ):
                value = (config[field_name] or "").strip()
                if value and not HEX_COLOR_RE.match(value):
                    raise ValidationError(
                        _("%(field)s must be a valid hex color like #175C56.")
                        % {"field": config._fields[field_name].string}
                    )

    def _normalize_pos_theme_color_values(self, vals):
        for field_name in (
            "pos_theme_primary_color",
            "pos_theme_secondary_color",
            "pos_theme_text_color",
        ):
            if field_name in vals and isinstance(vals[field_name], str):
                vals[field_name] = vals[field_name].strip().upper()
        return vals

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("pos_theme_palette"):
                for field_name, value in get_pos_theme_palette_values(
                    vals["pos_theme_palette"]
                ).items():
                    vals.setdefault(field_name, value)
            self._normalize_pos_theme_color_values(vals)
        return super().create(vals_list)

    def write(self, vals):
        if vals.get("pos_theme_palette"):
            palette_values = get_pos_theme_palette_values(vals["pos_theme_palette"])
            for field_name, value in palette_values.items():
                vals.setdefault(field_name, value)
        return super().write(self._normalize_pos_theme_color_values(vals))
