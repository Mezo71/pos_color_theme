# -*- coding: utf-8 -*-

from odoo import fields, models

from .pos_config import POS_THEME_PALETTE_SELECTION, get_pos_theme_palette_values


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    pos_theme_enabled = fields.Boolean(
        related="pos_config_id.pos_theme_enabled",
        readonly=False,
    )
    pos_theme_palette = fields.Selection(
        selection=POS_THEME_PALETTE_SELECTION,
        related="pos_config_id.pos_theme_palette",
        readonly=False,
    )
    pos_theme_primary_color = fields.Char(
        related="pos_config_id.pos_theme_primary_color",
        readonly=False,
    )
    pos_theme_secondary_color = fields.Char(
        related="pos_config_id.pos_theme_secondary_color",
        readonly=False,
    )
    pos_theme_text_color = fields.Char(
        related="pos_config_id.pos_theme_text_color",
        readonly=False,
    )

    def _apply_pos_theme_palette(self):
        for settings in self:
            values = get_pos_theme_palette_values(settings.pos_theme_palette)
            settings.pos_theme_primary_color = values["pos_theme_primary_color"]
            settings.pos_theme_secondary_color = values["pos_theme_secondary_color"]
            settings.pos_theme_text_color = values["pos_theme_text_color"]

    def set_values(self):
        self._apply_pos_theme_palette()
        return super().set_values()
