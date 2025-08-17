# Chemistry Manual Digitizer

A Python-based tool for digitizing chemistry experiment manuals and data. This project helps parse, organize, and digitize experimental chemistry information stored in JSON and other formats for easier accessibility and analysis.

## Features

- **JSON Data Handling:** Stores and manages a collection of chemistry experiments in structured JSON files.
- **Manual Digitizing:** Assists in converting physical or scanned experiment manuals into digital structured data.
- **Experiment Metadata:** Captures essential details like experiment names, steps, reagents, and observations.
- **Lightweight Python Script:** Simple CLI-based execution with minimal dependencies.
- **Extensible Data Format:** Easily adaptable JSON schema for custom experiment records.

## Requirements

- Python 3.x

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/IchigoSolos69/Chemistry-Manual-Digitizer.git
   cd Chemistry-Manual-Digitizer
   ```

2. (Optional) Create and activate a virtual environment.

3. Run the digitizer script:
   ```bash
   python chem_mini_project.py
   ```

## Usage

- The script interacts with the `experiments.json` file, displaying or processing experiment data.
- Modify the JSON file to add new experiments manually or via parsing tools.
- The tool can be customized to suit particular digitization workflows.

## File Structure

```
Chemistry-Manual-Digitizer/
├── chem_mini_project.py      # Main script for digitizing and managing chemistry data
├── experiments.json          # JSON database of experiments
└── README.md                 # This file
```

## Future Enhancements

- GUI for interactive data input and editing.
- Integration with OCR to automate text extraction from scanned manuals.
- Export capabilities to formats like CSV, Excel, or PDFs.
- Support for chemical structure visualization.

***

*"Bringing chemistry manuals to the digital age."*
