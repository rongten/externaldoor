// SPDX-FileCopyrightText: 2026 Raimondo Giammanco
// SPDX-License-Identifier: CERN-OHL-W-2.0

// =====================================================================
//  Removable insulated cover for a recessed garage door - v2
//  3 interlocking PIR panels, square cuts, tongue & groove joints,
//  bulb seals ON THE PANELS, nothing fixed in the reveal.
//  Units: mm.  Coordinates (seen from OUTSIDE, standing in the driveway):
//     x = left -> right, z = up (0 = top of the threshold stone),
//     y = into the reveal (0 = facade plane, + towards the door)
// =====================================================================

/* [View] */
// assembly | exploded | fitting | section | cutplan | facings | panel
mode = "assembly";
panel_index = 1;        // for mode="panel": 0 left, 1 middle, 2 right

/* [Door and reveal] */
door_w      = 2765;
door_h      = 2020;
extra_left  = 100;      // opening wider than the door, left
extra_right = 100;      // ... right
extra_top   = 100;      // opening taller than the door
reveal_d    = 200;      // facade plane -> door

/* [Threshold stone (sill clamp)] */
sill_nose   = 30;       // how far the stone sticks out in front of the facade
sill_t      = 60;       // thickness of the stone's nose
use_clamps  = true;

/* [Panels] */
pir_t       = 160;      // PIR core (IKO Enertherm ALU TG 160)
facing_t    = 3;        // aluminium composite facing
edge_b      = 18;       // outer / top / bottom edge batten
joint_b     = 44;       // edge batten on the joint sides (carries groove / tongue)
joint_gap   = 2;        // gap at each joint when latched
facade_lip  = 30;       // facing overlaps the facade / lintel face
mid_overlap = 50;       // middle facing overlaps each side panel
spacer      = 10;       // plastic spacers under the panels

/* [Seals] */
bulb_rest   = 40;       // hollow EPDM bulb, uncompressed
bulb_work   = 30;       // compressed width in service (holds the cover)

/* [Tongue and groove] */
tongue_y    = 40;       // aluminium tube 20 x 40, depth direction
tongue_x    = 20;
tongue_recess = 5;      // let into the middle panel's batten
groove_depth  = 18;
groove_y    = 52;

/* [Mid rail and split facing] */
mid_rail    = true;     // extra 18 mm rail; facing split above it
mid_rail_rows = 2;      // number of 600 mm PIR rows below the mid rail
split_gap   = 2;        // gap between the two facing pieces (filled with MS polymer)

/* [PIR boards] */
board_l = 1200; board_w = 600; boards_per_pack = 2; pack_price = 54.71;

/* [Display] */
show_wall = true; show_door = true; show_hw = true; show_facing = true;

// ---------------------------------------------------------------------
open_w   = door_w + extra_left + extra_right;
open_h   = door_h + extra_top;
tongue_out = tongue_x - tongue_recess;                 // projection
push_aside = tongue_out + 2;                           // needed per side
bulb_min = bulb_work - push_aside;                     // bulb while fitting
body_w_total = open_w - 2 * bulb_work;
pw       = (body_w_total - 2 * joint_gap) / 3;         // body width of each panel
body_h   = open_h - spacer - bulb_work;                // top bulb compressed
z0       = spacer;
xs = [bulb_work,
      bulb_work + pw + joint_gap,
      bulb_work + 2 * (pw + joint_gap)];               // body left edges
core_h   = body_h - 2 * edge_b;
rail_z   = edge_b + mid_rail_rows * board_w;           // bottom of the mid rail, from body bottom
rows     = floor((core_h - (mid_rail ? edge_b : 0)) / board_w);
strip    = core_h - (mid_rail ? edge_b : 0) - rows * board_w;
split_z  = rail_z + edge_b / 2;                        // facing split centred on the mid rail
core_w   = [pw - edge_b - joint_b, pw - 2 * joint_b, pw - edge_b - joint_b];
strips_per_board = floor(board_w / strip);
boards   = 3 * rows + ceil(3 / strips_per_board);
packs    = ceil(boards / boards_per_pack);
gy0      = (pir_t - groove_y) / 2;                     // groove / tongue centred in depth

assert(max(core_w) <= board_l, "panel core wider than a PIR board");
assert(pir_t < reveal_d, "panel deeper than the reveal");
assert(bulb_min > 5, "bulb seal too small for the push-aside travel");

// facing outlines (x0, x1, z1) - bottom at z0
function facing_x(i) =
    i == 0 ? [-facade_lip, xs[0] + pw - mid_overlap - 2] :
    i == 1 ? [xs[1] - mid_overlap, xs[1] + pw + mid_overlap] :
             [xs[2] + mid_overlap + 2, open_w + facade_lip];
facing_top = open_h + facade_lip;

echo(str("Opening ", open_w, " x ", open_h, " mm, reveal ", reveal_d));
echo(str("Panel bodies: 3 x ", pw, " wide, ", body_h, " high, ", pir_t, " deep"));
for (i = [0:2]) { f = facing_x(i);
    echo(str(["LEFT","MIDDLE","RIGHT"][i], ": body ", pw, " x ", body_h,
             " | PIR core ", core_w[i], " x ", core_h,
             " | facing ", f[1] - f[0], " x ", facing_top - z0)); }
echo(str("PIR rows ", rows, " x ", board_w, " + strip ", strip, " (", strips_per_board, "/board)"));
if (mid_rail) echo(str("Mid rail: bottom at ", rail_z, ", top at ", rail_z + edge_b, " mm above body bottom; facing pieces ",
                       split_z - split_gap / 2, " + ", facing_top - z0 - split_z - split_gap / 2, " mm"));
echo(str("PIR boards ", boards, " = ", packs, " packs, approx EUR ", round(packs * pack_price)));
echo(str("Bulb seal: ", bulb_rest, " rest / ", bulb_work, " in service / ", bulb_min, " while fitting"));
echo(str("Push each side panel aside by ", push_aside, " mm to fit the middle panel"));

// ---------------------------------------------------------------------
module box(p, s) translate(p) cube(s);

module side_body(i) {
    x = xs[i];
    jx = (i == 0) ? x + pw - joint_b : x;               // joint batten
    ox = (i == 0) ? x : x + pw - edge_b;                // outer batten
    color("BurlyWood") difference() {
        union() {
            box([jx, 0, z0], [joint_b, pir_t, body_h]);
            box([ox, 0, z0], [edge_b, pir_t, body_h]);
            box([x, 0, z0], [pw, pir_t, edge_b]);
            box([x, 0, z0 + body_h - edge_b], [pw, pir_t, edge_b]);
            if (mid_rail) box([x, 0, z0 + rail_z], [pw, pir_t, edge_b]);
        }
        // groove
        gx = (i == 0) ? x + pw - groove_depth : x - 1;
        box([gx, gy0, z0 - 1], [groove_depth + 1, groove_y, body_h + 2]);
    }
    pir_rows(i, (i == 0) ? x + edge_b : x + joint_b);
    // bulb seal on the outer edge
    color("Black") {
        bx = (i == 0) ? x - bulb_work : x + pw;
        box([bx, 30, z0], [bulb_work, pir_t - 60, body_h]);
    }
}

module middle_body() {
    x = xs[1];
    color("BurlyWood") {
        box([x, 0, z0], [joint_b, pir_t, body_h]);
        box([x + pw - joint_b, 0, z0], [joint_b, pir_t, body_h]);
        box([x, 0, z0], [pw, pir_t, edge_b]);
        box([x, 0, z0 + body_h - edge_b], [pw, pir_t, edge_b]);
        if (mid_rail) box([x, 0, z0 + rail_z], [pw, pir_t, edge_b]);
    }
    pir_rows(1, x + joint_b);
    // aluminium tongues
    color("Silver") {
        box([x - tongue_out, (pir_t - tongue_y) / 2, z0 + 20], [tongue_x, tongue_y, body_h - 40]);
        box([x + pw - tongue_recess, (pir_t - tongue_y) / 2, z0 + 20], [tongue_x, tongue_y, body_h - 40]);
    }
}

function row_z(r) = z0 + edge_b + r * board_w + ((mid_rail && r >= mid_rail_rows) ? edge_b : 0);
module pir_rows(i, cx) {
    for (r = [0 : rows - 1])
        color(r % 2 ? "Khaki" : "Gold")
            box([cx, 0.5, row_z(r) + 0.5], [core_w[i], pir_t - 1, board_w - 1]);
    color("Orange") box([cx, 0.5, row_z(rows) + 0.5], [core_w[i], pir_t - 1, strip - 1]);
}

module top_bulb(i) color("Black") {
    box([xs[i], 30, z0 + body_h], [pw, pir_t - 60, bulb_work]);
    // bottom bulb, set back from the front so the front zone drains outward;
    // 20 mm at rest, squeezed to the spacer height by the sill clamps
    box([xs[i], 85, 0], [pw, 60, z0]);
}

module facing(i) if (show_facing) {
    f = facing_x(i);
    color(i == 1 ? "Gainsboro" : "LightGray") {
        if (mid_rail) {
            box([f[0], -facing_t, z0], [f[1] - f[0], facing_t, split_z - split_gap / 2]);
            box([f[0], -facing_t, z0 + split_z + split_gap / 2], [f[1] - f[0], facing_t, facing_top - z0 - split_z - split_gap / 2]);
        } else
            box([f[0], -facing_t, z0], [f[1] - f[0], facing_t, facing_top - z0]);
    }
    // Z flashing over the split: upper leg on the upper piece, lower leg drips clear
    if (mid_rail) color("Silver") {
        box([f[0], -facing_t - 2, z0 + split_z + 2], [f[1] - f[0], 2, 18]);
        box([f[0], -facing_t - 17, z0 + split_z - 2], [f[1] - f[0], 17, 2]);
        box([f[0], -facing_t - 17, z0 + split_z - 20], [f[1] - f[0], 2, 18]);
    }
}

module hardware(i) if (show_hw) {
    // handles
    color("DimGray") for (zz = [body_h * 0.4, body_h * 0.62])
        box([xs[i] + pw / 2 - 60, -facing_t - 30, zz], [120, 30, 20]);
    // draw latches across the joints (on the middle panel's lip)
    if (i == 1) color("SteelBlue")
        for (jx = [xs[1] - mid_overlap - 40, xs[1] + pw + mid_overlap - 40], zz = [body_h * 0.2, body_h * 0.5, body_h * 0.8])
            box([jx, -facing_t - 15, zz], [80, 15, 30]);
    // sill clamp
    if (use_clamps) color("Red") {
        cx = xs[i] + pw / 2 - 40;
        box([cx, -sill_nose - 8, -sill_t - 8], [80, 8, sill_t + 8 + z0 + 40]);     // front leg
        box([cx, -sill_nose - 8, -sill_t - 8], [80, sill_nose + 8 + 25, 8]);      // under the nose
        box([cx + 25, -sill_nose + 5, -sill_t - 8 - 25], [30, 10, 25]);          // screw / cam
    }
}

module wall_and_door() {
    if (show_wall) color("LightGray", 0.55) {
        difference() {
            box([-600, 0, -sill_t], [open_w + 1200, reveal_d, open_h + 600 + sill_t]);
            box([0, -1, -sill_t - 1], [open_w, reveal_d + 2, open_h + sill_t + 1]);
        }
    }
    if (show_wall) color("DarkSlateGray", 0.8)     // threshold stone
        box([-300, -sill_nose, -sill_t], [open_w + 600, reveal_d + sill_nose, sill_t]);
    if (show_wall) color("Gainsboro", 0.6)        // driveway
        box([-600, -800, -sill_t - 40], [open_w + 1200, 800 - sill_nose, 40]);
    if (show_door) color("SteelBlue", 0.45)
        box([extra_left, reveal_d, 0], [door_w, 40, door_h]);
}

module panel(i, dx = 0, dy = 0) translate([dx, dy, 0]) {
    if (i == 1) middle_body(); else side_body(i);
    top_bulb(i);
    facing(i);
    hardware(i);
}

module assembly(state = 0) {
    wall_and_door();
    if (state == 0) { panel(0); panel(1); panel(2); }
    if (state == 1) { panel(0, -push_aside); panel(2, push_aside); panel(1, 0, -500); }
    if (state == 2) { panel(0, -250, -900); panel(1, 0, -1600); panel(2, 250, -900); }
}

module section() projection(cut = true) translate([0, 0, -open_h / 2]) {
    wall_and_door(); panel(0); panel(1); panel(2);
}

module label(t, s = 40) text(t, size = s, halign = "center", valign = "center");

module cutplan() {
    gap = 150; names = ["L", "M", "R"];
    for (i = [0:2], r = [0:rows - 1]) {
        k = i * rows + r;
        translate([(k % 3) * (board_l + gap), -floor(k / 3) * (board_w + gap)]) {
            difference() { square([board_l, board_w]); offset(-4) square([board_l, board_w]); }
            difference() {
                square([core_w[i], board_w]);
                translate([core_w[i] / 2, board_w / 2 + 50]) label(str(names[i], r + 1), 90);
                translate([core_w[i] / 2, board_w / 2 - 90]) label(str(core_w[i], " x ", board_w), 45);
            }
        }
    }
    for (s = [0:2]) {
        b = floor(s / strips_per_board); n = s % strips_per_board;
        translate([b * (board_l + gap), -rows * (board_w + gap) + n * strip]) {
            if (n == 0) difference() { square([board_l, board_w]); offset(-4) square([board_l, board_w]); }
            difference() {
                square([core_w[s], strip - 2]);
                translate([core_w[s] / 2, strip / 2]) label(str(names[s], " ", core_w[s], " x ", strip), 45);
            }
        }
    }
}

module facings2d() for (i = [0:2]) {
    f = facing_x(i); w = f[1] - f[0];
    translate([i * 1300, 0]) difference() {
        square([w, facing_top - z0]);
        translate([w / 2, (facing_top - z0) / 2]) rotate(90)
            label(str(["LEFT","MIDDLE","RIGHT"][i], "  ", w, " x ", facing_top - z0), 70);
    }
}

if      (mode == "assembly") assembly(0);
else if (mode == "fitting")  assembly(1);
else if (mode == "exploded") assembly(2);
else if (mode == "section")  section();
else if (mode == "cutplan")  cutplan();
else if (mode == "facings")  facings2d();
else if (mode == "panel")    panel(panel_index);
