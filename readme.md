# Certificate Generator

A Python-based Certificate Generator that automatically creates personalized certificates for multiple participants using data from a CSV file.

## Features

- Reads participant details from a CSV file.
- Automatically skips blank participant names.
- Detects and skips duplicate participants using email addresses.
- Generates personalized certificates using a predefined image template.
- Automatically adjusts font size for longer names.
- Saves individual certificates as PNG images.
- Combines all generated certificates into a single PDF.
- Validates required CSV columns.

## Technologies Used

- **Python** – Main programming language.
- **Pillow** – Image processing and text rendering.
- **ReportLab** – PDF generation.
- **CSV** – Participant data management.

## Project Structure

```text
Certificate-Generator/
│
├── fonts/
│   └── PlayfairDisplay-Bold.ttf
│
├── output/
│   ├── certificate_001.png
│   ├── certificate_002.png
│   └── all_certificates.pdf
│
├── certificate_template.png
├── registrations.csv
├── certificate_generator.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone or download this repository.
2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate it on Windows:

   ```bash
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Input Format

The `registrations.csv` file must contain these columns:

| name | email | registration_id | department |
|---|---|---|---|
| Sample Name | sample@email.com | 001 | CSE |

## Usage

Run the following command:

```bash
python certificate_generator.py
```

The program will:

1. Read and validate participant data.
2. Remove blank names and duplicate entries.
3. Generate individual PNG certificates.
4. Save all certificates in the `output/` folder.
5. Combine the certificates into `all_certificates.pdf`.

## Output

- Individual PNG certificates.
- One combined PDF containing all generated certificates.
- A terminal summary showing generated certificates, skipped blank rows, and duplicates.

## Future Improvements

- Add a graphical user interface.
- Allow users to upload custom certificate templates.
- Support multiple font styles and layouts.
- Add email-based certificate distribution.

## Author

Developed as a beginner Python project to automate personalized certificate generation.