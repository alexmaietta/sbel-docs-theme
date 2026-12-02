from __future__ import annotations

import copy
from pathlib import Path

import yaml
from mkdocs.config import config_options as c
from mkdocs.config.base import Config
from mkdocs.exceptions import PluginError
from mkdocs.plugins import BasePlugin

PACKAGE = Path(__file__).parent
TEMPLATES = PACKAGE / "templates"
DATA = PACKAGE / "sbel.yml"
MATERIAL_FAVICON = "assets/images/favicon.png"
FAVICON = "assets/sbel/favicon-32.png"
BASE_STYLE = "assets/sbel/base.css"
BRAND_STYLE = "assets/sbel/sbel.css"


def normalize(url: str | None) -> str:
    if not url:
        return ""
    url = url.strip().lower().rstrip("/")
    for prefix in ("https://", "http://"):
        if url.startswith(prefix):
            url = url[len(prefix):]
    return url.removesuffix(".git")


def merge(base: dict, override: dict | None) -> dict:
    result = copy.deepcopy(base)
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = merge(result[key], value)
        else:
            result[key] = copy.deepcopy(value)
    return result


def load_lab() -> dict:
    with DATA.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


class SbelConfig(Config):
    base = c.Type(bool, default=True)
    more = c.Type(bool, default=True)
    social = c.Type(bool, default=True)


class SbelPlugin(BasePlugin[SbelConfig]):
    def on_config(self, config):
        theme = config.theme
        if theme.name != "material":
            raise PluginError("The sbel plugin needs theme.name set to material")

        position = 1 if getattr(theme, "_custom_dir", None) else 0
        theme.dirs.insert(position, str(TEMPLATES))

        if theme["favicon"] == MATERIAL_FAVICON:
            theme["favicon"] = FAVICON

        styles = [BASE_STYLE, BRAND_STYLE] if self.config.base else [BRAND_STYLE]
        config.extra_css[:0] = [s for s in styles if s not in config.extra_css]

        lab = merge(load_lab(), config.extra.get("sbel"))
        own = {normalize(config.repo_url), normalize(config.site_url)} - {""}
        projects = lab.get("projects") or []
        if self.config.more:
            lab["projects"] = [
                p for p in projects
                if not own & {normalize(p.get("url")), normalize(p.get("repo")), normalize(p.get("docs"))}
            ]
        else:
            lab["projects"] = []

        social = list(config.extra.get("social") or [])
        if self.config.social:
            links = {normalize(s.get("link")) for s in social}
            social += [s for s in lab.get("social") or [] if normalize(s.get("link")) not in links]

        config.extra["sbel"] = lab
        config.extra["social"] = social
        return config
