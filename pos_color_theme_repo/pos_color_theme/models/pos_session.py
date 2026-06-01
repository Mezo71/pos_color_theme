# -*- coding: utf-8 -*-

from odoo import models


class PosSession(models.Model):
    _inherit = "pos.session"

    def _loader_params_pos_config(self):
        res = super()._loader_params_pos_config()
        fields_list = res.setdefault("search_params", {}).setdefault("fields", [])
        for field_name in (
            "pos_theme_enabled",
            "pos_theme_palette",
            "pos_theme_primary_color",
            "pos_theme_secondary_color",
            "pos_theme_text_color",
        ):
            if field_name not in fields_list:
                fields_list.append(field_name)
        return res
