#!/usr/bin/env python3
"""Declarative YAML-driven Homelab & Multi-VPS SVG Topology Generator.

Generates a clean, dark-mode SVG architecture diagram from an inventory YAML file,
with optional --redact mode that replaces sensitive domains/IPs with safe placeholders.
"""

from __future__ import annotations

import argparse
from html import escape
from pathlib import Path
from typing import Any
import yaml

try:
    import icons as icon_lib
except ImportError:
    icon_lib = None


TIER_COLORS = [
    "#38bdf8",  # cyan
    "#34d399",  # emerald
    "#a78bfa",  # violet
    "#f59e0b",  # amber
    "#fb7185",  # rose
]


def redact_text(text: str, rules: list[dict[str, str]], enabled: bool) -> str:
    if not enabled:
        return text
    out = text
    for rule in rules:
        src = rule.get("match", "")
        dst = rule.get("replace", "[REDACTED]")
        if src:
            out = out.replace(src, dst)
    return out


def render_svg(inv: dict[str, Any], redact: bool = False) -> str:
    meta = inv.get("meta", {})
    redactions = inv.get("redactions", [])
    tiers = inv.get("tiers", [])

    def r(s: Any) -> str:
        return escape(redact_text(str(s), redactions, redact))

    width = 1400
    pad_x = 48
    card_w = 290
    card_h = 112
    gap_x = 24
    cols = 4
    y = 110

    body: list[str] = []

    # Header
    title = r(meta.get("title", "Homelab & Cloud Fleet Topology"))
    subtitle = r(meta.get("subtitle", "Declarative Infrastructure Map"))
    badge = "PUBLIC REDACTED" if redact else "FULL INVENTORY"
    badge_color = "#34d399" if redact else "#38bdf8"

    body.append(
        f'<text x="{pad_x}" y="48" fill="#f8fafc" font-size="26" font-weight="700" '
        f'font-family="Inter,system-ui,-apple-system,sans-serif">{title}</text>'
    )
    body.append(
        f'<text x="{pad_x}" y="74" fill="#94a3b8" font-size="13" '
        f'font-family="Inter,system-ui,-apple-system,sans-serif">{subtitle}</text>'
    )
    body.append(
        f'<rect x="{width - pad_x - 150}" y="30" width="150" height="28" rx="14" '
        f'fill="{badge_color}" fill-opacity="0.16" stroke="{badge_color}" stroke-width="1"/>'
        f'<text x="{width - pad_x - 75}" y="48" text-anchor="middle" fill="{badge_color}" '
        f'font-size="11" font-weight="600" font-family="ui-monospace,monospace">{badge}</text>'
    )

    for t_idx, tier in enumerate(tiers):
        color = tier.get("color") or TIER_COLORS[t_idx % len(TIER_COLORS)]
        nodes = tier.get("nodes", [])
        rows = max(1, (len(nodes) + cols - 1) // cols)
        band_h = 54 + rows * (card_h + 18) + 12

        body.append(
            f'<rect x="{pad_x}" y="{y}" width="{width - 2 * pad_x}" height="{band_h}" rx="14" '
            f'fill="#0f172a" stroke="{color}" stroke-opacity="0.35" stroke-width="1.2"/>'
        )
        body.append(
            f'<text x="{pad_x + 18}" y="{y + 28}" fill="{color}" font-size="13" font-weight="700" '
            f'font-family="ui-monospace,monospace">{r(tier.get("name", f"TIER {t_idx + 1}"))}</text>'
        )

        for n_idx, node in enumerate(nodes):
            col = n_idx % cols
            row = n_idx // cols
            nx = pad_x + 18 + col * (card_w + gap_x)
            ny = y + 46 + row * (card_h + 18)

            body.append(
                f'<rect x="{nx}" y="{ny}" width="{card_w}" height="{card_h}" rx="10" '
                f'fill="#1e293b" stroke="#334155" stroke-width="1"/>'
            )
            body.append(
                f'<rect x="{nx}" y="{ny}" width="4" height="{card_h}" rx="2" fill="{color}"/>'
            )
            body.append(
                f'<text x="{nx + 16}" y="{ny + 28}" fill="#f8fafc" font-size="14" font-weight="600" '
                f'font-family="Inter,system-ui,sans-serif">{r(node.get("name", "node"))}</text>'
            )
            body.append(
                f'<text x="{nx + 16}" y="{ny + 48}" fill="#94a3b8" font-size="11.5" '
                f'font-family="ui-monospace,monospace">{r(node.get("address", ""))}</text>'
            )
            body.append(
                f'<text x="{nx + 16}" y="{ny + 70}" fill="#cbd5e1" font-size="11.5" '
                f'font-family="Inter,system-ui,sans-serif">{r(node.get("role", ""))}</text>'
            )
            tags = " · ".join(str(t) for t in node.get("tags", [])[:3])
            if tags:
                body.append(
                    f'<text x="{nx + 16}" y="{ny + 94}" fill="{color}" font-size="10.5" '
                    f'font-family="ui-monospace,monospace">{r(tags)}</text>'
                )

        y += band_h + 24

    height = y + 24
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}">'
        f'<rect width="100%" height="100%" fill="#020617"/>'
        + "".join(body)
        + "</svg>\n"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate SVG infrastructure topology from YAML.")
    parser.add_argument("-i", "--inventory", type=Path, default=Path("inventory.example.yaml"))
    parser.add_argument("-o", "--output", type=Path, default=Path("out/topology.svg"))
    parser.add_argument("--redact", action="store_true", help="Apply redaction rules for public sharing")
    args = parser.parse_args(argv)

    inv = yaml.safe_load(args.inventory.read_text(encoding="utf-8"))
    svg = render_svg(inv, redact=args.redact)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(svg, encoding="utf-8")
    print(f"Generated {args.output} ({len(svg)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
