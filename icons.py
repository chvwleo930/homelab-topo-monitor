"""Crisp inline vector icon glyphs (24x24 viewBox) for Homelab Topo Monitor."""

ICONS = {
    "globe": (
        '<circle cx="12" cy="12" r="9.5" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<ellipse cx="12" cy="12" rx="4.2" ry="9.5" fill="none" stroke="{c}" stroke-width="1.5"/>'
        '<line x1="2.8" y1="9" x2="21.2" y2="9" stroke="{c}" stroke-width="1.4"/>'
        '<line x1="2.8" y1="15" x2="21.2" y2="15" stroke="{c}" stroke-width="1.4"/>'
    ),
    "router": (
        '<rect x="2.5" y="13" width="19" height="7.5" rx="2" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<line x1="6.5" y1="13" x2="5" y2="4.5" stroke="{c}" stroke-width="1.7" stroke-linecap="round"/>'
        '<line x1="12" y1="13" x2="12" y2="3.5" stroke="{c}" stroke-width="1.7" stroke-linecap="round"/>'
        '<line x1="17.5" y1="13" x2="19" y2="4.5" stroke="{c}" stroke-width="1.7" stroke-linecap="round"/>'
        '<circle cx="6.5" cy="16.8" r="1.1" fill="{c}"/>'
        '<circle cx="10" cy="16.8" r="1.1" fill="{c}"/>'
        '<circle cx="17.5" cy="16.8" r="1.1" fill="{c}"/>'
    ),
    "cloud": (
        '<path d="M6.8 18.8h10.8a4.2 4.2 0 0 0 .8-8.3A5.8 5.8 0 0 0 7.1 8.8 4.4 4.4 0 0 0 6.8 18.8Z" '
        'fill="none" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/>'
    ),
    "laptop": (
        '<rect x="4" y="4.5" width="16" height="11" rx="1.8" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<path d="M2 18.5h20" stroke="{c}" stroke-width="2" stroke-linecap="round"/>'
        '<line x1="9.5" y1="16" x2="14.5" y2="16" stroke="{c}" stroke-width="1.4"/>'
    ),
    "nas": (
        '<rect x="4" y="3.5" width="16" height="17" rx="2.2" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<line x1="4" y1="9.2" x2="20" y2="9.2" stroke="{c}" stroke-width="1.4"/>'
        '<line x1="4" y1="14.8" x2="20" y2="14.8" stroke="{c}" stroke-width="1.4"/>'
        '<circle cx="7.5" cy="6.4" r="1" fill="{c}"/>'
        '<circle cx="7.5" cy="12" r="1" fill="{c}"/>'
        '<circle cx="7.5" cy="17.6" r="1" fill="{c}"/>'
        '<line x1="12" y1="6.4" x2="17" y2="6.4" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/>'
        '<line x1="12" y1="12" x2="17" y2="12" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/>'
        '<line x1="12" y1="17.6" x2="17" y2="17.6" stroke="{c}" stroke-width="1.4" stroke-linecap="round"/>'
    ),
    "mobile": (
        '<rect x="5" y="2.8" width="9.5" height="18.4" rx="2" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<line x1="8.3" y1="18.2" x2="11.2" y2="18.2" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>'
        '<rect x="14.8" y="6.8" width="6.2" height="12.4" rx="1.4" fill="none" stroke="{c}" stroke-width="1.4" opacity="0.8"/>'
    ),
    "tv": (
        '<rect x="2.8" y="4.5" width="18.4" height="12" rx="2" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<line x1="8.5" y1="19.5" x2="15.5" y2="19.5" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>'
        '<line x1="12" y1="16.5" x2="12" y2="19.5" stroke="{c}" stroke-width="1.6"/>'
    ),
    "server": (
        '<rect x="3" y="3.5" width="18" height="7" rx="1.8" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<rect x="3" y="13.5" width="18" height="7" rx="1.8" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<circle cx="7" cy="7" r="1.1" fill="{c}"/>'
        '<circle cx="7" cy="17" r="1.1" fill="{c}"/>'
        '<line x1="11.5" y1="7" x2="17.5" y2="7" stroke="{c}" stroke-width="1.5" stroke-linecap="round"/>'
        '<line x1="11.5" y1="17" x2="17.5" y2="17" stroke="{c}" stroke-width="1.5" stroke-linecap="round"/>'
    ),
    "bolt": (
        '<path d="M13.5 2.5L4.8 13.4h6.4L10 21.5l9.2-11.2h-6.4l.7-7.8Z" '
        'fill="none" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/>'
    ),
    "cpu": (
        '<rect x="6.5" y="6.5" width="11" height="11" rx="2" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<rect x="9.5" y="9.5" width="5" height="5" rx="0.8" fill="{c}" opacity="0.35"/>'
        '<path d="M9.5 3v3.5M14.5 3v3.5M9.5 17.5V21M14.5 17.5V21M3 9.5h3.5M3 14.5h3.5M17.5 9.5H21M17.5 14.5H21" '
        'stroke="{c}" stroke-width="1.5" stroke-linecap="round"/>'
    ),
    "box": (
        '<path d="M12 2.8L20 7.2v9.6L12 21.2 4 16.8V7.2L12 2.8Z" fill="none" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/>'
        '<path d="M4 7.2L12 11.8l8-4.6M12 11.8v9.4" fill="none" stroke="{c}" stroke-width="1.5"/>'
    ),
    "home": (
        '<path d="M3.5 11.2L12 4l8.5 7.2" fill="none" stroke="{c}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M5.5 9.8V19a1.5 1.5 0 0 0 1.5 1.5h10a1.5 1.5 0 0 0 1.5-1.5V9.8" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<rect x="9.8" y="13.5" width="4.4" height="7" rx="0.8" fill="none" stroke="{c}" stroke-width="1.4"/>'
    ),
    "network": (
        '<circle cx="12" cy="5" r="2.6" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<circle cx="5.2" cy="18.2" r="2.6" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<circle cx="18.8" cy="18.2" r="2.6" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<path d="M10.8 7.3L6.4 15.8M13.2 7.3l4.4 8.5M7.8 18.2h8.4" stroke="{c}" stroke-width="1.5"/>'
    ),
    "shield": (
        '<path d="M12 2.8l7.5 3.1v5.6c0 4.8-3.2 8.4-7.5 9.8-4.3-1.4-7.5-5-7.5-9.8V5.9L12 2.8Z" '
        'fill="none" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/>'
        '<path d="M8.8 12.2l2.2 2.2 4.4-4.6" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "radar": (
        '<circle cx="12" cy="12" r="9" fill="none" stroke="{c}" stroke-width="1.6"/>'
        '<circle cx="12" cy="12" r="5" fill="none" stroke="{c}" stroke-width="1.3" opacity="0.7"/>'
        '<line x1="12" y1="12" x2="18.4" y2="7.2" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>'
        '<circle cx="12" cy="12" r="1.5" fill="{c}"/>'
    ),
    "lock": (
        '<rect x="5" y="10.5" width="14" height="10" rx="2.2" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<path d="M8 10.5V7.8a4 4 0 0 1 8 0v2.7" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<circle cx="12" cy="15.3" r="1.3" fill="{c}"/>'
    ),
    "spark": (
        '<path d="M12 2.5l2.2 6.6L21 11.5l-6.8 2.4L12 20.5l-2.2-6.6L3 11.5l6.8-2.4L12 2.5Z" '
        'fill="none" stroke="{c}" stroke-width="1.7" stroke-linejoin="round"/>'
    ),
    "switch": (
        '<rect x="2.5" y="7" width="19" height="10" rx="2" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<rect x="5.2" y="10.2" width="2.4" height="3.6" rx="0.5" fill="{c}"/>'
        '<rect x="9.1" y="10.2" width="2.4" height="3.6" rx="0.5" fill="{c}"/>'
        '<rect x="13" y="10.2" width="2.4" height="3.6" rx="0.5" fill="{c}"/>'
        '<rect x="16.9" y="10.2" width="2.4" height="3.6" rx="0.5" fill="{c}" opacity="0.5"/>'
    ),
    "desktop": (
        '<rect x="3" y="3.5" width="18" height="12.5" rx="2" fill="none" stroke="{c}" stroke-width="1.7"/>'
        '<line x1="8" y1="20" x2="16" y2="20" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>'
        '<line x1="12" y1="16" x2="12" y2="20" stroke="{c}" stroke-width="1.7"/>'
    ),
}


def render_icon(name: str, x: float, y: float, size: float = 18, color: str = "#94a3b8") -> str:
    body = ICONS.get(name, ICONS["server"]).format(c=color)
    scale = size / 24.0
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({scale:.4f})">{body}</g>'
