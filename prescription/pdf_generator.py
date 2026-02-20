from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from datetime import datetime


def generate_prescription_pdf(prescription_text: str, output_path: str):
    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    # Colors
    primary_color = HexColor("#1a5f7a")
    secondary_color = HexColor("#2c8ba4")
    text_color = HexColor("#333333")
    light_gray = HexColor("#f5f5f5")
    border_color = HexColor("#ddd")

    margin = 40
    content_width = width - (2 * margin)

    # ============ HEADER SECTION ============
    # Header background
    c.setFillColor(primary_color)
    c.rect(0, height - 100, width, 100, fill=True, stroke=False)

    # Clinic/App name
    c.setFillColor(HexColor("#ffffff"))
    c.setFont("Helvetica-Bold", 24)
    c.drawString(margin, height - 45, "🩺 AI Clinical Decision Support")

    c.setFont("Helvetica", 11)
    c.drawString(margin, height - 65, "AI-Powered Medical Prescription")

    # Date on the right
    c.setFont("Helvetica", 10)
    date_str = datetime.now().strftime("%d %B %Y | %I:%M %p")
    c.drawRightString(width - margin, height - 45, date_str)

    # Prescription ID
    prescription_id = datetime.now().strftime("RX%Y%m%d%H%M%S")
    c.drawRightString(width - margin, height - 65, f"ID: {prescription_id}")

    # ============ MAIN CONTENT BORDER ============
    y_position = height - 120

    # Outer border
    c.setStrokeColor(border_color)
    c.setLineWidth(1)
    c.roundRect(margin - 10, 80, content_width + 20, y_position - 70, 10, stroke=True, fill=False)

    y_position -= 20

    # ============ PRESCRIPTION CONTENT ============
    c.setFillColor(text_color)

    lines = prescription_text.strip().split("\n")

    for line in lines:
        stripped = line.strip()

        if y_position < 120:
            # Add page break
            c.showPage()
            c.setFillColor(text_color)
            y_position = height - 60

        # Style different line types
        if stripped.startswith("PRESCRIPTION:"):
            c.setFillColor(primary_color)
            c.setFont("Helvetica-Bold", 16)
            c.drawString(margin, y_position, "📋 PRESCRIPTION")
            y_position -= 25
            # Underline
            c.setStrokeColor(secondary_color)
            c.setLineWidth(2)
            c.line(margin, y_position + 10, margin + 150, y_position + 10)
            y_position -= 10

        elif stripped.startswith("- Patient Condition"):
            c.setFillColor(primary_color)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(margin, y_position, "Patient Condition Summary")
            y_position -= 18
            c.setFillColor(text_color)
            c.setFont("Helvetica", 11)
            condition = stripped.replace("- Patient Condition Summary:", "").strip()
            # Word wrap long text
            y_position = draw_wrapped_text(c, condition, margin + 10, y_position, content_width - 20, 11)
            y_position -= 10

        elif stripped.startswith("- Medicines:"):
            c.setFillColor(primary_color)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(margin, y_position, "💊 Medicines")
            y_position -= 20

        elif stripped.startswith("1.") or stripped.startswith("2.") or stripped.startswith("3.") or stripped.startswith("4.") or stripped.startswith("5."):
            # Medicine items - with text wrapping
            c.setFillColor(text_color)
            c.setFont("Helvetica", 10)
            
            # Calculate how many lines the wrapped text will need
            wrapped_height = calculate_wrapped_height(c, stripped, content_width - 40, 10)
            box_height = max(20, wrapped_height + 10)
            
            # Draw bullet background
            c.setFillColor(light_gray)
            c.roundRect(margin + 5, y_position - box_height + 15, content_width - 20, box_height, 3, fill=True, stroke=False)
            c.setFillColor(text_color)
            
            # Draw wrapped text
            y_position = draw_wrapped_text(c, stripped, margin + 15, y_position, content_width - 40, 10)
            y_position -= 10

        elif stripped.startswith("- General Instructions"):
            c.setFillColor(primary_color)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(margin, y_position, "📌 General Instructions")
            y_position -= 18
            c.setFillColor(text_color)
            c.setFont("Helvetica", 11)
            instruction = stripped.replace("- General Instructions:", "").strip()
            y_position = draw_wrapped_text(c, instruction, margin + 10, y_position, content_width - 20, 11)
            y_position -= 10

        elif stripped.startswith("- Precautions"):
            c.setFillColor(primary_color)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(margin, y_position, "⚠️ Precautions")
            y_position -= 18
            c.setFillColor(text_color)
            c.setFont("Helvetica", 11)
            precaution = stripped.replace("- Precautions:", "").strip()
            y_position = draw_wrapped_text(c, precaution, margin + 10, y_position, content_width - 20, 11)
            y_position -= 10

        elif stripped.startswith("- Follow-up"):
            c.setFillColor(primary_color)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(margin, y_position, "📅 Follow-up Advice")
            y_position -= 18
            c.setFillColor(text_color)
            c.setFont("Helvetica", 11)
            followup = stripped.replace("- Follow-up Advice:", "").strip()
            y_position = draw_wrapped_text(c, followup, margin + 10, y_position, content_width - 20, 11)
            y_position -= 10

        elif stripped.startswith("- Disclaimer"):
            y_position -= 10
            # Disclaimer box
            c.setFillColor(HexColor("#fff3cd"))
            c.roundRect(margin, y_position - 40, content_width, 50, 5, fill=True, stroke=False)
            c.setStrokeColor(HexColor("#ffc107"))
            c.setLineWidth(1)
            c.roundRect(margin, y_position - 40, content_width, 50, 5, fill=False, stroke=True)

            c.setFillColor(HexColor("#856404"))
            c.setFont("Helvetica-Bold", 10)
            c.drawString(margin + 10, y_position, "⚠️ DISCLAIMER")
            c.setFont("Helvetica", 9)
            disclaimer = stripped.replace("- Disclaimer:", "").strip()
            y_position = draw_wrapped_text(c, disclaimer, margin + 10, y_position - 15, content_width - 20, 9)
            y_position -= 30

        elif stripped and not stripped.startswith("-"):
            c.setFillColor(text_color)
            c.setFont("Helvetica", 11)
            c.drawString(margin + 10, y_position, stripped)
            y_position -= 16

        else:
            y_position -= 8

    # ============ FOOTER ============
    c.setFillColor(primary_color)
    c.rect(0, 0, width, 50, fill=True, stroke=False)

    c.setFillColor(HexColor("#ffffff"))
    c.setFont("Helvetica", 9)
    c.drawCentredString(width / 2, 30, "This prescription is AI-generated for educational purposes only.")
    c.drawCentredString(width / 2, 18, "Always consult a qualified healthcare professional before taking any medication.")

    c.showPage()
    c.save()


def draw_wrapped_text(c, text, x, y, max_width, font_size):
    """Helper function to wrap long text within a given width."""
    c.setFont("Helvetica", font_size)
    words = text.split()
    line = ""
    line_height = font_size + 4

    for word in words:
        test_line = f"{line} {word}".strip()
        if c.stringWidth(test_line, "Helvetica", font_size) < max_width:
            line = test_line
        else:
            if line:
                c.drawString(x, y, line)
                y -= line_height
            line = word

    if line:
        c.drawString(x, y, line)
        y -= line_height

    return y


def calculate_wrapped_height(c, text, max_width, font_size):
    """Calculate how tall wrapped text will be without drawing it."""
    words = text.split()
    line = ""
    line_height = font_size + 4
    total_height = line_height  # At least one line

    for word in words:
        test_line = f"{line} {word}".strip()
        if c.stringWidth(test_line, "Helvetica", font_size) < max_width:
            line = test_line
        else:
            if line:
                total_height += line_height
            line = word

    return total_height
