"""Draw Figure 1. Requires ReportLab. Run from any directory."""
from math import atan2, cos, sin
from pathlib import Path
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas

out = Path(__file__).resolve().parents[1] / "Figures" / "fig_ena_ranging_geometry.pdf"
c = Canvas(str(out), pagesize=(540, 343))
ink, muted = "#14293C", "#4E6271"
blue, orange = "#087693", "#AA4C10"

def text(x, y, label, size=11, color=ink, bold=False):
    c.setFillColor(HexColor(color))
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawString(x, y, label)

def line(x, y, x2, y2, color, width=1, dash=()):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(width)
    c.setDash(list(dash))
    c.line(x, y, x2, y2)
    c.setDash([])

def arrow(x, y, x2, y2, color, dash=()):
    line(x, y, x2, y2, color, 1.6, dash)
    a = atan2(y2-y, x2-x)
    for angle in (a-.50, a+.50):
        line(x2, y2, x2-7*cos(angle), y2-7*sin(angle), color, 1.6)

def dot(x, y, r, color):
    c.setFillColor(HexColor(color))
    c.circle(x, y, r, fill=1, stroke=0)

c.setTitle("Heliospheric geometry and energetic neutral atom time-of-flight ranging")
c.setFillColor(HexColor("#F2F8FA"))
c.roundRect(5, 126, 530, 212, 12, fill=1, stroke=0)
c.setFillColor(HexColor("#F7F8FA"))
c.roundRect(5, 5, 530, 111, 12, fill=1, stroke=0)
text(19, 318, "(a)  Where the atoms originate", 13, bold=True)

outer = c.beginPath()
outer.moveTo(145, 223)
outer.curveTo(145, 275, 209, 293, 300, 281)
outer.curveTo(376, 272, 450, 250, 517, 239)
outer.curveTo(459, 212, 366, 174, 276, 166)
outer.curveTo(197, 160, 145, 177, 145, 223)
outer.close()
c.setFillColor(HexColor("#C9E7EE"))
c.setStrokeColor(HexColor("#25829A"))
c.setLineWidth(1.7)
c.drawPath(outer, fill=1, stroke=1)
c.setFillColor(HexColor("#E7F4F6"))
c.setStrokeColor(HexColor("#688997"))
c.setDash([5, 3])
c.ellipse(193, 183, 309, 267, fill=1, stroke=1)
c.setDash([])
text(340, 229, "Inner heliosheath", 10, bold=True)
text(388, 293, "Local interstellar medium", 9, muted)
text(387, 153, "Heliopause", 10, bold=True)
line(384, 157, 368, 182, "#25829A")
text(237, 151, "Termination shock", 10, bold=True)
line(272, 163, 262, 183, "#688997")
dot(245, 230, 5, "#E5AB32")
dot(256, 220, 3, ink)
text(225, 242, "Sun", 9)
line(238, 239, 242, 233, muted)
text(212, 198, "Near-Earth imager", 9)
line(255, 209, 256, 216, muted)
arrow(325, 241, 260, 224, blue)
dot(325, 241, 4, blue)
text(307, 256, "Direct source", 9, blue, True)
arrow(134, 209, 250, 219, orange)
dot(132, 209, 4, orange)
text(20, 230, "Secondary source", 9, orange, True)
text(20, 217, "beyond the heliopause", 8.5, muted)
line(117, 213, 128, 209, orange)
text(20, 139, "Schematic cross-section. The near-Earth observer and source markers are enlarged.", 8, muted)

text(19, 96, "(b)  Neutral paths from a common disturbance", 13, bold=True)
text(36, 75, "Inner heliosphere", 8, muted)
text(205, 75, "Direct source", 8, blue, True)
text(370, 75, "Secondary source", 8, orange, True)
dot(75, 53, 3, ink)
dot(233, 61, 3.5, blue)
dot(402, 41, 3.5, orange)
arrow(227, 61, 80, 61, blue)
arrow(80, 46, 395, 46, orange, (4, 3))
arrow(395, 35, 80, 35, orange)
text(449, 59, "One neutral leg", 8, blue)
text(449, 37, "Two neutral legs", 8, orange)
text(36, 17, "Solid arrows: detected ENAs. Dashed arrow: outward parent ENAs in the secondary scenario.", 8, muted)
c.showPage()
c.save()
