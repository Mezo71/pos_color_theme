/** @odoo-module */

import { PosStore } from "@point_of_sale/app/store/pos_store";
import { patch } from "@web/core/utils/patch";

const DEFAULT_THEME = {
    primary: "#175C56",
    secondary: "#4C8FD9",
    text: "#FFFFFF",
};

const PALETTES = {
    teal_blue: DEFAULT_THEME,
    navy_cyan: {
        primary: "#263D63",
        secondary: "#4FA6A8",
        text: "#FFFFFF",
    },
    slate_emerald: {
        primary: "#2F3E46",
        secondary: "#52A884",
        text: "#FFFFFF",
    },
    indigo_violet: {
        primary: "#45416D",
        secondary: "#8B7CC3",
        text: "#FFFFFF",
    },
    green_lime: {
        primary: "#315C45",
        secondary: "#8FAE69",
        text: "#FFFFFF",
    },
    rose_amber: {
        primary: "#5E4B56",
        secondary: "#C6A15B",
        text: "#FFFFFF",
    },
};

function isHexColor(value) {
    return typeof value === "string" && /^#[0-9A-Fa-f]{6}$/.test(value.trim());
}

function cleanColor(value, fallback) {
    return isHexColor(value) ? value.trim().toUpperCase() : fallback;
}

function applyPosColorTheme(config) {
    const enabled = Boolean(config?.pos_theme_enabled);
    const palette = PALETTES[config?.pos_theme_palette] || DEFAULT_THEME;
    const root = document.documentElement;
    const body = document.body;

    root.classList.toggle("pos-color-theme-enabled", enabled);
    if (body) {
        body.classList.toggle("pos-color-theme-enabled", enabled);
    }

    root.style.setProperty(
        "--pos-theme-primary",
        cleanColor(config?.pos_theme_primary_color, palette.primary)
    );
    root.style.setProperty(
        "--pos-theme-secondary",
        cleanColor(config?.pos_theme_secondary_color, palette.secondary)
    );
    root.style.setProperty(
        "--pos-theme-text",
        cleanColor(config?.pos_theme_text_color, palette.text)
    );
}

patch(PosStore.prototype, {
    async setup(...args) {
        await super.setup(...args);
        applyPosColorTheme(this.config);
    },

    async afterProcessServerData(...args) {
        if (super.afterProcessServerData) {
            await super.afterProcessServerData(...args);
        }
        applyPosColorTheme(this.config);
    },
});
