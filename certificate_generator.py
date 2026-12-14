from PIL import Image, ImageDraw, ImageFont
import csv
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from pathlib import Path

def read_participants(path):

    people = []
    seen = set()

    blanks = 0
    dupes = 0

    with open(path, newline="", encoding="utf-8-sig") as f:

        reader = csv.DictReader(f)

        required_columns = {"name", "email", "registration_id", "department"}
        
        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("CSV must contain: name, email, registration_id, department")

        for row in reader:

            # Clean participant name
            name = " ".join((row.get("name") or "").split())

            # Clean email
            email = (row.get("email") or "").strip().lower()

            # Skip blank names
            if not name:
                blanks += 1
                continue

            # Identify duplicates
            key = email or name.lower()

            if key in seen:
                dupes += 1
                continue

            seen.add(key)
            people.append(name)

    return people, blanks, dupes


def generate_test_certificate(participant_name,certificate_number):

    FONT = "fonts/PlayfairDisplay-Bold.ttf"
    NAME_Y = 712

    # Open certificate template
    img = Image.open("certificate_template.png").convert("RGB")

    # Prepare drawing
    draw = ImageDraw.Draw(img)

    # Participant name
    name = participant_name

    # Set initial font size
    font_size = 96
    font = ImageFont.truetype(FONT, font_size)

    # Measure the name's width
    text_width = draw.textbbox((0, 0), name, font=font)[2]

    # Reduce font size until the name fits
    while text_width > img.width * 0.55 and font_size > 48:

        font_size -= 2
        font = ImageFont.truetype(FONT, font_size)

        text_width = draw.textbbox((0, 0), name, font=font)[2]

    # Insert participant name
    draw.text(
        (img.width / 2, NAME_Y),
        name,
        font=font,
        fill=(22, 38, 74),
        anchor="ms"
    )

    # Save certificate
    img.save(f"output/certificate_{certificate_number:03}.png")


def create_pdf():

    output_pdf = "output/all_certificates.pdf"

    # Get all generated certificate images
    certificate_files = sorted(
        Path("output").glob("certificate_*.png")
    )

    # Check if certificates exist
    if not certificate_files:
        print("No certificates found!")
        return

    # Create PDF
    pdf = canvas.Canvas(output_pdf)

    for file in certificate_files:

        img = Image.open(file)
        width, height = img.size

        pdf.setPageSize((width, height))

        pdf.drawImage(
            ImageReader(img),
            0, 0,
            width=width,
            height=height
        )

        pdf.showPage()

    pdf.save()

    print("Combined PDF generated successfully!")

# Main program
if __name__ == "__main__":

    # Clear old certificates
    for old_file in Path("output").glob("certificate_*.png"):
        old_file.unlink()

    # Read participant data
    people, blanks, dupes = read_participants("registrations.csv")

    if not people:
        print("No valid participants found! Please check registrations.csv.")

    else:
        for number, participant in enumerate(people, start=1):
            generate_test_certificate(participant, number)
            print(f"Generated certificate for: {participant}")

        print(f"\nGenerated {len(people)} certificates successfully!")
        print(f"Blank rows skipped: {blanks}")
        print(f"Duplicates skipped: {dupes}")

        create_pdf()