# Streamlit showcase implementation notes

## Purpose

This app presents the existing GRC205 business continuity and disaster recovery assessment as a practitioner-oriented, browsable case study. The assessment files remain the source of truth.

## Pages

- **Overview:** scenario scope, key constraints, modelled impact and strategy cost charts, and six workstream cards.
- **Workstreams:** renders each task README from the repository and links to its source folder.
- **Evidence library:** links to the consolidated Word/PDF assessment and repository source.

## Evidence handling

The app uses figures explicitly documented in the repository README: 8-hour and 24-hour modelled disruption impacts, and annual cold, warm and hot package costs. The UI labels these as scenario calculations and not observed organisational results.

No image assets currently exist in the BCDR repository. The first app version therefore uses simple charts derived from documented numbers instead of presenting unrelated or invented screenshots. Add diagrams only when they can be traced to task materials.

## Local setup

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

For Windows PowerShell, create the environment with `py -3 -m venv .venv`, activate `.venv\Scripts\Activate.ps1`, then run `python -m pip install -r requirements.txt` and `streamlit run app.py`.

## Deployment

Configure Streamlit Community Cloud to use this repository's `master` branch and `app.py` as the entry point. The service installs dependencies from `requirements.txt`.

## Public scope

This is a fictional academic simulation. Do not describe proposed controls or modelled outcomes as live operational capability. Review public personal and academic identifiers in the source README before wider promotion.
