#!/usr/bin/env python3
"""Parametric IC Test Socket 3D STEP (AP214) & Keep-Out SVG Generator.

Run headless via FreeCAD:
  /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd generate_step_library.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Dict, List

import FreeCAD
import Part

BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR / "models"
PREVIEWS_DIR = BASE_DIR / "previews"

FOOTPRINTS: List[Dict[str, Any]] = [
    {
        "slug": "qfn-32-5x5mm-0-5mm-pitch-socket",
        "code": "QFN-32 (5x5 mm, 0.5 mm pitch)",
        "family": "QFN",
        "family_slug": "qfn-dfn-test-sockets",
        "line": "CONTINUITY",
        "pins": 32,
        "body_x": 5.0,
        "body_y": 5.0,
        "pitch": 0.50,
        "keepout_x": 21.0,
        "keepout_y": 21.0,
        "base_h": 7.5,
        "lid_h": 6.5,
        "pocket_d": 1.2,
        "mount_screw": "M2",
        "mount_hole_d": 2.2,
        "env": "room",
        "lid_style": "Clamshell",
    },
    {
        "slug": "qfn-48-7x7mm-0-5mm-pitch-socket",
        "code": "QFN-48 (7x7 mm, 0.5 mm pitch)",
        "family": "QFN",
        "family_slug": "qfn-dfn-test-sockets",
        "line": "CONTINUITY",
        "pins": 48,
        "body_x": 7.0,
        "body_y": 7.0,
        "pitch": 0.50,
        "keepout_x": 23.0,
        "keepout_y": 23.0,
        "base_h": 7.5,
        "lid_h": 6.5,
        "pocket_d": 1.2,
        "mount_screw": "M2",
        "mount_hole_d": 2.2,
        "env": "room",
        "lid_style": "Clamshell",
    },
    {
        "slug": "qfn-64-9x9mm-0-5mm-pitch-socket",
        "code": "QFN-64 (9x9 mm, 0.5 mm pitch)",
        "family": "QFN",
        "family_slug": "qfn-dfn-test-sockets",
        "line": "BURN_IN",
        "pins": 64,
        "body_x": 9.0,
        "body_y": 9.0,
        "pitch": 0.50,
        "keepout_x": 29.0,
        "keepout_y": 29.0,
        "base_h": 9.0,
        "lid_h": 7.5,
        "pocket_d": 1.3,
        "mount_screw": "M2.5",
        "mount_hole_d": 2.7,
        "env": "chamber",
        "lid_style": "Open-Top / Clamshell",
    },
    {
        "slug": "bga-144-10x10mm-0-8mm-pitch-socket",
        "code": "BGA-144 (10x10 mm, 0.8 mm pitch)",
        "family": "BGA",
        "family_slug": "bga-test-sockets",
        "line": "CONTINUITY",
        "pins": 144,
        "body_x": 10.0,
        "body_y": 10.0,
        "pitch": 0.80,
        "keepout_x": 26.0,
        "keepout_y": 26.0,
        "base_h": 8.0,
        "lid_h": 7.0,
        "pocket_d": 1.4,
        "mount_screw": "M2",
        "mount_hole_d": 2.2,
        "env": "room",
        "lid_style": "Clamshell",
    },
    {
        "slug": "bga-256-17x17mm-1-0mm-pitch-socket",
        "code": "BGA-256 (17x17 mm, 1.0 mm pitch)",
        "family": "BGA",
        "family_slug": "bga-test-sockets",
        "line": "BURN_IN",
        "pins": 256,
        "body_x": 17.0,
        "body_y": 17.0,
        "pitch": 1.00,
        "keepout_x": 37.0,
        "keepout_y": 37.0,
        "base_h": 10.0,
        "lid_h": 9.0,
        "pocket_d": 1.8,
        "mount_screw": "M2.5",
        "mount_hole_d": 2.7,
        "env": "chamber",
        "lid_style": "Clamshell / Rotary",
    },
    {
        "slug": "bga-484-23x23mm-1-0mm-pitch-socket",
        "code": "BGA-484 (23x23 mm, 1.0 mm pitch)",
        "family": "BGA",
        "family_slug": "bga-test-sockets",
        "line": "AI_OPEN_SHORT",
        "pins": 484,
        "body_x": 23.0,
        "body_y": 23.0,
        "pitch": 1.00,
        "keepout_x": 43.0,
        "keepout_y": 43.0,
        "base_h": 11.0,
        "lid_h": 11.0,
        "pocket_d": 2.0,
        "mount_screw": "M3",
        "mount_hole_d": 3.2,
        "env": "room",
        "lid_style": "Screw-Down Floating Plate",
    },
    {
        "slug": "fcbga-1156-35x35mm-1-0mm-pitch-socket",
        "code": "FCBGA-1156 (35x35 mm, 1.0 mm pitch)",
        "family": "BGA",
        "family_slug": "bga-test-sockets",
        "line": "AI_OPEN_SHORT",
        "pins": 1156,
        "body_x": 35.0,
        "body_y": 35.0,
        "pitch": 1.00,
        "keepout_x": 55.0,
        "keepout_y": 55.0,
        "base_h": 12.5,
        "lid_h": 13.0,
        "pocket_d": 2.4,
        "mount_screw": "M3",
        "mount_hole_d": 3.2,
        "env": "room",
        "lid_style": "Rotary Screw-Down + Stiffener",
    },
    {
        "slug": "wlcsp-36-0-4mm-pitch-socket",
        "code": "WLCSP-36 (3.0x3.0 mm, 0.4 mm pitch)",
        "family": "WLCSP",
        "family_slug": "wlcsp-test-sockets",
        "line": "AI_OPEN_SHORT",
        "pins": 36,
        "body_x": 3.0,
        "body_y": 3.0,
        "pitch": 0.40,
        "keepout_x": 23.0,
        "keepout_y": 23.0,
        "base_h": 8.0,
        "lid_h": 6.5,
        "pocket_d": 0.9,
        "mount_screw": "M2",
        "mount_hole_d": 2.2,
        "env": "room",
        "lid_style": "Precision Clamshell",
    },
    {
        "slug": "to-247-4l-kelvin-sic-mosfet-socket",
        "code": "TO-247-4L Kelvin (SiC / GaN, 2.54 mm pitch)",
        "family": "TO_POWER",
        "family_slug": "to-247-power-module-sockets",
        "line": "POWER",
        "pins": 4,
        "body_x": 16.0,
        "body_y": 21.0,
        "pitch": 2.54,
        "keepout_x": 38.0,
        "keepout_y": 43.0,
        "base_h": 11.5,
        "lid_h": 9.0,
        "pocket_d": 3.0,
        "mount_screw": "M3",
        "mount_hole_d": 3.2,
        "env": "power",
        "lid_style": "Kelvin Dielectric Clamp",
    },
    {
        "slug": "to-247-3l-high-current-power-socket",
        "code": "TO-247-3L Power Device (5.45 mm pitch)",
        "family": "TO_POWER",
        "family_slug": "to-247-power-module-sockets",
        "line": "POWER",
        "pins": 3,
        "body_x": 16.0,
        "body_y": 21.0,
        "pitch": 5.45,
        "keepout_x": 38.0,
        "keepout_y": 43.0,
        "base_h": 11.5,
        "lid_h": 9.0,
        "pocket_d": 3.0,
        "mount_screw": "M3",
        "mount_hole_d": 3.2,
        "env": "power",
        "lid_style": "Kelvin Dielectric Clamp",
    },
    {
        "slug": "lqfp-64-10x10mm-0-5mm-pitch-socket",
        "code": "LQFP-64 (10x10 mm body / 12x12 mm span, 0.5 mm pitch)",
        "family": "QFP",
        "family_slug": "qfp-tqfp-lqfp-test-sockets",
        "line": "CONTINUITY",
        "pins": 64,
        "body_x": 12.0,
        "body_y": 12.0,
        "pitch": 0.50,
        "keepout_x": 28.0,
        "keepout_y": 28.0,
        "base_h": 8.0,
        "lid_h": 7.0,
        "pocket_d": 1.6,
        "mount_screw": "M2",
        "mount_hole_d": 2.2,
        "env": "room",
        "lid_style": "Clamshell",
    },
    {
        "slug": "soic-8-150mil-1-27mm-pitch-socket",
        "code": "SOIC-8 150 mil (4.9x6.0 mm span, 1.27 mm pitch)",
        "family": "QFP",
        "family_slug": "soic-sop-tssop-test-sockets",
        "line": "CONTINUITY",
        "pins": 8,
        "body_x": 4.9,
        "body_y": 6.0,
        "pitch": 1.27,
        "keepout_x": 21.0,
        "keepout_y": 22.0,
        "base_h": 7.5,
        "lid_h": 6.0,
        "pocket_d": 1.5,
        "mount_screw": "M2",
        "mount_hole_d": 2.2,
        "env": "room",
        "lid_style": "Clamshell",
    },
]


def build_socket_solid(fp: Dict[str, Any]) -> Part.Shape:
    """Build parametric B-Rep solid assembly representing socket housing, pocket, holes, and actuator lid."""
    kx = float(fp["keepout_x"])
    ky = float(fp["keepout_y"])
    bx = float(fp["body_x"])
    by = float(fp["body_y"])
    base_h = float(fp["base_h"])
    lid_h = float(fp["lid_h"])
    pocket_d = float(fp["pocket_d"])
    hole_r = float(fp["mount_hole_d"]) / 2.0

    # 1. Outer dielectric socket housing base centered on XY, Z=[0, base_h]
    base = Part.makeBox(kx, ky, base_h, FreeCAD.Vector(-kx / 2.0, -ky / 2.0, 0.0))

    # Pin-1 45-degree chamfer cut at top-left (-kx/2, +ky/2)
    chamfer_size = 2.6
    cutter = Part.makeBox(chamfer_size * 2.0, chamfer_size * 2.0, base_h + lid_h + 2.0)
    cutter.translate(FreeCAD.Vector(-chamfer_size, -chamfer_size, -0.5))
    cutter.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 45.0)
    cutter.translate(FreeCAD.Vector(-kx / 2.0, ky / 2.0, 0.0))
    shape = base.cut(cutter)

    # 2. Recessed IC locating pocket + 4 corner probe/datum reliefs
    px = bx + 0.2
    py = by + 0.2
    pocket = Part.makeBox(px, py, pocket_d + 0.2, FreeCAD.Vector(-px / 2.0, -py / 2.0, base_h - pocket_d))
    shape = shape.cut(pocket)

    relief_r = max(0.35, min(0.8, min(bx, by) * 0.08))
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            rc = Part.makeCylinder(
                relief_r,
                pocket_d + 0.3,
                FreeCAD.Vector(sx * px / 2.0, sy * py / 2.0, base_h - pocket_d - 0.1),
            )
            shape = shape.cut(rc)

    # 3. Upper lid / actuator mechanism silhouette
    wall_t = max(2.2, min(4.0, (kx - px) * 0.28))
    if fp["family"] == "TO_POWER":
        # Open Kelvin clamp frame + inter-lead anti-creepage barrier ribs
        outer_lid = Part.makeBox(kx - 2.0, ky - 2.0, lid_h, FreeCAD.Vector(-(kx - 2.0) / 2.0, -(ky - 2.0) / 2.0, base_h))
        inner_win = Part.makeBox(px + 2.0, py + 2.0, lid_h + 0.2, FreeCAD.Vector(-(px + 2.0) / 2.0, -(py + 2.0) / 2.0, base_h - 0.1))
        lid = outer_lid.cut(inner_win)
        # Anti-creepage barriers below package lead area
        num_ribs = max(2, int(fp["pins"]) - 1)
        span = (num_ribs - 1) * float(fp["pitch"])
        for i in range(num_ribs):
            rx = -span / 2.0 + i * float(fp["pitch"]) if num_ribs > 1 else 0.0
            rib = Part.makeBox(1.1, 8.5, lid_h * 0.75, FreeCAD.Vector(rx - 0.55, -ky / 2.0 + 3.0, base_h))
            lid = lid.fuse(rib)
        shape = shape.fuse(lid)
    elif int(fp["pins"]) >= 400:
        # Rotary screw-down floating pressure frame + cross clamping bridge
        ring_outer = Part.makeBox(kx - 1.6, ky - 1.6, lid_h, FreeCAD.Vector(-(kx - 1.6) / 2.0, -(ky - 1.6) / 2.0, base_h))
        ring_inner = Part.makeBox(px + 2.5, py + 2.5, lid_h + 0.2, FreeCAD.Vector(-(px + 2.5) / 2.0, -(py + 2.5) / 2.0, base_h - 0.1))
        frame = ring_outer.cut(ring_inner)
        bridge_w = max(8.0, px * 0.42)
        bridge = Part.makeBox(kx - 2.4, bridge_w, 3.2, FreeCAD.Vector(-(kx - 2.4) / 2.0, -bridge_w / 2.0, base_h + lid_h - 3.2))
        knob = Part.makeCylinder(max(5.5, bridge_w * 0.45), 4.0, FreeCAD.Vector(0.0, 0.0, base_h + lid_h))
        shape = shape.fuse(frame).fuse(bridge).fuse(knob)
    else:
        # Hinged clamshell bezel around perimeter + rear hinge block + front latch lip
        outer_lid = Part.makeBox(kx - 2.0, ky - 2.0, lid_h, FreeCAD.Vector(-(kx - 2.0) / 2.0, -(ky - 2.0) / 2.0, base_h))
        win_x = max(px + 1.5, kx - 2.0 - 2.0 * wall_t - 4.0)
        win_y = max(py + 1.5, ky - 2.0 - 2.0 * wall_t - 4.0)
        inner_win = Part.makeBox(win_x, win_y, lid_h + 0.2, FreeCAD.Vector(-win_x / 2.0, -win_y / 2.0, base_h - 0.1))
        bezel = outer_lid.cut(inner_win)
        hinge = Part.makeBox(kx * 0.55, 3.0, lid_h * 0.7, FreeCAD.Vector(-kx * 0.275, ky / 2.0 - 3.2, base_h))
        latch = Part.makeBox(kx * 0.36, 2.6, 2.2, FreeCAD.Vector(-kx * 0.18, -ky / 2.0 + 0.4, base_h + lid_h - 2.2))
        shape = shape.fuse(bezel).fuse(hinge).fuse(latch)

    # 4. Four corner PCB mounting through-holes
    mx = kx - 6.0
    my = ky - 6.0
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            hole = Part.makeCylinder(
                hole_r,
                base_h + lid_h + 6.0,
                FreeCAD.Vector(sx * mx / 2.0, sy * my / 2.0, -1.0),
            )
            shape = shape.cut(hole)

    return shape.removeSplitter()


def write_keepout_svg(fp: Dict[str, Any], out_svg: Path) -> None:
    """Write a crisp dimensioned top-view PCB keep-out blueprint SVG."""
    kx = float(fp["keepout_x"])
    ky = float(fp["keepout_y"])
    bx = float(fp["body_x"])
    by = float(fp["body_y"])
    mx = round(kx - 6.0, 1)
    my = round(ky - 6.0, 1)
    hole_d = float(fp["mount_hole_d"])

    w, h = 520, 420
    scale = min(230.0 / kx, 210.0 / ky)
    cx, cy = 240.0, 200.0
    kw_px = kx * scale
    kh_px = ky * scale
    bw_px = bx * scale
    bh_px = by * scale
    mx_px = mx * scale
    my_px = my * scale
    hr_px = max(3.5, (hole_d / 2.0) * scale)

    x0, y0 = cx - kw_px / 2.0, cy - kh_px / 2.0
    bx0, by0 = cx - bw_px / 2.0, cy - bh_px / 2.0
    cham = min(14.0, kw_px * 0.12)

    holes_svg = []
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            hx = cx + sx * mx_px / 2.0
            hy = cy + sy * my_px / 2.0
            holes_svg.append(
                f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{hr_px:.1f}" fill="#0f172a" stroke="#38bdf8" stroke-width="1.6"/>'
            )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{fp["code"]} PCB keep-out blueprint">
  <rect width="{w}" height="{h}" rx="10" fill="#0f172a"/>
  <defs>
    <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#1e293b" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="{w}" height="{h}" rx="10" fill="url(#grid)"/>

  <!-- Header -->
  <text x="20" y="28" fill="#f8fafc" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13" font-weight="700">{fp["code"]}</text>
  <text x="20" y="46" fill="#94a3b8" font-family="ui-sans-serif, system-ui, sans-serif" font-size="11">Preliminary PCB Keep-Out &amp; Socket Footprint Reference (Top View)</text>

  <!-- Outer Socket Keep-Out Polygon with Pin-1 Chamfer -->
  <polygon points="{x0+cham:.1f},{y0:.1f} {x0+kw_px:.1f},{y0:.1f} {x0+kw_px:.1f},{y0+kh_px:.1f} {x0:.1f},{y0+kh_px:.1f} {x0:.1f},{y0+cham:.1f}"
           fill="#1e293b" fill-opacity="0.72" stroke="#22d3ee" stroke-width="2" stroke-dasharray="6 3"/>

  <!-- Inner Lid Window -->
  <rect x="{x0+10:.1f}" y="{y0+10:.1f}" width="{max(20.0, kw_px-20):.1f}" height="{max(20.0, kh_px-20):.1f}" rx="3"
        fill="none" stroke="#475569" stroke-width="1.2"/>

  <!-- IC Package Pocket -->
  <rect x="{bx0:.1f}" y="{by0:.1f}" width="{bw_px:.1f}" height="{bh_px:.1f}" rx="2"
        fill="#2563eb" fill-opacity="0.28" stroke="#60a5fa" stroke-width="1.8"/>
  <text x="{cx:.1f}" y="{cy+4:.1f}" text-anchor="middle" fill="#dbeafe" font-family="ui-monospace, monospace" font-size="11" font-weight="600">IC {bx:g}x{by:g}</text>

  <!-- Pin 1 Marker -->
  <polygon points="{x0+6:.1f},{y0+cham+10:.1f} {x0+cham+10:.1f},{y0+6:.1f} {x0+6:.1f},{y0+6:.1f}" fill="#f59e0b"/>
  <text x="{x0-4:.1f}" y="{y0-6:.1f}" fill="#fbbf24" font-family="ui-monospace, monospace" font-size="10" font-weight="700">PIN 1</text>

  <!-- 4x Mounting Holes -->
  {"".join(holes_svg)}

  <!-- Dimension Lines: Width (bottom) -->
  <line x1="{x0:.1f}" y1="{y0+kh_px+22:.1f}" x2="{x0+kw_px:.1f}" y2="{y0+kh_px+22:.1f}" stroke="#22d3ee" stroke-width="1.3"/>
  <line x1="{x0:.1f}" y1="{y0+kh_px+4:.1f}" x2="{x0:.1f}" y2="{y0+kh_px+28:.1f}" stroke="#22d3ee" stroke-width="1"/>
  <line x1="{x0+kw_px:.1f}" y1="{y0+kh_px+4:.1f}" x2="{x0+kw_px:.1f}" y2="{y0+kh_px+28:.1f}" stroke="#22d3ee" stroke-width="1"/>
  <text x="{cx:.1f}" y="{y0+kh_px+38:.1f}" text-anchor="middle" fill="#22d3ee" font-family="ui-monospace, monospace" font-size="11" font-weight="700">Keep-Out X: {kx:g} mm</text>

  <!-- Dimension Lines: Height (right) -->
  <line x1="{x0+kw_px+22:.1f}" y1="{y0:.1f}" x2="{x0+kw_px+22:.1f}" y2="{y0+kh_px:.1f}" stroke="#22d3ee" stroke-width="1.3"/>
  <line x1="{x0+kw_px+4:.1f}" y1="{y0:.1f}" x2="{x0+kw_px+28:.1f}" y2="{y0:.1f}" stroke="#22d3ee" stroke-width="1"/>
  <line x1="{x0+kw_px+4:.1f}" y1="{y0+kh_px:.1f}" x2="{x0+kw_px+28:.1f}" y2="{y0+kh_px:.1f}" stroke="#22d3ee" stroke-width="1"/>
  <text x="{x0+kw_px+34:.1f}" y="{cy+4:.1f}" fill="#22d3ee" font-family="ui-monospace, monospace" font-size="11" font-weight="700">Y: {ky:g} mm</text>

  <!-- Right Spec Callout -->
  <rect x="380" y="72" width="124" height="126" rx="6" fill="#020617" stroke="#334155" stroke-width="1"/>
  <text x="392" y="94" fill="#38bdf8" font-family="ui-monospace, monospace" font-size="10" font-weight="700">REF SPECS</text>
  <text x="392" y="114" fill="#e2e8f0" font-family="ui-sans-serif, sans-serif" font-size="10">Pins: {fp["pins"]}</text>
  <text x="392" y="131" fill="#e2e8f0" font-family="ui-sans-serif, sans-serif" font-size="10">Pitch: {fp["pitch"]:g} mm</text>
  <text x="392" y="148" fill="#e2e8f0" font-family="ui-sans-serif, sans-serif" font-size="10">Holes: 4x {fp["mount_screw"]} ({hole_d:g}mm)</text>
  <text x="392" y="165" fill="#e2e8f0" font-family="ui-sans-serif, sans-serif" font-size="10">Hole Pitch: {mx:g}x{my:g}</text>
  <text x="392" y="182" fill="#94a3b8" font-family="ui-sans-serif, sans-serif" font-size="10">H: {fp["base_h"]+fp["lid_h"]:g} mm nom.</text>

  <!-- Footer -->
  <text x="20" y="{h-16}" fill="#64748b" font-family="ui-sans-serif, sans-serif" font-size="10">Preliminary CAD/keep-out guidance only; final dimensions confirmed per IC package outline drawing | fasticsocket.com</text>
</svg>
'''
    out_svg.write_text(svg, encoding="utf-8")


def main() -> None:
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)

    catalog: List[Dict[str, Any]] = []
    for fp in FOOTPRINTS:
        slug = fp["slug"]
        step_path = MODELS_DIR / f"{slug}.step"
        svg_path = PREVIEWS_DIR / f"{slug}.svg"

        solid = build_socket_solid(fp)
        solid.exportStep(str(step_path))

        # Re-read exported STEP in FreeCAD to verify solid volume & bounding box
        verified = Part.read(str(step_path))
        bb = verified.BoundBox
        assert verified.Volume > 100.0, f"Invalid zero/small volume for {slug}: {verified.Volume}"
        assert abs(bb.XLength - fp["keepout_x"]) < 0.05, f"X bbox mismatch for {slug}: {bb.XLength}"
        assert abs(bb.YLength - fp["keepout_y"]) < 0.05, f"Y bbox mismatch for {slug}: {bb.YLength}"

        write_keepout_svg(fp, svg_path)

        raw = step_path.read_bytes()
        assert raw.lstrip().startswith(b"ISO-10303-21;"), f"Invalid STEP header for {slug}"

        mx = round(fp["keepout_x"] - 6.0, 1)
        my = round(fp["keepout_y"] - 6.0, 1)
        entry = {
            **fp,
            "mount_pitch_x": mx,
            "mount_pitch_y": my,
            "total_height": round(fp["base_h"] + fp["lid_h"], 1),
            "volume_mm3": round(verified.Volume, 1),
            "step_file": f"models/{slug}.step",
            "preview_svg": f"previews/{slug}.svg",
            "step_bytes": len(raw),
            "step_sha256": hashlib.sha256(raw).hexdigest(),
            "force_20gf_kgf": round(fp["pins"] * 20.0 / 1000.0, 2),
            "force_35gf_kgf": round(fp["pins"] * 35.0 / 1000.0, 2),
            "page_url": f"https://fasticsocket.com/footprints/{slug}",
            "rfq_url": (
                f"https://fasticsocket.com/?line={fp['line']}&package={fp['family']}"
                f"&pins={fp['pins']}&pitch={fp['pitch']:g}&body_x={fp['body_x']:g}&body_y={fp['body_y']:g}#fast-quote"
            ),
        }
        catalog.append(entry)
        print(
            f"VERIFIED STEP: {slug}.step ({len(raw)} bytes, "
            f"bbox={bb.XLength:.1f}x{bb.YLength:.1f}x{bb.ZLength:.1f} mm, vol={verified.Volume:.0f} mm^3)"
        )

    (BASE_DIR / "catalog.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")

    cols = [
        "slug", "code", "family", "line", "pins", "body_x", "body_y", "pitch",
        "keepout_x", "keepout_y", "mount_screw", "mount_pitch_x", "mount_pitch_y",
        "total_height", "force_20gf_kgf", "force_35gf_kgf", "step_file", "preview_svg", "page_url",
    ]
    with (BASE_DIR / "catalog.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for row in catalog:
            w.writerow({k: row[k] for k in cols})

    print(f"Generated {len(catalog)} verified STEP models & SVG blueprints.")


if __name__ in ("__main__", "generate_step_library"):
    main()
