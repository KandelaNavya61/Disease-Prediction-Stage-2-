from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime
import textwrap

def generate_pdf(
        filename,
        patient,
        age,
        gender,
        blood_group,
        contact,
        symptoms,
        prediction,
        confidence,
        doctor
):

    c = canvas.Canvas(filename, pagesize=letter)

    width, height = letter

    margin = 50
    usable_width = width - 2*margin

    # Border
    c.rect(margin, margin, usable_width, height - 2*margin)

    # Date and Report ID
    now = datetime.now()
    date_time = now.strftime("%d-%m-%Y %H:%M:%S")
    report_id = "RP" + now.strftime("%Y%m%d%H%M%S")

    # Title centered
    title = "Disease Prediction Report"
    c.setFont("Helvetica-Bold", 18)
    title_width = c.stringWidth(title)
    c.drawString((width - title_width)/2, height - 80, title)

    # Content start
    c.setFont("Helvetica", 12)
    y = height - 130
    line_space = 22

    def draw_line(text):
        nonlocal y
        wrapped = textwrap.wrap(text, 70)
        for line in wrapped:
            c.drawString(margin + 10, y, line)
            y -= line_space

    draw_line("Report ID: " + report_id)
    draw_line("Report Generated On: " + date_time)

    y -= 10

    draw_line("Patient Name: " + patient)
    draw_line("Age: " + str(age))
    draw_line("Gender: " + gender)
    draw_line("Blood Group: " + blood_group)
    draw_line("Contact Number: " + contact)

    y -= 10

    symptoms_text = ", ".join(symptoms)
    draw_line("Symptoms: " + symptoms_text)

    y -= 10

    draw_line("Predicted Disease: " + prediction)
    draw_line("Confidence: " + str(round(confidence, 2)) + "%")
    draw_line("Recommended Doctor: " + doctor)

    y -= 20

    # Disclaimer
    c.setFont("Helvetica-Oblique", 10)

    disclaimer = (
        "Disclaimer: This report is generated for early disease prediction based on the provided medical "
        "symptoms and is intended for informational purposes only. Please consult a qualified healthcare "
        "professional for proper diagnosis and treatment."
    )

    wrapped = textwrap.wrap(disclaimer, 90)

    for line in wrapped:
        c.drawString(margin + 10, y, line)
        y -= 15

    c.save()








# from reportlab.lib.pagesizes import letter
# from reportlab.pdfgen import canvas
# from datetime import datetime

# def generate_pdf(filename, patient, age, gender, blood_group, contact, symptoms, prediction, confidence, doctor):

#     c = canvas.Canvas(filename, pagesize=letter)

#     # Get current date and time
#     now = datetime.now()
#     date_time = now.strftime("%d-%m-%Y %H:%M:%S")

#     # Title
#     c.setFont("Helvetica-Bold", 16)
#     c.drawString(100, 750, "Disease Prediction Report")

#     # Patient Info
#     c.setFont("Helvetica", 12)
#     c.drawString(100, 710, "Patient Name: " + str(patient))
#     c.drawString(100, 690, "Age: " + str(age))
#     c.drawString(100, 670, "Gender: " + str(gender))
#     c.drawString(100, 650, "Blood Group: " + str(blood_group))
#     c.drawString(100, 630, "Contact Number: " + str(contact))


#     # Prediction Info
#     c.drawString(100, 620, "Predicted Disease: " + str(prediction))
#     c.drawString(100, 600, "Confidence: " + str(round(confidence, 2)) + "%")
#     c.drawString(100, 580, "Recommended Doctor: " + str(doctor))

#     # Date and Time
#     c.drawString(100, 550, "Report Generated On: " + date_time)

#     c.save()

