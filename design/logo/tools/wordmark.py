"""Text to outlined SVG path, shaped with HarfBuzz from a variable font instance (no live <text> in logo files).
Usage as a module: path_d, width, (ascent, descent) = outline("VeenaAI", font="AnekLatin.ttf", size=100, wght=600, wdth=90, tracking=0)
"""
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONTS = os.environ.get('VEENA_FONTS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'fonts')


def outline(text, font='AnekLatin.ttf', size=100.0, wght=600, wdth=90, tracking=0.0, x0=0.0, baseline=0.0):
    path = os.path.join(FONTS, font)
    blob = hb.Blob.from_file_path(path)
    face = hb.Face(blob)
    hfont = hb.Font(face)
    hfont.set_variations({'wght': wght, 'wdth': wdth})
    upem = face.upem
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hfont, buf, {'kern': True, 'liga': True})
    tt = TTFont(path)
    gs = tt.getGlyphSet(location={'wght': wght, 'wdth': wdth})
    order = tt.getGlyphOrder()
    scale = size / upem
    pen = SVGPathPen(gs)
    bpen = BoundsPen(gs)
    x = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        gx = x0 + (x + pos.x_offset) * scale
        gy = baseline - pos.y_offset * scale
        tp = TransformPen(pen, (scale, 0, 0, -scale, gx, gy))
        gs[name].draw(tp)
        gs[name].draw(TransformPen(bpen, (scale, 0, 0, -scale, gx, gy)))
        x += pos.x_advance + tracking * upem / 1000.0
    width = (x - tracking * upem / 1000.0) * scale
    hhea = tt['hhea']
    cap = getattr(tt['OS/2'], 'sCapHeight', 700) * scale
    outline.bounds = bpen.bounds   # ink bounds (xMin, yMin, xMax, yMax) in output coordinates, of the last call
    return pen.getCommands(), width, cap


if __name__ == '__main__':
    import sys
    d, w, cap = outline(sys.argv[1] if len(sys.argv) > 1 else 'VeenaAI')
    print(f'width {w:.1f} cap {cap:.1f} path {len(d)} chars')
