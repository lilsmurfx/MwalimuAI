from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io
def text_to_pdf_bytes(text: str):
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=letter)
    y = 750
    for line in text.split('\n'):
        can.drawString(40, y, line[:90])
        y -= 14
        if y < 40:
            can.showPage()
            y = 750
    can.save()
    packet.seek(0)
    return packet.read()
