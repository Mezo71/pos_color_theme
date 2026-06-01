# -*- coding: utf-8 -*-
{
    "name": "POS Color Theme",
    "version": "18.0.1.0.0",
    "category": "Point of Sale",
    "summary": "Configure the main POS app colors per POS configuration",
    "description": """
POS Color Theme
===============

This module lets each POS configuration define a main color theme for the
POS frontend. It changes low-risk visual surfaces such as the POS header,
primary buttons, selected states, and accent highlights.
    """,
    "author": "7.z",
    "website": "",
    "support": "hamzaturki77@gmail.com",
    "price": 19.00,
    "currency": "USD",
    "depends": ["point_of_sale"],
    "data": [
        "views/res_config_settings_views.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "pos_color_theme/static/src/css/pos_color_theme_settings.css",
        ],
        "point_of_sale._assets_pos": [
            "pos_color_theme/static/src/css/pos_color_theme.css",
            "pos_color_theme/static/src/js/pos_color_theme.js",
        ],
    },
    "images": [
        "static/description/banner.svg",
        "static/description/before_after.svg",
        "static/description/settings_palette.svg",
        "static/description/pos_result.svg",
    ],
    "license": "OPL-1",
    "installable": True,
    "application": False,
    "auto_install": False,
}
