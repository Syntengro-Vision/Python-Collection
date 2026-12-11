# csv2excel

Converts every `.csv` file in a folder to a matching `.xlsx` workbook.

## Usage

```bash
pip install -r ../requirements.txt
python csv2excel.py ./exports              # writes to ./excel_output
python csv2excel.py ./exports -o ./excel   # custom output folder
```

Malformed CSV files are reported and skipped, so one bad file doesn't stop the batch.

---

<sub>Built by <b>Alejandro (Alex) Cortez</b> · Founder &amp; Chief Solutions Architect, <a href="https://syntengrovision.com">Syntengro Vision</a> · San Diego, CA</sub>
