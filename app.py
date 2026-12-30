from __future__ import annotations

import html
import inspect
import re
from pathlib import Path
from typing import Any

import pandas as pd
import streamlit as st


ROOT = Path(__file__).parent
REPOSITORY = "ayuba-amadi/grc205-business-continuity-disaster-recovery"
BRANCH = "master"
REPO_URL = f"https://github.com/{REPOSITORY}"
RAW_URL = f"https://raw.githubusercontent.com/{REPOSITORY}/{BRANCH}"

PDF_REPORT_URL = f"{RAW_URL}/final-submission/GRC205_BCDR_Assignment_2025-GCR-12684.pdf"
DOCX_REPORT_URL = f"{REPO_URL}/blob/{BRANCH}/final-submission/GRC205_BCDR_Assignment_2025-GCR-12684.docx"
README_URL = f"{REPO_URL}/blob/{BRANCH}/README.md"
FINAL_FOLDER_URL = f"{REPO_URL}/tree/{BRANCH}/final-submission"

PALETTE = {
    "navy": "#102a43",
    "navy_soft": "#334e68",
    "slate": "#486581",
    "teal": "#0f6b63",
    "teal_dark": "#0b524c",
    "teal_mid": "#2b8a80",
    "teal_light": "#d6ece9",
    "teal_bg": "#edf7f6",
    "blue_muted": "#3a6b8c",
    "surface": "#ffffff",
    "canvas": "#f5f7fa",
    "border": "#d5dde6",
    "amber_text": "#8a4200",
    "amber_border": "#c96a00",
    "amber_bg": "#fff8eb",
    "red_text": "#991b1b",
    "red_border": "#c53030",
    "red_bg": "#fef2f2",
}

TASKS: dict[str, dict[str, Any]] = {
    "Task 1 · Business impact analysis": {
        "number": "01",
        "short_title": "Business impact analysis",
        "directory": "01-business-impact-analysis",
        "marks": "20 marks",
        "status": "Proposed business priorities · hypothetical cost model",
        "purpose": (
            "Prioritise five institute functions by deadline and learner harm, calculate "
            "no-mitigation disruption exposure and map shared technical dependencies."
        ),
        "key_evidence": (
            "Modelled impact reaches NGN 1,200,000 at 8 hours and NGN 3,360,000 at 24 hours "
            "(including a once-only NGN 120,000 exam charge); 15-workstation exam shortfall."
        ),
        "risk_note": "DB01 bottleneck and 15-device gap",
    },
    "Task 2 · Recovery objectives and backups": {
        "number": "02",
        "short_title": "Recovery objectives and backups",
        "directory": "02-recovery-objectives-backups",
        "marks": "15 marks",
        "status": "Proposed RTO/RPO/MTD targets · checkpoint age arithmetic",
        "purpose": (
            "Define numerical RTO, RPO and MTD targets with owner acceptance gates, "
            "evaluate baseline backup ages and design an independent 3-2-1 backup model."
        ),
        "key_evidence": (
            "Baseline DB01 (1 h old) misses F1 (15 min) and F2 (30 min) RPOs; AUTH01 (8 h) "
            "misses conservative F1–F4 targets; shared backup-admin credential risk flagged."
        ),
        "risk_note": "F1/F2 RPO breach & shared admin role",
    },
    "Task 3 · Strategy and budget": {
        "number": "03",
        "short_title": "Strategy and budget",
        "directory": "03-strategy-and-budget",
        "marks": "15 marks",
        "status": "Provisional selection · pending supplier and executive sign-off",
        "purpose": (
            "Compare cold, warm and hot recovery packages including required backup and "
            "testing additions against the NGN 3,000,000 annual budget ceiling."
        ),
        "key_evidence": (
            "Warm site provisionally recommended at NGN 2,100,000/year (NGN 900,000 headroom); "
            "hot site consumes 100% of ceiling and still omits the 15 exam workstations."
        ),
        "risk_note": "Warm site misses F1 2 h / 15 min targets",
    },
    "Task 4 · Continuity and recovery plan": {
        "number": "04",
        "short_title": "Continuity and recovery plan",
        "directory": "04-continuity-recovery-plan",
        "marks": "20 marks",
        "status": "Proposed operating procedures · not activated or exercised",
        "purpose": (
            "Coordinate command activation, single-accountability RACI, 72-hour temporary "
            "services, an ordered DR runbook, stakeholder notices and safe site return."
        ),
        "key_evidence": (
            "11-activity single-A RACI, controlled F1–F5 temporary workflows, 8-step DR "
            "runbook, 176-word proposed learner notice and six return-to-site clearance gates."
        ),
        "risk_note": "Technical restore is not business acceptance",
    },
    "Task 5 · Schedule and tabletop exercise": {
        "number": "05",
        "short_title": "Schedule and tabletop exercise",
        "directory": "05-recovery-schedule-exercise",
        "marks": "15 marks",
        "status": "Modelled baseline schedule · separate simulated tabletop",
        "purpose": (
            "Schedule nine indivisible recovery actions for two technicians, compare "
            "modelled finish times against targets and test four stress injects."
        ),
        "key_evidence": (
            "Modelled LMS01 completes at 11:45 (misses 11:00 exam) and all five at 12:15; "
            "minute-30 DB01 failure makes stress times unknown; 8 proposed actions (0 closed)."
        ),
        "risk_note": "11:00 exam missed; stress times unknown",
    },
    "Task 6 · Governance and KPIs": {
        "number": "06",
        "short_title": "Governance and KPIs",
        "directory": "06-governance-and-kpis",
        "marks": "10 marks",
        "status": "Proposed governance framework · educational standards mapping",
        "purpose": (
            "Assign plan ownership and refresh triggers, schedule 12-month testing, map "
            "NIST SP 800-34 and ISO 22301 themes, define six KPIs and set maturity gates."
        ),
        "key_evidence": (
            "Indicative Level 2 posture targeting verified Level 3 within 12 months; K1 "
            "(4/5) and K2 (4/10) are modelled only, while K3–K6 remain unmeasured."
        ),
        "risk_note": "No live recovery or operational KPI evidence",
    },
}

BIA_FUNCTIONS: list[dict[str, Any]] = [
    {
        "code": "F1",
        "name": "F1 · Teaching & assessment",
        "short": "F1 Teaching",
        "owner": "Academic Director / Examinations Lead",
        "rate_hr": 60_000,
        "exam_fee": 120_000,
        "impact_8h": 600_000,
        "impact_24h": 1_560_000,
        "deadline": "11:00 Day 0 (exam)",
        "rto": "2 h (10:00 Day 0)",
        "rpo": "15 min",
        "mtd": "3 h (11:00 Day 0)",
        "buffer": "1 h",
        "dependency": "LMS01 + DB01 + AUTH01",
        "baseline_finish": "11:45 Day 0 (3 h 45 min)",
        "baseline_rto_status": "Misses RTO by 1 h 45 min; misses MTD by 45 min",
        "baseline_rpo_status": "DB01 1 h (misses by 45 min); AUTH01 8 h (misses by 7 h 45 min)",
        "is_risk": True,
    },
    {
        "code": "F2",
        "name": "F2 · Fees & finance",
        "short": "F2 Finance",
        "owner": "Finance Manager",
        "rate_hr": 40_000,
        "exam_fee": 0,
        "impact_8h": 320_000,
        "impact_24h": 960_000,
        "deadline": "16:00 Day 0 (confirmations)",
        "rto": "4 h (12:00 Day 0)",
        "rpo": "30 min",
        "mtd": "8 h (16:00 Day 0)",
        "buffer": "4 h",
        "dependency": "FIN01 + DB01 + AUTH01",
        "baseline_finish": "11:30 Day 0 (3 h 30 min)",
        "baseline_rto_status": "Technical RTO met (30 min margin); reconciliation still required",
        "baseline_rpo_status": "DB01 1 h (misses by 30 min); AUTH01 8 h (misses by 7 h 30 min)",
        "is_risk": True,
    },
    {
        "code": "F3",
        "name": "F3 · Admissions & registration",
        "short": "F3 Admissions",
        "owner": "Registrar / Admissions Lead",
        "rate_hr": 20_000,
        "exam_fee": 0,
        "impact_8h": 160_000,
        "impact_24h": 480_000,
        "deadline": "18:00 Day 0 (close)",
        "rto": "6 h (14:00 Day 0)",
        "rpo": "1 h",
        "mtd": "10 h (18:00 Day 0)",
        "buffer": "4 h",
        "dependency": "REG01 + DB01 + AUTH01",
        "baseline_finish": "12:15 Day 0 (4 h 15 min)",
        "baseline_rto_status": "Technical RTO met (1 h 45 min margin); MTD met",
        "baseline_rpo_status": "DB01 1 h (at boundary); AUTH01 8 h (misses by 7 h)",
        "is_risk": False,
    },
    {
        "code": "F4",
        "name": "F4 · Staff payroll",
        "short": "F4 Payroll",
        "owner": "HR / Payroll Manager",
        "rate_hr": 10_000,
        "exam_fee": 0,
        "impact_8h": 80_000,
        "impact_24h": 240_000,
        "deadline": "12:00 Day 1 (bank file)",
        "rto": "20 h (04:00 Day 1)",
        "rpo": "4 h",
        "mtd": "28 h (12:00 Day 1)",
        "buffer": "8 h",
        "dependency": "HR01 + DB01 + AUTH01",
        "baseline_finish": "12:15 Day 0 (4 h 15 min)",
        "baseline_rto_status": "Technical RTO met (15 h 45 min margin); dual sign-off required",
        "baseline_rpo_status": "DB01 1 h (met); AUTH01 8 h (misses by 4 h)",
        "is_risk": False,
    },
    {
        "code": "F5",
        "name": "F5 · Records & certificates",
        "short": "F5 Records",
        "owner": "Records Manager",
        "rate_hr": 5_000,
        "exam_fee": 0,
        "impact_8h": 40_000,
        "impact_24h": 120_000,
        "deadline": "48 h internal commitment",
        "rto": "24 h (08:00 Day 1)",
        "rpo": "24 h",
        "mtd": "48 h (08:00 Day 2)",
        "buffer": "24 h",
        "dependency": "FS01 + AUTH01 (no DB01)",
        "baseline_finish": "10:30 Day 0 (2 h 30 min)",
        "baseline_rto_status": "Technical RTO met (21 h 30 min margin); MTD met",
        "baseline_rpo_status": "FS01 9 h and AUTH01 8 h both meet 24 h age target",
        "is_risk": False,
    },
]

STRATEGIES: dict[str, dict[str, Any]] = {
    "Cold site": {
        "base": 600_000,
        "backups": 400_000,
        "testing": 200_000,
        "total": 1_200_000,
        "headroom": 1_800_000,
        "pct_ceiling": 40,
        "first_service": "24–48 hours",
        "data_loss": "Up to 24 hours",
        "recommendation": "Not recommended as primary option",
        "badge_tone": "risk",
        "objective_fit": (
            "Cannot meet F1 (2 h), F2 (4 h), F3 (6 h) or F4 (20 h) technical recovery "
            "targets on the quoted estimate and may breach F5 (24 h). Data loss up to "
            "24 hours exceeds F1–F4 RPOs."
        ),
        "constraints": (
            "Two technicians must build and configure infrastructure before restoring data. "
            "Low annual price does not verify flood separation, equipment availability or "
            "supplier support."
        ),
    },
    "Warm site": {
        "base": 1_500_000,
        "backups": 400_000,
        "testing": 200_000,
        "total": 2_100_000,
        "headroom": 900_000,
        "pct_ceiling": 70,
        "first_service": "3–5 hours",
        "data_loss": "1–6 hours",
        "recommendation": "Provisional recommendation (with exceptions)",
        "badge_tone": "teal",
        "objective_fit": (
            "Provides a faster pre-provisioned platform while preserving NGN 900,000 "
            "uncommitted headroom, but cannot meet F1's 2 h RTO (modelled LMS01 is 11:45) "
            "or guarantee F1 (15 min) and F2 (30 min) RPOs."
        ),
        "constraints": (
            "Requires documented Executive Sponsor acceptance of F1/F2 exceptions, approved "
            "business continuity workarounds, independent protected backups and verified "
            "geographic/supplier separation."
        ),
    },
    "Hot site": {
        "base": 2_400_000,
        "backups": 400_000,
        "testing": 200_000,
        "total": 3_000_000,
        "headroom": 0,
        "pct_ceiling": 100,
        "first_service": "About 1 hour",
        "data_loss": "Up to 15 minutes",
        "recommendation": "At budget ceiling · NGN 0 headroom",
        "badge_tone": "amber",
        "objective_fit": (
            "Strongest quoted technical targets (potentially within F1 2 h RTO and 15 min "
            "RPO if validated), but consumes 100% of the NGN 3,000,000 annual ceiling."
        ),
        "constraints": (
            "Leaves no budget margin for the 15 missing exam workstations, setup, licences "
            "or supplier overheads. Live replication can propagate corruption and still "
            "requires specialist support beyond two local technicians."
        ),
    },
}

BASELINE_SCHEDULE: list[dict[str, Any]] = [
    {"action": "Network", "full_action": "Recovery network", "tech": "Technician 1", "start_min": 0, "end_min": 30, "start_wat": "08:00", "end_wat": "08:30", "duration": 30, "prereq": "None", "critical": "Critical path (LMS01)"},
    {"action": "AUTH01", "full_action": "AUTH01 directory", "tech": "Technician 1", "start_min": 30, "end_min": 60, "start_wat": "08:30", "end_wat": "09:00", "duration": 30, "prereq": "Recovery network", "critical": "Critical path (LMS01)"},
    {"action": "Backup checks", "full_action": "Security & backup checks", "tech": "Technician 1", "start_min": 60, "end_min": 90, "start_wat": "09:00", "end_wat": "09:30", "duration": 30, "prereq": "AUTH01", "critical": "Critical path (LMS01)"},
    {"action": "DB01", "full_action": "DB01 shared database", "tech": "Technician 1", "start_min": 90, "end_min": 180, "start_wat": "09:30", "end_wat": "11:00", "duration": 90, "prereq": "Security & backup checks", "critical": "Critical path (LMS01)"},
    {"action": "FS01 (F5)", "full_action": "FS01 records (F5)", "tech": "Technician 2", "start_min": 90, "end_min": 150, "start_wat": "09:30", "end_wat": "10:30", "duration": 60, "prereq": "AUTH01 + checks (no DB01)", "critical": "Parallel branch"},
    {"action": "FIN01 (F2)", "full_action": "FIN01 finance (F2)", "tech": "Technician 2", "start_min": 180, "end_min": 210, "start_wat": "11:00", "end_wat": "11:30", "duration": 30, "prereq": "DB01", "critical": "Post-DB01 application"},
    {"action": "LMS01 (F1)", "full_action": "LMS01 assessment (F1)", "tech": "Technician 1", "start_min": 180, "end_min": 225, "start_wat": "11:00", "end_wat": "11:45", "duration": 45, "prereq": "DB01", "critical": "Critical path (LMS01)"},
    {"action": "HR01 (F4)", "full_action": "HR01 payroll (F4)", "tech": "Technician 2", "start_min": 210, "end_min": 255, "start_wat": "11:30", "end_wat": "12:15", "duration": 45, "prereq": "DB01", "critical": "Post-DB01 application"},
    {"action": "REG01 (F3)", "full_action": "REG01 admissions (F3)", "tech": "Technician 1", "start_min": 225, "end_min": 255, "start_wat": "11:45", "end_wat": "12:15", "duration": 30, "prereq": "DB01", "critical": "Post-DB01 application"},
]

TABLETOP_INJECTS: list[dict[str, str]] = [
    {
        "minute": "Minute 10",
        "title": "Site closure extended from 72 hours to 5 days (120 hours)",
        "owner": "Incident Commander (advised by Facilities & BC/DR Coordinator)",
        "decision": (
            "Maintain primary-site exclusion, extend continuity arrangements and require a "
            "welfare and staffing review rather than assuming an early re-entry date."
        ),
        "impact": (
            "Prolongs alternate-site reliance, supplier exposure and daily review cycles; "
            "baseline technical restore durations remain unchanged in this inject."
        ),
    },
    {
        "minute": "Minute 20",
        "title": "Alternate-site workstations drop from 25 to 15",
        "owner": "Academic Director (with Incident Commander approval)",
        "decision": (
            "Do not assert that 40 centre-dependent candidates can sit concurrently; "
            "prioritise accessibility, fairness and examination integrity."
        ),
        "impact": (
            "Simultaneous shortfall widens to 25 devices (40 − 15). Requires 25 verified "
            "additional devices, an integrity-checked non-concurrent model or fair rescheduling."
        ),
    },
    {
        "minute": "Minute 30",
        "title": "DB01 incremental fails integrity + unexpected backup-admin logon",
        "owner": "DR Lead, Information Security/IR Lead & Incident Commander",
        "decision": (
            "Halt use of the untrusted DB01 chain, preserve immutable logs and launch IR "
            "triage without presuming a confirmed cyberattack."
        ),
        "impact": (
            "B02 (07:00) is no longer trusted in the stress case. Fallback to B01 (9 h old) "
            "or disconnected Day −3 (63 h old) needs risk acceptance; revised DB01-dependent "
            "finish times and data gaps are unknown and must not be invented."
        ),
    },
    {
        "minute": "Minute 40",
        "title": "Provider confirms successful payments missing from restored FIN01",
        "owner": "Finance Manager (consulting DR & IR Leads)",
        "decision": (
            "Forbid fabricated DB01 entries or final receipts from assertions alone; open "
            "exception-controlled, dual-reviewed reconciliation against provider/bank IDs."
        ),
        "impact": (
            "FIN01 technical restoration is not accepted as a recovered finance service "
            "until reconciliation and Finance Manager sign-off complete."
        ),
    },
]

RACI_ROWS: list[dict[str, str]] = [
    {"activity": "Authorise BC/DR activation", "R": "BC", "A": "IC", "C": "FAC, DR, ACAD", "I": "All owners, COM"},
    {"activity": "Approve temporary examination modality / reschedule", "R": "ACAD, BC", "A": "IC", "C": "FAC, COM, IR", "I": "Learners, DR"},
    {"activity": "Validate backup catalog, provenance and recovery point", "R": "DR", "A": "DR Lead", "C": "IR, FIN, ACAD", "I": "BC, IC"},
    {"activity": "Restore network, identity, database and applications", "R": "DR", "A": "DR Lead", "C": "IR, affected owners", "I": "BC, IC"},
    {"activity": "Accept temporary fee confirmations and reconciliation policy", "R": "FIN, BC", "A": "FIN", "C": "IR, DR", "I": "IC, learners as needed"},
    {"activity": "Approve admissions cutoff and temporary intake", "R": "REG, BC", "A": "REG", "C": "COM, IR", "I": "IC, applicants"},
    {"activity": "Authorise payroll bank submission", "R": "HR, FIN", "A": "HR", "C": "IR, BC", "I": "IC"},
    {"activity": "Approve external stakeholder communications", "R": "COM, BC", "A": "IC", "C": "ACAD, FAC, IR", "I": "Staff, learners, suppliers"},
    {"activity": "Validate business service restoration and cutover", "R": "DR, affected owner", "A": "Affected business owner", "C": "BC, IR", "I": "IC, COM"},
    {"activity": "Clear facility for safe re-entry", "R": "FAC", "A": "FAC", "C": "Utilities, qualified safety personnel", "I": "IC, BC"},
    {"activity": "Authorise return to primary site and end alternate operations", "R": "BC, FAC, DR, owners", "A": "IC", "C": "IR, COM", "I": "All stakeholders"},
]

ROLE_LABELS: dict[str, str] = {
    "All roles": "All roles",
    "IC": "IC · Incident Commander / Executive Sponsor",
    "BC": "BC · BC/DR Coordinator",
    "DR": "DR · DR Lead / Technicians",
    "ACAD": "ACAD · Academic Director",
    "FIN": "FIN · Finance Manager",
    "REG": "REG · Registrar",
    "HR": "HR · HR / Payroll Manager",
    "FAC": "FAC · Facilities Lead",
    "COM": "COM · Communications Lead",
    "IR": "IR · Information Security / IR Lead",
}

CHECKPOINTS: list[dict[str, str]] = [
    {"id": "B01 · DB01 full", "time": "23:00 Day −1", "age": "9 h", "note": "Baseline full image; alone exceeds F1–F4 transactional RPOs."},
    {"id": "B02 · DB01 incremental chain", "time": "07:00 Day 0", "age": "1 h", "note": "Latest DB01 point only if B01 plus every required incremental verifies."},
    {"id": "B03 · AUTH01 snapshot", "time": "00:00 Day 0", "age": "8 h", "note": "Local identity/group changes after midnight may be absent."},
    {"id": "B04 · FS01 full", "time": "23:00 Day −1", "age": "9 h", "note": "Within F5 24 h age target; authenticity and permissions still need checks."},
    {"id": "Disconnected fallback full", "time": "17:00 Day −3", "age": "63 h", "note": "Fallback only; not a substitute for ordinary RPO compliance."},
]

KPI_SUMMARY: list[dict[str, str]] = [
    {"id": "K1", "name": "On-time technical recoveries", "target": "≥90% (F1 100% or signed exception)", "owner": "DR Lead", "status": "Modelled only: 4/5 (80%) — F1 fails; not a live test", "tone": "amber"},
    {"id": "K2", "name": "RPO checkpoint compliance", "target": "100% F1/F2; ≥95% overall", "owner": "DR + Security", "status": "Age model only: 4/10 (40%) — not a verified restore", "tone": "red"},
    {"id": "K3", "name": "Restoration-test coverage", "target": "100% annually; monthly DB01", "owner": "BC/DR Coordinator", "status": "Not measured — no real restores evidenced", "tone": "neutral"},
    {"id": "K4", "name": "Corrective-action closure on time", "target": "≥90%; zero overdue P1", "owner": "BC/DR Coordinator", "status": "Not measured — 8 simulated actions (0 verified closed)", "tone": "neutral"},
    {"id": "K5", "name": "Training & competence completion", "target": "≥95%; 100% command roles", "owner": "HR / Training", "status": "Not measured — actual responder roster absent", "tone": "neutral"},
    {"id": "K6", "name": "Plan currency", "target": "100% reviewed within 12 months", "owner": "BC/DR Coordinator", "status": "Not measured — coursework proposal, not deployed plan", "tone": "neutral"},
]


st.set_page_config(
    page_title="BC/DR Planning and Recovery Simulation",
    page_icon="B",
    layout="wide",
    initial_sidebar_state="auto",
)


def inject_styles() -> None:
    st.markdown(
        f"""
        <style>
          :root {{
            --bc-navy: {PALETTE['navy']};
            --bc-navy-soft: {PALETTE['navy_soft']};
            --bc-slate: {PALETTE['slate']};
            --bc-teal: {PALETTE['teal']};
            --bc-teal-dark: {PALETTE['teal_dark']};
            --bc-teal-bg: {PALETTE['teal_bg']};
            --bc-teal-light: {PALETTE['teal_light']};
            --bc-surface: {PALETTE['surface']};
            --bc-canvas: {PALETTE['canvas']};
            --bc-border: {PALETTE['border']};
            --bc-amber-text: {PALETTE['amber_text']};
            --bc-amber-border: {PALETTE['amber_border']};
            --bc-amber-bg: {PALETTE['amber_bg']};
            --bc-red-text: {PALETTE['red_text']};
            --bc-red-border: {PALETTE['red_border']};
            --bc-red-bg: {PALETTE['red_bg']};
          }}

          /* Base 12 pt (16 px) typography and 1.5 line-height across all visible text */
          html, body, .stApp,
          [data-testid="stAppViewContainer"],
          [data-testid="stMain"],
          [data-testid="stSidebar"] {{
            font-size: 16px !important;
            line-height: 1.5 !important;
            color: var(--bc-navy);
            background-color: var(--bc-canvas);
          }}

          /* Enforce 16px / 1.5 on every visible text element (never scale headings up) */
          [data-testid="stAppViewContainer"] h1,
          [data-testid="stAppViewContainer"] h2,
          [data-testid="stAppViewContainer"] h3,
          [data-testid="stAppViewContainer"] h4,
          [data-testid="stAppViewContainer"] h5,
          [data-testid="stAppViewContainer"] h6,
          [data-testid="stAppViewContainer"] p,
          [data-testid="stAppViewContainer"] li,
          [data-testid="stAppViewContainer"] td,
          [data-testid="stAppViewContainer"] th,
          [data-testid="stAppViewContainer"] label,
          [data-testid="stAppViewContainer"] a,
          [data-testid="stAppViewContainer"] small,
          [data-testid="stAppViewContainer"] blockquote,
          [data-testid="stAppViewContainer"] code,
          [data-testid="stAppViewContainer"] pre,
          [data-testid="stAppViewContainer"] button,
          [data-testid="stAppViewContainer"] input,
          [data-testid="stAppViewContainer"] select,
          [data-testid="stCaptionContainer"],
          [data-testid="stCaptionContainer"] *,
          [data-testid="stMetricLabel"],
          [data-testid="stMetricLabel"] *,
          [data-testid="stMetricValue"],
          [data-testid="stMetricValue"] *,
          [data-testid="stMetricDelta"],
          [data-testid="stMetricDelta"] *,
          [data-testid="stExpander"] summary,
          [data-testid="stExpander"] summary p,
          [data-testid="stRadio"] label,
          [data-testid="stRadio"] p,
          [data-testid="stSelectbox"] label,
          [data-testid="stMultiSelect"] label,
          [data-baseweb="select"] div,
          [data-baseweb="select"] span,
          [data-baseweb="tag"] span,
          [data-baseweb="tab"],
          [data-baseweb="tab"] p,
          [data-testid="stSidebar"] h1,
          [data-testid="stSidebar"] h2,
          [data-testid="stSidebar"] h3,
          [data-testid="stSidebar"] h4,
          [data-testid="stSidebar"] p,
          [data-testid="stSidebar"] li,
          [data-testid="stSidebar"] label,
          [data-testid="stSidebar"] a,
          [data-testid="stSidebar"] button,
          [data-testid="stSidebar"] span:not([data-testid="stIconMaterial"]) {{
            font-size: 16px !important;
            line-height: 1.5 !important;
          }}

          /* Preserve Streamlit Material icon rendering cleanly */
          [data-testid="stIconMaterial"] {{
            font-size: 20px !important;
            line-height: 1 !important;
          }}

          /* Reduce excessive top blank space while keeping header controls usable */
          [data-testid="stHeader"] {{
            background: rgba(245, 247, 250, 0.92);
            backdrop-filter: blur(6px);
            height: 2.75rem;
          }}

          .stMainBlockContainer,
          .block-container {{
            max-width: 1120px !important;
            padding-top: 2.6rem !important;
            padding-bottom: 2.5rem !important;
            padding-left: 1.5rem !important;
            padding-right: 1.5rem !important;
          }}

          [data-testid="stSidebar"] {{
            background-color: var(--bc-surface);
            border-right: 1px solid var(--bc-border);
          }}

          [data-testid="stSidebar"] [data-testid="stSidebarContent"] {{
            padding-top: 1.25rem;
          }}

          /* Typographic hierarchy via weight, color, spacing and borders (not size) */
          [data-testid="stMain"] h1,
          [data-testid="stMain"] h2,
          [data-testid="stMain"] h3,
          [data-testid="stMain"] h4 {{
            color: var(--bc-navy);
            font-weight: 700 !important;
            letter-spacing: 0.015em;
            text-align: left !important;
            margin-top: 1.35rem;
            margin-bottom: 0.5rem;
          }}

          [data-testid="stMain"] h2 {{
            border-top: 1px solid var(--bc-border);
            padding-top: 0.95rem;
            margin-top: 1.6rem;
          }}

          [data-testid="stMain"] h3 {{
            border-left: 3px solid var(--bc-teal);
            padding-left: 0.65rem;
          }}

          [data-testid="stCaptionContainer"],
          [data-testid="stCaptionContainer"] p {{
            color: var(--bc-slate) !important;
            text-align: left !important;
          }}

          /* Justify multi-line prose paragraphs; keep short labels/links left-aligned */
          .bc-prose {{
            text-align: justify;
            text-justify: inter-word;
            hyphens: auto;
            color: var(--bc-navy);
            margin: 0 0 0.75rem 0;
          }}

          .bc-prose:last-child {{
            margin-bottom: 0;
          }}

          .bc-left {{
            text-align: left !important;
          }}

          /* Hero banner */
          .bc-hero {{
            background: linear-gradient(135deg, #ffffff 0%, #f0f7f6 100%);
            border: 1px solid var(--bc-border);
            border-top: 4px solid var(--bc-teal);
            border-radius: 12px;
            padding: 1.35rem 1.5rem;
            margin: 0 0 1rem 0;
            box-shadow: 0 2px 10px rgba(16, 42, 67, 0.04);
          }}

          .bc-hero-compact {{
            padding: 1rem 1.25rem;
            margin: 0 0 0.9rem 0;
          }}

          .bc-eyebrow {{
            color: var(--bc-teal);
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            text-align: left;
            margin: 0 0 0.35rem 0;
          }}

          .bc-hero-title {{
            color: var(--bc-navy);
            font-weight: 800;
            letter-spacing: 0.015em;
            text-align: left;
            margin: 0 0 0.55rem 0;
            padding-bottom: 0.55rem;
            border-bottom: 1px solid var(--bc-border);
          }}

          .bc-pill-row {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-top: 0.85rem;
          }}

          .bc-pill {{
            display: inline-block;
            padding: 0.25rem 0.7rem;
            border-radius: 6px;
            font-weight: 600;
            letter-spacing: 0.03em;
            text-align: left;
            border: 1px solid var(--bc-teal-light);
            background: var(--bc-teal-bg);
            color: var(--bc-teal-dark);
          }}

          .bc-pill-amber {{
            border-color: #f0c36d;
            background: var(--bc-amber-bg);
            color: var(--bc-amber-text);
          }}

          .bc-pill-red {{
            border-color: #f5b7b7;
            background: var(--bc-red-bg);
            color: var(--bc-red-text);
          }}

          .bc-pill-neutral {{
            border-color: var(--bc-border);
            background: #f8fafc;
            color: var(--bc-slate);
          }}

          /* Scenario notice */
          .bc-notice {{
            background: var(--bc-amber-bg);
            border: 1px solid #f0c36d;
            border-left: 4px solid var(--bc-amber-border);
            border-radius: 8px;
            padding: 0.9rem 1.15rem;
            margin: 0 0 1.35rem 0;
          }}

          .bc-notice-title {{
            color: var(--bc-amber-text);
            font-weight: 700;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            text-align: left;
            margin: 0 0 0.25rem 0;
          }}

          .bc-notice p {{
            color: var(--bc-navy);
            margin: 0;
          }}

          /* Section header strip */
          .bc-section-head {{
            border-top: 1px solid var(--bc-border);
            padding-top: 1rem;
            margin: 1.5rem 0 0.85rem 0;
          }}

          .bc-section-head-first {{
            border-top: none;
            padding-top: 0;
            margin-top: 0.25rem;
          }}

          .bc-section-label {{
            color: var(--bc-teal);
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            text-align: left;
            margin: 0 0 0.2rem 0;
          }}

          .bc-section-title {{
            color: var(--bc-navy);
            font-weight: 700;
            letter-spacing: 0.01em;
            text-align: left;
            margin: 0;
          }}

          /* 4-column and 3-column responsive KPI / Metric grids */
          .bc-metric-grid {{
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.9rem;
            margin: 0 0 1.25rem 0;
          }}

          .bc-metric-grid-3 {{
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.9rem;
            margin: 0.4rem 0 1rem 0;
          }}

          .bc-metric-card {{
            background: var(--bc-surface);
            border: 1px solid var(--bc-border);
            border-top: 3px solid var(--bc-teal);
            border-radius: 10px;
            padding: 0.95rem 1rem;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            box-sizing: border-box;
            transition: border-color 150ms ease, box-shadow 150ms ease;
          }}

          .bc-metric-card:hover {{
            border-color: var(--bc-teal);
            box-shadow: 0 4px 14px rgba(16, 42, 67, 0.06);
          }}

          .bc-metric-card-risk {{
            border-top-color: var(--bc-amber-border);
            background: #fffdf8;
          }}

          .bc-metric-label {{
            color: var(--bc-slate);
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            text-align: left;
            margin: 0 0 0.35rem 0;
          }}

          .bc-metric-value {{
            color: var(--bc-navy);
            font-weight: 800;
            text-align: left;
            margin: 0 0 0.3rem 0;
          }}

          .bc-metric-card-risk .bc-metric-value {{
            color: var(--bc-amber-text);
          }}

          .bc-metric-sub {{
            color: var(--bc-slate);
            font-weight: 400;
            text-align: left;
            margin: 0;
          }}

          /* Content & info panels */
          .bc-panel {{
            background: var(--bc-surface);
            border: 1px solid var(--bc-border);
            border-radius: 10px;
            padding: 1.1rem 1.2rem;
            margin-bottom: 0.9rem;
            box-sizing: border-box;
          }}

          .bc-panel-teal {{
            border-left: 4px solid var(--bc-teal);
          }}

          .bc-panel-amber {{
            background: var(--bc-amber-bg);
            border-color: #f0c36d;
            border-left: 4px solid var(--bc-amber-border);
          }}

          .bc-panel-red {{
            background: var(--bc-red-bg);
            border-color: #f5b7b7;
            border-left: 4px solid var(--bc-red-border);
          }}

          .bc-panel-title {{
            color: var(--bc-navy);
            font-weight: 700;
            text-align: left;
            margin: 0 0 0.5rem 0;
          }}

          /* Workstream cards aligned cleanly across rows */
          .bc-ws-card {{
            background: var(--bc-surface);
            border: 1px solid var(--bc-border);
            border-top: 3px solid var(--bc-teal);
            border-radius: 10px;
            padding: 1.05rem 1.1rem 1rem 1.1rem;
            margin-bottom: 0.5rem;
            box-sizing: border-box;
            min-height: 452px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            transition: border-color 150ms ease, box-shadow 150ms ease;
          }}

          .bc-ws-card:hover {{
            border-color: var(--bc-teal);
            box-shadow: 0 6px 18px rgba(16, 42, 67, 0.07);
          }}

          .bc-ws-top {{
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            gap: 0.5rem;
            margin-bottom: 0.35rem;
          }}

          .bc-ws-num {{
            color: var(--bc-teal);
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            text-align: left;
          }}

          .bc-ws-marks {{
            color: var(--bc-slate);
            font-weight: 600;
            text-align: left;
          }}

          .bc-ws-title {{
            color: var(--bc-navy);
            font-weight: 700;
            text-align: left;
            margin: 0 0 0.55rem 0;
            padding-bottom: 0.5rem;
            border-bottom: 1px solid var(--bc-border);
          }}

          .bc-ws-meta-label {{
            color: var(--bc-slate);
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            text-align: left;
            margin: 0.55rem 0 0.2rem 0;
          }}

          .bc-ws-risk {{
            margin-top: 0.75rem;
            padding: 0.45rem 0.65rem;
            border-radius: 6px;
            background: var(--bc-amber-bg);
            border-left: 3px solid var(--bc-amber-border);
            color: var(--bc-amber-text);
            font-weight: 600;
            text-align: left;
          }}

          /* Evidence cards */
          .bc-ev-card {{
            background: var(--bc-surface);
            border: 1px solid var(--bc-border);
            border-top: 3px solid var(--bc-teal);
            border-radius: 10px;
            padding: 1.1rem 1.2rem;
            min-height: 170px;
            margin-bottom: 0.6rem;
            box-sizing: border-box;
          }}

          /* Styled buttons and link buttons with clear focus states */
          div[data-testid="stButton"] button,
          div[data-testid="stLinkButton"] a {{
            border-radius: 8px !important;
            font-weight: 600 !important;
            text-align: left !important;
            min-height: 44px !important;
            padding: 0.5rem 0.95rem !important;
            border: 1px solid var(--bc-teal) !important;
            background-color: var(--bc-teal) !important;
            color: #ffffff !important;
            transition: background-color 150ms ease, border-color 150ms ease, box-shadow 150ms ease !important;
          }}

          div[data-testid="stButton"] button p,
          div[data-testid="stLinkButton"] a p {{
            color: #ffffff !important;
            font-weight: 600 !important;
            text-align: center !important;
          }}

          div[data-testid="stButton"] button:hover,
          div[data-testid="stLinkButton"] a:hover {{
            background-color: var(--bc-teal-dark) !important;
            border-color: var(--bc-teal-dark) !important;
            box-shadow: 0 4px 12px rgba(11, 82, 76, 0.2) !important;
          }}

          div[data-testid="stButton"] button[kind="secondary"] {{
            background-color: var(--bc-surface) !important;
            color: var(--bc-teal-dark) !important;
            border: 1px solid var(--bc-teal) !important;
          }}

          div[data-testid="stButton"] button[kind="secondary"] p {{
            color: var(--bc-teal-dark) !important;
          }}

          div[data-testid="stButton"] button[kind="secondary"]:hover {{
            background-color: var(--bc-teal-bg) !important;
          }}

          /* Sidebar quick-jump navigation buttons stay left-aligned */
          [data-testid="stSidebar"] div[data-testid="stButton"] button {{
            justify-content: flex-start !important;
            text-align: left !important;
            padding: 0.45rem 0.75rem !important;
          }}

          [data-testid="stSidebar"] div[data-testid="stButton"] button p {{
            text-align: left !important;
          }}

          /* Spacer used only on desktop beside selectbox label */
          .bc-desktop-label-spacer {{
            height: 1.95rem;
          }}

          /* Focus states for keyboard accessibility */
          div[data-testid="stButton"] button:focus-visible,
          div[data-testid="stLinkButton"] a:focus-visible,
          a:focus-visible,
          summary:focus-visible,
          [role="radio"]:focus-visible,
          [role="tab"]:focus-visible,
          [data-baseweb="select"] *:focus-visible {{
            outline: 2px solid var(--bc-teal-dark) !important;
            outline-offset: 2px !important;
          }}

          /* Expanders */
          [data-testid="stExpander"] {{
            background: var(--bc-surface);
            border: 1px solid var(--bc-border) !important;
            border-radius: 10px !important;
            margin-bottom: 0.75rem;
          }}

          [data-testid="stExpander"] summary {{
            font-weight: 600 !important;
            color: var(--bc-navy) !important;
            padding: 0.65rem 0.9rem !important;
          }}

          /* Clean tables with horizontal scroll safety on narrow screens */
          .bc-table-wrap {{
            width: 100%;
            overflow-x: auto;
            -webkit-overflow-scrolling: touch;
            margin: 0.65rem 0 1rem 0;
            border: 1px solid var(--bc-border);
            border-radius: 10px;
            background: var(--bc-surface);
          }}

          .bc-table {{
            width: 100%;
            border-collapse: collapse;
            min-width: 520px;
          }}

          .bc-table th {{
            background: #eef3f7;
            color: var(--bc-navy);
            font-weight: 700;
            text-align: left;
            padding: 0.65rem 0.85rem;
            border-bottom: 2px solid var(--bc-border);
            vertical-align: top;
          }}

          .bc-table td {{
            color: var(--bc-navy);
            text-align: left;
            padding: 0.65rem 0.85rem;
            border-bottom: 1px solid #e6edf3;
            vertical-align: top;
          }}

          .bc-table tr:last-child td {{
            border-bottom: none;
          }}

          .bc-table tr.bc-row-risk td {{
            background: #fffaf0;
          }}

          .bc-table tr.bc-row-total td {{
            background: #edf7f6;
            font-weight: 700;
            border-top: 2px solid var(--bc-teal);
          }}

          .bc-num-cell {{
            text-align: right !important;
            white-space: nowrap;
            font-variant-numeric: tabular-nums;
          }}

          /* Markdown rendered workstream tables and justified body text */
          [data-testid="stMain"] [data-testid="stMarkdownContainer"] {{
            max-width: 100%;
            overflow-x: auto;
          }}

          [data-testid="stMain"] [data-testid="stMarkdownContainer"] table {{
            width: 100%;
            border-collapse: collapse;
            background: var(--bc-surface);
            border: 1px solid var(--bc-border);
            margin: 0.75rem 0 1rem 0;
          }}

          [data-testid="stMain"] [data-testid="stMarkdownContainer"] th {{
            background: #eef3f7;
            color: var(--bc-navy);
            font-weight: 700;
            text-align: left;
            padding: 0.6rem 0.75rem;
            border: 1px solid var(--bc-border);
          }}

          [data-testid="stMain"] [data-testid="stMarkdownContainer"] td {{
            color: var(--bc-navy);
            text-align: left;
            padding: 0.6rem 0.75rem;
            border: 1px solid #e2e8f0;
            vertical-align: top;
          }}

          [data-testid="stMain"] [data-testid="stMarkdownContainer"] blockquote {{
            background: var(--bc-surface);
            border-left: 4px solid var(--bc-teal);
            border-radius: 0 8px 8px 0;
            padding: 0.85rem 1.1rem;
            margin: 0.75rem 0 1rem 0;
            color: var(--bc-navy);
          }}

          [data-testid="stMain"] [data-testid="stMarkdownContainer"] blockquote p {{
            text-align: justify;
            text-justify: inter-word;
          }}

          /* Dependency flow diagram derived from Task 1 Mermaid */
          .bc-flow-box {{
            background: var(--bc-surface);
            border: 1px solid var(--bc-border);
            border-radius: 10px;
            padding: 1rem 1.1rem;
            margin: 0.75rem 0 1rem 0;
          }}

          .bc-flow-chain {{
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.65rem;
            margin-bottom: 0.85rem;
          }}

          .bc-flow-node {{
            background: var(--bc-teal-bg);
            border: 1px solid var(--bc-teal-light);
            border-left: 4px solid var(--bc-teal);
            border-radius: 8px;
            padding: 0.65rem 0.8rem;
            text-align: left;
          }}

          .bc-flow-node-warn {{
            background: var(--bc-amber-bg);
            border-color: #f0c36d;
            border-left-color: var(--bc-amber-border);
          }}

          .bc-flow-branches {{
            display: grid;
            grid-template-columns: 1.6fr 1fr;
            gap: 0.75rem;
            margin-bottom: 0.75rem;
          }}

          .bc-flow-group {{
            background: #f8fafc;
            border: 1px solid var(--bc-border);
            border-radius: 8px;
            padding: 0.75rem 0.9rem;
          }}

          .bc-flow-parallel {{
            background: var(--bc-surface);
            border: 1px dashed var(--bc-teal);
            border-radius: 8px;
            padding: 0.75rem 0.9rem;
          }}

          /* Sidebar styling */
          .bc-sidebar-brand {{
            border-bottom: 2px solid var(--bc-teal);
            padding-bottom: 0.65rem;
            margin-bottom: 0.85rem;
          }}

          .bc-sidebar-title {{
            color: var(--bc-navy);
            font-weight: 800;
            letter-spacing: 0.02em;
            text-align: left;
            margin: 0;
          }}

          .bc-sidebar-sub {{
            color: var(--bc-slate);
            font-weight: 500;
            text-align: left;
            margin: 0.15rem 0 0 0;
          }}

          .bc-sidebar-note {{
            background: var(--bc-amber-bg);
            border: 1px solid #f0c36d;
            border-left: 3px solid var(--bc-amber-border);
            border-radius: 6px;
            padding: 0.65rem 0.75rem;
            margin-top: 0.75rem;
            color: var(--bc-navy);
            text-align: left;
          }}

          /* Footer */
          .bc-footer {{
            border-top: 1px solid var(--bc-border);
            margin-top: 1.75rem;
            padding-top: 0.9rem;
            color: var(--bc-slate);
            text-align: left;
          }}

          /* Chart container card */
          .bc-chart-card {{
            background: var(--bc-surface);
            border: 1px solid var(--bc-border);
            border-radius: 10px;
            padding: 1rem 1.1rem 0.5rem 1.1rem;
            margin-bottom: 0.75rem;
          }}

          /* Reduced motion support */
          @media (prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{
              transition-duration: 0.01ms !important;
              animation-duration: 0.01ms !important;
              scroll-behavior: auto !important;
            }}
          }}

          /* Tablet and mobile responsive stacking */
          @media (max-width: 960px) {{
            .bc-metric-grid {{
              grid-template-columns: repeat(2, minmax(0, 1fr));
            }}
            .bc-flow-chain {{
              grid-template-columns: repeat(2, minmax(0, 1fr));
            }}
            .bc-flow-branches {{
              grid-template-columns: 1fr;
            }}
            .bc-ws-card {{
              min-height: 0;
            }}
          }}

          @media (max-width: 768px) {{
            .bc-desktop-label-spacer {{
              display: none;
            }}
            .bc-metric-grid-3 {{
              grid-template-columns: 1fr;
            }}
          }}

          @media (max-width: 640px) {{
            .stMainBlockContainer,
            .block-container {{
              padding-top: 2.3rem !important;
              padding-left: 0.85rem !important;
              padding-right: 0.85rem !important;
            }}
            .bc-hero {{
              padding: 1rem 1rem;
            }}
            .bc-metric-grid {{
              grid-template-columns: 1fr;
            }}
            .bc-flow-chain {{
              grid-template-columns: 1fr;
            }}
            .bc-ev-card {{
              min-height: 0;
            }}
            .bc-table {{
              min-width: 440px;
            }}
          }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def format_ngn(amount: int) -> str:
    return f"NGN {amount:,}"


def stretch_kwargs(fn: Any) -> dict[str, Any]:
    """Use width='stretch' on Streamlit >=1.49 and fall back to use_container_width on >=1.38."""
    if "width" in inspect.signature(fn).parameters:
        return {"width": "stretch"}
    return {"use_container_width": True}


def vega_base_config() -> dict[str, Any]:
    return {
        "background": "transparent",
        "font": "system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
        "axis": {
            "labelFontSize": 16,
            "titleFontSize": 16,
            "labelLineHeight": 24,
            "titleLineHeight": 24,
            "labelColor": PALETTE["navy"],
            "titleColor": PALETTE["navy"],
            "titleFontWeight": 700,
            "gridColor": "#e2e8f0",
            "domainColor": "#9fb3c8",
            "tickColor": "#9fb3c8",
            "labelPadding": 8,
            "titlePadding": 10,
            "labelLimit": 220,
        },
        "legend": {
            "labelFontSize": 16,
            "titleFontSize": 16,
            "labelLineHeight": 24,
            "titleLineHeight": 24,
            "labelColor": PALETTE["navy"],
            "titleColor": PALETTE["navy"],
            "titleFontWeight": 700,
            "orient": "top",
            "direction": "vertical",
            "symbolSize": 140,
            "labelLimit": 320,
            "titleLimit": 320,
            "padding": 4,
        },
        "header": {
            "labelFontSize": 16,
            "titleFontSize": 16,
            "labelColor": PALETTE["navy"],
            "titleColor": PALETTE["navy"],
        },
        "title": {
            "fontSize": 16,
            "subtitleFontSize": 16,
            "color": PALETTE["navy"],
            "subtitleColor": PALETTE["slate"],
            "fontWeight": 700,
            "anchor": "start",
        },
        "text": {
            "fontSize": 16,
            "fontWeight": 600,
        },
        "view": {"stroke": "transparent"},
    }


def render_section_header(eyebrow: str, title: str, first: bool = False) -> None:
    cls = "bc-section-head bc-section-head-first" if first else "bc-section-head"
    st.markdown(
        f"""
        <div class="{cls}">
          <div class="bc-section-label">{html.escape(eyebrow)}</div>
          <div class="bc-section-title">{html.escape(title)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_hero(compact: bool = False) -> None:
    if compact:
        st.markdown(
            """
            <section class="bc-hero bc-hero-compact" aria-label="Case study banner">
              <div class="bc-eyebrow">GRC205 · Incident Management and Business Continuity</div>
              <div class="bc-hero-title">Northbridge Skills Institute — Business Continuity and Disaster Recovery</div>
              <div class="bc-pill-row" style="margin-top: 0.45rem;">
                <span class="bc-pill">Fictional scenario</span>
                <span class="bc-pill bc-pill-amber">Modelled assessment results</span>
                <span class="bc-pill bc-pill-neutral">Academic coursework · not live operations</span>
              </div>
            </section>
            """,
            unsafe_allow_html=True,
        )
        return

    st.markdown(
        """
        <section class="bc-hero" aria-label="Case study overview banner">
          <div class="bc-eyebrow">GRC205 · Incident Management and Business Continuity</div>
          <div class="bc-hero-title">Business Continuity and Disaster Recovery Case Study</div>
          <p class="bc-prose">
            A structured practitioner walkthrough of the Northbridge Skills Institute flood and
            power-failure exercise. Beginning at 08:00 WAT on Day 0, the assessment connects
            business impact analysis, recovery objectives, backup resilience, budgeted recovery
            strategy, coordinated continuity procedures, two-technician scheduling, a simulated
            tabletop stress test and long-term governance.
          </p>
          <div class="bc-pill-row">
            <span class="bc-pill">Fictional provider: Northbridge Skills Institute</span>
            <span class="bc-pill bc-pill-amber">Modelled financial &amp; recovery outputs</span>
            <span class="bc-pill bc-pill-neutral">Six documented workstreams</span>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_scope_notice() -> None:
    st.markdown(
        """
        <aside class="bc-notice" role="note" aria-label="Scenario and evidence scope notice">
          <div class="bc-notice-title">Fictional scenario · academic assessment boundary</div>
          <p class="bc-prose">
            Northbridge Skills Institute and the Day 0 flooding incident are fictional. All
            financial figures, backup checkpoint comparisons, recovery timings and tabletop
            decisions shown here are modelled academic assessment outputs rather than observed
            losses, live system tests or proof of an implemented organisational continuity
            programme.
          </p>
        </aside>
        """,
        unsafe_allow_html=True,
    )


def render_dependency_diagram() -> None:
    st.markdown(
        """
        <div class="bc-flow-box" role="region" aria-label="Documented technical dependency sequence and parallel business continuity">
          <div class="bc-section-label">Derived from Task 1 · planning depiction (not a measured trace)</div>
          <div class="bc-panel-title">Shared technical prerequisites and parallel business continuity</div>
          <div class="bc-flow-chain">
            <div class="bc-flow-node">
              <strong>1. Recovery network</strong><br/>30 min · T1<br/>No prerequisite
            </div>
            <div class="bc-flow-node">
              <strong>2. AUTH01 directory</strong><br/>30 min · T1<br/>Blocks all 5 functions
            </div>
            <div class="bc-flow-node">
              <strong>3. Security &amp; backup checks</strong><br/>30 min · T1<br/>Validates B01–B04 chain
            </div>
            <div class="bc-flow-node bc-flow-node-warn">
              <strong>4. DB01 shared database</strong><br/>90 min · T1<br/>Bottleneck for F1–F4
            </div>
          </div>
          <div class="bc-flow-branches">
            <div class="bc-flow-group">
              <strong>Dependent on DB01 (after 11:00 in baseline)</strong>
              <ul style="margin: 0.35rem 0 0 1.2rem; padding: 0;">
                <li><strong>LMS01 → F1 Teaching &amp; assessment</strong> (45 min · finishes 11:45)</li>
                <li><strong>FIN01 → F2 Fees &amp; finance</strong> (30 min · finishes 11:30)</li>
                <li><strong>REG01 → F3 Admissions</strong> (30 min · finishes 12:15)</li>
                <li><strong>HR01 → F4 Staff payroll</strong> (45 min · finishes 12:15)</li>
              </ul>
            </div>
            <div class="bc-flow-group">
              <strong>Independent of DB01 (after checks)</strong>
              <ul style="margin: 0.35rem 0 0 1.2rem; padding: 0;">
                <li><strong>FS01 → F5 Records &amp; certificates</strong> (60 min · T2 · finishes 10:30)</li>
                <li>Requires AUTH01 and security/backup checks, not DB01.</li>
              </ul>
            </div>
          </div>
          <div class="bc-flow-parallel">
            <strong>Parallel business coordination (M365 mobile email · distinct from the two technicians):</strong>
            <p class="bc-prose" style="margin-top: 0.25rem;">
              While technicians follow the sequential technical chain, business coordinators run
              owner-approved temporary workflows for F1 examination decisions, F2 payment-provider
              reconciliation, F3 time-stamped admissions intake, F4 verified payroll preparation
              and F5 authenticated record requests. Microsoft 365 mobile email supports
              coordination but does not replace local AUTH01 authentication.
            </p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_impact_explorer(key_prefix: str) -> None:
    st.markdown(
        '<p class="bc-prose">Compare the documented Task 1 no-mitigation financial exposure across '
        "the 8-hour window (08:00–16:00 Day 0) and 24-hour window (08:00 Day 0–08:00 Day 1). "
        "Hourly rates apply strictly to the first 24 hours; the NGN 120,000 examination "
        "rescheduling charge applies once to F1 when an acceptable 11:00 assessment is unavailable.</p>",
        unsafe_allow_html=True,
    )

    ctrl_a, ctrl_b = st.columns([1.2, 1.3], gap="medium")
    with ctrl_a:
        window_mode = st.radio(
            "Comparison window (modelled no-mitigation scenario)",
            ["Side-by-side (8 h vs 24 h)", "8-hour window", "24-hour window"],
            horizontal=False,
            key=f"{key_prefix}_impact_window",
        )
    with ctrl_b:
        all_labels = [f["name"] for f in BIA_FUNCTIONS]
        selected_names = st.multiselect(
            "Include functions in comparison",
            options=all_labels,
            default=all_labels,
            key=f"{key_prefix}_impact_funcs",
        )

    active_funcs = [f for f in BIA_FUNCTIONS if f["name"] in selected_names]
    if not active_funcs:
        st.markdown(
            '<div class="bc-panel bc-panel-amber"><strong>No functions selected.</strong> '
            "Select at least one business function above to view modelled impact calculations.</div>",
            unsafe_allow_html=True,
        )
        return

    total_rate = sum(f["rate_hr"] for f in active_funcs)
    total_8h = sum(f["impact_8h"] for f in active_funcs)
    total_24h = sum(f["impact_24h"] for f in active_funcs)
    exam_included = any(f["code"] == "F1" for f in active_funcs)

    summary_html = (
        '<div class="bc-metric-grid-3">'
        f'<div class="bc-metric-card"><div class="bc-metric-label">Selected hourly rate</div>'
        f'<div class="bc-metric-value">{format_ngn(total_rate)} / h</div>'
        f'<div class="bc-metric-sub">{len(active_funcs)} of 5 functions selected</div></div>'
        f'<div class="bc-metric-card"><div class="bc-metric-label">8-hour modelled exposure</div>'
        f'<div class="bc-metric-value">{format_ngn(total_8h)}</div>'
        f'<div class="bc-metric-sub">{"Includes NGN 120,000 once-only exam fee" if exam_included else "No F1 exam charge in selection"}</div></div>'
        f'<div class="bc-metric-card bc-metric-card-risk"><div class="bc-metric-label">24-hour modelled exposure</div>'
        f'<div class="bc-metric-value">{format_ngn(total_24h)}</div>'
        f'<div class="bc-metric-sub">Do not extrapolate beyond 24 hours</div></div>'
        "</div>"
    )
    st.markdown(summary_html, unsafe_allow_html=True)

    chart_rows: list[dict[str, Any]] = []
    for f in active_funcs:
        if window_mode in ("Side-by-side (8 h vs 24 h)", "8-hour window"):
            chart_rows.append(
                {
                    "Function": f["short"],
                    "Window": "8 hours (08:00–16:00)",
                    "Impact (NGN)": f["impact_8h"],
                    "ImpactM": round(f["impact_8h"] / 1_000_000, 3),
                    "Label": format_ngn(f["impact_8h"]),
                    "Order": int(f["code"][1]),
                }
            )
        if window_mode in ("Side-by-side (8 h vs 24 h)", "24-hour window"):
            chart_rows.append(
                {
                    "Function": f["short"],
                    "Window": "24 hours (Day 0–Day 1)",
                    "Impact (NGN)": f["impact_24h"],
                    "ImpactM": round(f["impact_24h"] / 1_000_000, 3),
                    "Label": format_ngn(f["impact_24h"]),
                    "Order": int(f["code"][1]),
                }
            )

    df_chart = pd.DataFrame(chart_rows)
    bar_height = max(220, len(active_funcs) * (76 if window_mode == "Side-by-side (8 h vs 24 h)" else 52))

    encoding: dict[str, Any] = {
        "y": {
            "field": "Function",
            "type": "nominal",
            "sort": {"field": "Order", "order": "ascending"},
            "title": None,
        },
        "x": {
            "field": "Impact (NGN)",
            "type": "quantitative",
            "title": "Modelled impact (NGN)",
            "axis": {"format": ",.0f", "tickCount": 4},
        },
        "color": {
            "field": "Window",
            "type": "nominal",
            "title": "Duration window",
            "scale": {
                "domain": ["8 hours (08:00–16:00)", "24 hours (Day 0–Day 1)"],
                "range": [PALETTE["teal"], PALETTE["blue_muted"]],
            },
        },
        "tooltip": [
            {"field": "Function", "type": "nominal"},
            {"field": "Window", "type": "nominal"},
            {"field": "Label", "type": "nominal", "title": "Modelled impact"},
        ],
    }
    if window_mode == "Side-by-side (8 h vs 24 h)":
        encoding["yOffset"] = {"field": "Window", "type": "nominal"}

    spec = {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "width": "container",
        "height": bar_height,
        "mark": {"type": "bar", "cornerRadiusEnd": 4},
        "encoding": encoding,
        "config": vega_base_config(),
    }

    st.vega_lite_chart(df_chart, spec, theme=None, **stretch_kwargs(st.vega_lite_chart))
    st.caption(
        "Source: Task 1 BIA calculations (modelled no-recovery/no-continuity outputs; "
        "not observed financial losses)."
    )

    with st.expander("View worked function-by-function impact table and model limits"):
        rows_html = ""
        for f in active_funcs:
            note_8 = (
                f"{f['rate_hr']:,} × 8 + 120,000"
                if f["exam_fee"]
                else f"{f['rate_hr']:,} × 8"
            )
            note_24 = (
                f"{f['rate_hr']:,} × 24 + 120,000"
                if f["exam_fee"]
                else f"{f['rate_hr']:,} × 24"
            )
            row_cls = ' class="bc-row-risk"' if f["code"] == "F1" else ""
            rows_html += (
                f"<tr{row_cls}>"
                f"<td><strong>{html.escape(f['name'])}</strong><br/>{html.escape(f['deadline'])}</td>"
                f'<td class="bc-num-cell">{f["rate_hr"]:,}</td>'
                f"<td>{note_8}</td>"
                f'<td class="bc-num-cell">{f["impact_8h"]:,}</td>'
                f"<td>{note_24}</td>"
                f'<td class="bc-num-cell">{f["impact_24h"]:,}</td>'
                "</tr>"
            )
        rows_html += (
            '<tr class="bc-row-total">'
            "<td>Selected total</td>"
            f'<td class="bc-num-cell">{total_rate:,}</td>'
            "<td>Sum (exam fee once)</td>"
            f'<td class="bc-num-cell">{total_8h:,}</td>'
            "<td>Sum (exam fee once)</td>"
            f'<td class="bc-num-cell">{total_24h:,}</td>'
            "</tr>"
        )
        st.markdown(
            f"""
            <div class="bc-table-wrap">
              <table class="bc-table">
                <thead>
                  <tr>
                    <th>Function &amp; key deadline</th>
                    <th class="bc-num-cell">Rate/h (NGN)</th>
                    <th>8 h working</th>
                    <th class="bc-num-cell">8 h (NGN)</th>
                    <th>24 h working</th>
                    <th class="bc-num-cell">24 h (NGN)</th>
                  </tr>
                </thead>
                <tbody>{rows_html}</tbody>
              </table>
            </div>
            <p class="bc-prose">
              <strong>Model limitations (Task 1):</strong> The stipulated hourly rates are
              independent teaching-case estimates valid for the first 24 hours only; they must
              not be extrapolated to 72 hours or five days. They exclude learner welfare,
              assessment fairness, accessibility harm, institutional reputation, privacy
              exposure and payroll or finance integrity errors.
            </p>
            """,
            unsafe_allow_html=True,
        )


def render_strategy_explorer(key_prefix: str) -> None:
    st.markdown(
        '<p class="bc-prose">Every recovery package covers all five functions and requires the '
        "same two mandatory annual additions: NGN 400,000 for independent protected backups and "
        "NGN 200,000 for staff training and recovery tests (NGN 600,000 combined). Compare total "
        "annual commitments, uncommitted headroom and residual risk against the NGN 3,000,000 ceiling.</p>",
        unsafe_allow_html=True,
    )

    selected_strategy = st.radio(
        "Inspect recovery package trade-offs",
        ["Warm site", "Cold site", "Hot site"],
        horizontal=True,
        key=f"{key_prefix}_strategy_choice",
    )

    stacked_rows: list[dict[str, Any]] = []
    order_map = {"Cold site": 1, "Warm site": 2, "Hot site": 3}
    for name, info in STRATEGIES.items():
        stacked_rows.extend(
            [
                {"Package": name, "Component": "Base site package", "Cost (NGN)": info["base"], "CompOrder": 1, "PkgOrder": order_map[name]},
                {"Package": name, "Component": "Protected backups (NGN 400k)", "Cost (NGN)": info["backups"], "CompOrder": 2, "PkgOrder": order_map[name]},
                {"Package": name, "Component": "Training & tests (NGN 200k)", "Cost (NGN)": info["testing"], "CompOrder": 3, "PkgOrder": order_map[name]},
            ]
        )

    df_cost = pd.DataFrame(stacked_rows)
    cost_spec = {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "width": "container",
        "height": 240,
        "layer": [
            {
                "mark": {"type": "bar", "cornerRadiusEnd": 3},
                "encoding": {
                    "y": {
                        "field": "Package",
                        "type": "nominal",
                        "sort": {"field": "PkgOrder", "order": "ascending"},
                        "title": None,
                    },
                    "x": {
                        "field": "Cost (NGN)",
                        "type": "quantitative",
                        "title": "Annual plan cost (NGN)",
                        "scale": {"domain": [0, 3_200_000]},
                        "axis": {"format": ",.0f", "tickCount": 4},
                    },
                    "color": {
                        "field": "Component",
                        "type": "nominal",
                        "title": "Cost component",
                        "scale": {
                            "domain": [
                                "Base site package",
                                "Protected backups (NGN 400k)",
                                "Training & tests (NGN 200k)",
                            ],
                            "range": [PALETTE["navy_soft"], PALETTE["teal"], "#6ba8a1"],
                        },
                    },
                    "order": {"field": "CompOrder", "type": "quantitative"},
                    "tooltip": [
                        {"field": "Package", "type": "nominal"},
                        {"field": "Component", "type": "nominal"},
                        {"field": "Cost (NGN)", "type": "quantitative", "format": ",.0f"},
                    ],
                },
            },
            {
                "data": {"values": [{"Ceiling": 3_000_000, "Note": "Annual ceiling: NGN 3,000,000"}]},
                "mark": {"type": "rule", "color": PALETTE["amber_border"], "strokeWidth": 2.5, "strokeDash": [6, 4]},
                "encoding": {
                    "x": {"field": "Ceiling", "type": "quantitative"},
                    "tooltip": [{"field": "Note", "type": "nominal", "title": "Budget limit"}],
                },
            },
        ],
        "config": vega_base_config(),
    }

    st.vega_lite_chart(df_cost, cost_spec, theme=None, **stretch_kwargs(st.vega_lite_chart))
    st.caption(
        "Source: Task 3 strategy and budget calculations. Dashed amber line marks the "
        "NGN 3,000,000 annual budget ceiling (stipulated exercise estimates, not supplier quotes)."
    )

    info = STRATEGIES[selected_strategy]
    panel_cls = "bc-panel-teal" if info["badge_tone"] == "teal" else "bc-panel-amber"
    pill_cls = (
        "bc-pill"
        if info["badge_tone"] == "teal"
        else ("bc-pill bc-pill-amber" if info["badge_tone"] == "amber" else "bc-pill bc-pill-red")
    )

    st.markdown(
        f"""
        <div class="bc-panel {panel_cls}">
          <div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0.5rem; margin-bottom: 0.65rem;">
            <div class="bc-panel-title" style="margin: 0;">{html.escape(selected_strategy)} — {format_ngn(info['total'])} / year ({info['pct_ceiling']}% of ceiling)</div>
            <span class="{pill_cls}">{html.escape(info['recommendation'])}</span>
          </div>
          <div class="bc-metric-grid-3" style="margin-bottom: 0.75rem;">
            <div class="bc-metric-card">
              <div class="bc-metric-label">Uncommitted headroom</div>
              <div class="bc-metric-value">{format_ngn(info['headroom'])}</div>
              <div class="bc-metric-sub">Ceiling less complete plan cost</div>
            </div>
            <div class="bc-metric-card">
              <div class="bc-metric-label">Quoted first service</div>
              <div class="bc-metric-value">{html.escape(info['first_service'])}</div>
              <div class="bc-metric-sub">First service only, not all five</div>
            </div>
            <div class="bc-metric-card">
              <div class="bc-metric-label">Quoted data-loss window</div>
              <div class="bc-metric-value">{html.escape(info['data_loss'])}</div>
              <div class="bc-metric-sub">Planning estimate, not SLA</div>
            </div>
          </div>
          <p class="bc-prose"><strong>Alignment with proposed objectives:</strong> {html.escape(info['objective_fit'])}</p>
          <p class="bc-prose"><strong>Operational and governance constraints:</strong> {html.escape(info['constraints'])}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Why modelled 24-hour exposure (NGN 3.36m) does not prove annual ROI"):
        st.markdown(
            """
            <p class="bc-prose">
              In Task 3, the provisional warm-site annual cost (<strong>NGN 2,100,000</strong>)
              sits between the modelled 8-hour no-mitigation exposure (<strong>NGN 1,200,000</strong>)
              and the 24-hour exposure (<strong>NGN 3,360,000</strong>). Subtracting the annual
              plan cost from the 24-hour figure yields <strong>NGN 1,260,000</strong>, but this
              difference is <strong>not</strong> an annual net benefit or defensible ROI.
            </p>
            <p class="bc-prose">
              The exercise supplies neither annual outage probability nor the actual loss avoided
              by recovery, and the NGN 120,000 examination charge may still occur. Before approving
              expenditure, management must collect hazard frequency data, verified loss drivers,
              measured function-specific restore tests, supplier SLAs, geographic/power separation
              proof and full lifecycle quotes including any extra examination devices.
            </p>
            """,
            unsafe_allow_html=True,
        )


def render_baseline_gantt() -> None:
    df_gantt = pd.DataFrame(BASELINE_SCHEDULE)
    spec = {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "width": "container",
        "height": 330,
        "layer": [
            {
                "mark": {"type": "bar", "cornerRadius": 4},
                "encoding": {
                    "y": {
                        "field": "action",
                        "type": "nominal",
                        "sort": [row["action"] for row in BASELINE_SCHEDULE],
                        "title": None,
                    },
                    "x": {
                        "field": "start_min",
                        "type": "quantitative",
                        "title": "Day 0 time (WAT)",
                        "scale": {"domain": [0, 270]},
                        "axis": {
                            "values": [0, 60, 120, 180, 240],
                            "labelExpr": "datum.value === 0 ? '08:00' : datum.value === 60 ? '09:00' : datum.value === 120 ? '10:00' : datum.value === 180 ? '11:00' : '12:00'",
                        },
                    },
                    "x2": {"field": "end_min"},
                    "color": {
                        "field": "tech",
                        "type": "nominal",
                        "title": "Assigned technician",
                        "scale": {
                            "domain": ["Technician 1", "Technician 2"],
                            "range": [PALETTE["teal"], PALETTE["blue_muted"]],
                        },
                    },
                    "tooltip": [
                        {"field": "full_action", "type": "nominal", "title": "Action"},
                        {"field": "tech", "type": "nominal", "title": "Technician"},
                        {"field": "start_wat", "type": "nominal", "title": "Start (WAT)"},
                        {"field": "end_wat", "type": "nominal", "title": "Finish (WAT)"},
                        {"field": "duration", "type": "quantitative", "title": "Duration (min)"},
                        {"field": "prereq", "type": "nominal", "title": "Prerequisite"},
                    ],
                },
            },
            {
                "data": {"values": [{"x": 180, "note": "11:00 WAT — Scheduled examination start (180 min)"}]},
                "mark": {"type": "rule", "color": PALETTE["red_border"], "strokeWidth": 2.5, "strokeDash": [6, 4]},
                "encoding": {
                    "x": {"field": "x", "type": "quantitative"},
                    "tooltip": [{"field": "note", "type": "nominal", "title": "Critical deadline"}],
                },
            },
        ],
        "config": vega_base_config(),
    }
    st.vega_lite_chart(df_gantt, spec, theme=None, **stretch_kwargs(st.vega_lite_chart))
    st.caption(
        "Source: Task 5 modelled two-technician baseline (Day 0, WAT). Dashed red line marks the "
        "11:00 WAT examination start; LMS01 completes at 11:45 (225 min) and all five applications "
        "complete technically at 12:15 (255 min). Technical readiness does not include owner acceptance "
        "and does not apply to the minute-30 stress inject."
    )


def rewrite_relative_links(md_text: str) -> str:
    """Rewrite repository-relative Markdown links to valid GitHub URLs so no links break in-app."""
    md_text = re.sub(
        r"\]\(\.\./README\.md\)",
        f"]({README_URL})",
        md_text,
    )
    md_text = re.sub(
        r"\]\(\.\./(0[1-6]-[a-z0-9-]+)/?\)",
        rf"]({REPO_URL}/tree/{BRANCH}/\1)",
        md_text,
    )
    return md_text


def clean_inline_math(md_text: str) -> str:
    """Convert raw LaTeX \\(...\\) delimiters in Task 1 into clean 16px-consistent Unicode expressions."""
    replacements = {
        r"\(i\)": "*i*",
        r"\(C_i(t)=r_i\times t\)": "Cᵢ(t) = rᵢ × t",
        r"\(t=8\)": "t = 8",
        r"\(24\)": "24",
        r"\(E=\text{NGN }120{,}000\)": "E = NGN 120,000",
        r"\(60{,}000+40{,}000+20{,}000+10{,}000+5{,}000=\text{NGN }135{,}000\)": (
            "60,000 + 40,000 + 20,000 + 10,000 + 5,000 = NGN 135,000"
        ),
    }
    for raw, clean in replacements.items():
        md_text = md_text.replace(raw, clean)
    return md_text


def format_markdown_for_app(md_text: str) -> tuple[str, list[str]]:
    """Prepare a task README for clean rendering: drop duplicate top H1, fix links/math, extract mermaid."""
    lines = md_text.splitlines()
    # Drop the leading H1 and metadata header lines that are already shown in our structured page header
    start_idx = 0
    if lines and lines[0].startswith("# "):
        start_idx = 1
        while start_idx < len(lines) and (
            lines[start_idx].strip() == ""
            or lines[start_idx].startswith("**GRC205")
            or lines[start_idx].startswith("**Status:**")
            or lines[start_idx].startswith("**Evidence status:**")
        ):
            start_idx += 1
    body = "\n".join(lines[start_idx:])
    body = rewrite_relative_links(body)
    body = clean_inline_math(body)

    mermaid_blocks: list[str] = []

    def _capture_mermaid(match: re.Match[str]) -> str:
        idx = len(mermaid_blocks)
        mermaid_blocks.append(match.group(1).strip())
        return f"\n[[MERMAID_SLOT_{idx}]]\n"

    body = re.sub(r"```mermaid\s*\n(.*?)\n```", _capture_mermaid, body, flags=re.DOTALL)
    return body, mermaid_blocks


def render_justified_markdown(md_chunk: str) -> None:
    """Render Markdown while justifying multi-line prose paragraphs (>130 chars) and keeping short lines left-aligned."""
    # Split into blocks separated by blank lines, keeping tables/lists/headings/blockquotes as standard markdown
    blocks = re.split(r"\n\s*\n", md_chunk.strip())
    buffer: list[str] = []

    def flush_buffer() -> None:
        if buffer:
            st.markdown("\n\n".join(buffer))
            buffer.clear()

    for block in blocks:
        stripped = block.strip()
        if not stripped:
            continue
        is_special = (
            stripped.startswith("#")
            or stripped.startswith("|")
            or stripped.startswith("- ")
            or stripped.startswith("* ")
            or stripped.startswith(">")
            or stripped.startswith("```")
            or re.match(r"^\d+\.\s", stripped) is not None
            or stripped.startswith("[")
            or "\n|" in stripped
        )
        # Convert plain multi-line prose paragraphs (>135 chars) into justified paragraphs
        plain_len = len(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", stripped))
        if not is_special and plain_len >= 135:
            flush_buffer()
            # Convert lightweight inline markdown (**bold**, *italic*, [text](url)) safely
            html_para = html.escape(stripped)
            html_para = re.sub(
                r"\[([^\]]+)\]\((https?://[^)]+)\)",
                r'<a href="\2" target="_blank" rel="noopener noreferrer" style="color: var(--bc-teal-dark); font-weight: 600;">\1</a>',
                html_para,
            )
            html_para = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html_para)
            html_para = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", html_para)
            html_para = html_para.replace("\n", " ")
            st.markdown(f'<p class="bc-prose">{html_para}</p>', unsafe_allow_html=True)
        else:
            buffer.append(stripped)
    flush_buffer()


@st.cache_data
def read_task(directory: str) -> str:
    path = ROOT / directory / "README.md"
    return path.read_text(encoding="utf-8") if path.exists() else "Task notes are not available in this checkout."


def open_task(title: str) -> None:
    st.session_state["page"] = "Workstreams"
    st.session_state["workstream"] = title


def render_workstream_visual_aid(directory: str) -> None:
    """Render an interactive, source-derived analytical aid tailored to the selected workstream."""
    if directory == "01-business-impact-analysis":
        with st.expander("Interactive BIA impact explorer (8 h vs 24 h modelled exposure)", expanded=True):
            render_impact_explorer("task1")
    elif directory == "02-recovery-objectives-backups":
        with st.expander("Interactive checkpoint age vs. proposed RPO comparison", expanded=True):
            st.markdown(
                '<p class="bc-prose">Compare baseline checkpoint ages at 08:00 Day 0 against each '
                "function's proposed RPO. Because local services depend on both transactional data "
                "(DB01 or FS01) and local directory authentication (AUTH01), the assessment checks "
                "both dependencies conservatively.</p>",
                unsafe_allow_html=True,
            )
            view = st.radio(
                "Inspect backup dataset",
                ["Function-level RPO gaps", "Baseline backup catalogue (B01–B04 + fallback)"],
                horizontal=True,
                key="task2_view",
            )
            if view == "Function-level RPO gaps":
                rows = ""
                for f in BIA_FUNCTIONS:
                    cls = ' class="bc-row-risk"' if f["is_risk"] else ""
                    rows += (
                        f"<tr{cls}>"
                        f"<td><strong>{html.escape(f['name'])}</strong></td>"
                        f"<td>{html.escape(f['rto'])}</td>"
                        f"<td><strong>{html.escape(f['rpo'])}</strong></td>"
                        f"<td>{html.escape(f['mtd'])} (buffer {html.escape(f['buffer'])})</td>"
                        f"<td>{html.escape(f['baseline_rpo_status'])}</td>"
                        "</tr>"
                    )
                st.markdown(
                    f"""
                    <div class="bc-table-wrap">
                      <table class="bc-table">
                        <thead>
                          <tr>
                            <th>Function</th>
                            <th>Proposed RTO</th>
                            <th>Proposed RPO</th>
                            <th>Proposed MTD</th>
                            <th>Baseline checkpoint age gap</th>
                          </tr>
                        </thead>
                        <tbody>{rows}</tbody>
                      </table>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                rows = "".join(
                    f"<tr><td><strong>{html.escape(c['id'])}</strong></td>"
                    f"<td>{html.escape(c['time'])}</td>"
                    f"<td><strong>{html.escape(c['age'])}</strong></td>"
                    f"<td>{html.escape(c['note'])}</td></tr>"
                    for c in CHECKPOINTS
                )
                st.markdown(
                    f"""
                    <div class="bc-table-wrap">
                      <table class="bc-table">
                        <thead>
                          <tr>
                            <th>Backup asset</th>
                            <th>Checkpoint (WAT)</th>
                            <th>Age at 08:00</th>
                            <th>Recovery notes</th>
                          </tr>
                        </thead>
                        <tbody>{rows}</tbody>
                      </table>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
    elif directory == "03-strategy-and-budget":
        with st.expander("Interactive recovery strategy cost & trade-off comparator", expanded=True):
            render_strategy_explorer("task3")
    elif directory == "04-continuity-recovery-plan":
        with st.expander("Interactive RACI responsibility filter (11 governance activities)", expanded=True):
            role_key = st.selectbox(
                "Filter activities by role",
                options=list(ROLE_LABELS.keys()),
                format_func=lambda k: ROLE_LABELS[k],
                key="task4_raci_role",
            )
            filtered = RACI_ROWS
            if role_key != "All roles":
                filtered = [
                    r
                    for r in RACI_ROWS
                    if role_key in (r["R"], r["A"])
                    or role_key in r["R"].split(", ")
                    or role_key in r["C"].split(", ")
                    or role_key in r["I"].split(", ")
                    or (role_key == "DR" and "DR" in r["A"])
                ]
            rows = "".join(
                f"<tr><td><strong>{html.escape(r['activity'])}</strong></td>"
                f"<td>{html.escape(r['R'])}</td>"
                f"<td><strong>{html.escape(r['A'])}</strong></td>"
                f"<td>{html.escape(r['C'])}</td>"
                f"<td>{html.escape(r['I'])}</td></tr>"
                for r in filtered
            )
            st.markdown(
                f"""
                <div class="bc-table-wrap">
                  <table class="bc-table">
                    <thead>
                      <tr>
                        <th>Activity (exactly one A per row)</th>
                        <th>Responsible (R)</th>
                        <th>Accountable (A)</th>
                        <th>Consulted (C)</th>
                        <th>Informed (I)</th>
                      </tr>
                    </thead>
                    <tbody>{rows}</tbody>
                  </table>
                </div>
                """,
                unsafe_allow_html=True,
            )
    elif directory == "05-recovery-schedule-exercise":
        with st.expander("Interactive baseline schedule & 45-minute tabletop stress inspector", expanded=True):
            mode = st.radio(
                "Compare evidence states (kept strictly separate)",
                ["Modelled Day 0 baseline schedule", "Simulated 45-minute tabletop injects"],
                horizontal=True,
                key="task5_mode",
            )
            if mode == "Modelled Day 0 baseline schedule":
                render_baseline_gantt()
            else:
                inject_titles = [f"{i['minute']} · {i['title']}" for i in TABLETOP_INJECTS]
                chosen = st.selectbox("Select simulated tabletop inject", inject_titles, key="task5_inject")
                inject = TABLETOP_INJECTS[inject_titles.index(chosen)]
                tone_cls = "bc-panel-red" if inject["minute"] == "Minute 30" else "bc-panel-amber"
                st.markdown(
                    f"""
                    <div class="bc-panel {tone_cls}">
                      <div class="bc-eyebrow" style="color: var(--bc-amber-text);">{html.escape(inject['minute'])} · Simulated discussion inject</div>
                      <div class="bc-panel-title">{html.escape(inject['title'])}</div>
                      <p class="bc-left" style="margin: 0 0 0.5rem 0;"><strong>Decision owner:</strong> {html.escape(inject['owner'])}</p>
                      <p class="bc-prose"><strong>Simulated decision:</strong> {html.escape(inject['decision'])}</p>
                      <p class="bc-prose"><strong>Revised impact:</strong> {html.escape(inject['impact'])}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
    elif directory == "06-governance-and-kpis":
        with st.expander("Proposed KPI dashboard and evidence status (K1–K6)", expanded=True):
            rows = ""
            for k in KPI_SUMMARY:
                row_cls = ' class="bc-row-risk"' if k["tone"] in ("amber", "red") else ""
                rows += (
                    f"<tr{row_cls}>"
                    f"<td><strong>{html.escape(k['id'])} · {html.escape(k['name'])}</strong></td>"
                    f"<td>{html.escape(k['target'])}</td>"
                    f"<td>{html.escape(k['owner'])}</td>"
                    f"<td>{html.escape(k['status'])}</td>"
                    "</tr>"
                )
            st.markdown(
                f"""
                <div class="bc-table-wrap">
                  <table class="bc-table">
                    <thead>
                      <tr>
                        <th>KPI</th>
                        <th>Month-12 proposed target</th>
                        <th>Owner</th>
                        <th>Current evidence classification</th>
                      </tr>
                    </thead>
                    <tbody>{rows}</tbody>
                  </table>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_overview() -> None:
    render_hero(compact=False)
    render_scope_notice()

    render_section_header(
        "Scenario at a glance",
        "Flooding and power loss disable the main campus at 08:00 WAT on Day 0",
        first=True,
    )

    st.markdown(
        """
        <div class="bc-metric-grid" role="region" aria-label="Key scenario constraints">
          <div class="bc-metric-card">
            <div class="bc-metric-label">Fictional community</div>
            <div class="bc-metric-value">1,800 learners · 90 staff</div>
            <div class="bc-metric-sub">Main campus and local systems offline</div>
          </div>
          <div class="bc-metric-card">
            <div class="bc-metric-label">Initial site closure</div>
            <div class="bc-metric-value">72 hours estimated</div>
            <div class="bc-metric-sub">Extended to 5 days in stress inject</div>
          </div>
          <div class="bc-metric-card bc-metric-card-risk">
            <div class="bc-metric-label">Exam workstation shortfall</div>
            <div class="bc-metric-value">15 devices short</div>
            <div class="bc-metric-sub">25 available at 10:00 vs 40 needed at 11:00</div>
          </div>
          <div class="bc-metric-card">
            <div class="bc-metric-label">Annual strategy ceiling</div>
            <div class="bc-metric-value">NGN 3,000,000</div>
            <div class="bc-metric-sub">Warm plan NGN 2.1m (NGN 900k headroom)</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_left, col_right = st.columns([1.1, 1], gap="large")
    with col_left:
        st.markdown(
            """
            <div class="bc-panel bc-panel-teal">
              <div class="bc-panel-title">Immediate operational constraints</div>
              <p class="bc-prose">
                At 08:00 WAT on Monday (Day 0), flooding and a power failure render the primary
                site and local applications inaccessible. An alternate venue opens at 10:00 with
                25 workstations, but 120 learners are scheduled for an 11:00 examination—80 can
                use personal devices while 40 require centre machines, leaving an immediate
                15-workstation gap that technology restoration alone cannot solve before 11:00.
              </p>
              <p class="bc-prose">
                Microsoft 365 email remains reachable over mobile internet for coordination,
                whereas all five local functions rely on the separate AUTH01 directory and only
                two technicians are available to execute indivisible recovery actions.
              </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col_right:
        st.markdown(
            """
            <div class="bc-panel">
              <div class="bc-panel-title">Critical distinctions in the assessment</div>
              <ul style="margin: 0.25rem 0 0 1.2rem; padding: 0;">
                <li style="margin-bottom: 0.45rem;"><strong>Technical recovery ≠ business acceptance:</strong> a restored server is not proof of an accessible, accurate and owner-approved service.</li>
                <li style="margin-bottom: 0.45rem;"><strong>Shared recovery bottlenecks:</strong> Network → AUTH01 → security/backup checks → DB01 (blocks F1–F4); FS01 branches independently after checks.</li>
                <li style="margin-bottom: 0.45rem;"><strong>Backup integrity cannot be presumed:</strong> production and network-backup admin share one identity; baseline validity is intentionally challenged in Task 5's minute-30 inject.</li>
                <li><strong>No cyberattack confirmed:</strong> flooding initiates BC/DR first; suspicious admin logon triggers IR triage, not an unverified attack claim.</li>
              </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with st.expander("Explore shared technical dependencies and baseline vs. stress schedule"):
        render_dependency_diagram()
        st.markdown(
            """
            <div class="bc-panel bc-panel-amber" style="margin-top: 0.65rem;">
              <div class="bc-panel-title">Baseline model vs. 45-minute stress tabletop (separate evidence states)</div>
              <p class="bc-prose">
                Under the stipulated baseline (valid B01–B04 backups, two technicians), LMS01
                completes technically at <strong>11:45 WAT</strong> (missing the 11:00 exam) and
                all five applications finish at <strong>12:15 WAT</strong>. In the separate
                minute-30 tabletop stress inject, a DB01 incremental fails integrity alongside an
                unexpected backup-admin logon: the 07:00 B02 checkpoint becomes untrusted, and
                revised DB01-dependent finish times are intentionally left <strong>unknown</strong>
                rather than invented.
              </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    render_section_header(
        "Interactive comparisons",
        "Modelled disruption impact and budgeted recovery strategies",
    )

    tab_impact, tab_strategy, tab_schedule = st.tabs(
        [
            "Disruption impact (Task 1)",
            "Recovery strategy & costs (Task 3)",
            "Two-technician baseline (Task 5)",
        ]
    )
    with tab_impact:
        render_impact_explorer("overview")
    with tab_strategy:
        render_strategy_explorer("overview")
    with tab_schedule:
        st.markdown(
            '<p class="bc-prose">Modelled Day 0 technical restoration sequence for two dedicated '
            "technicians (T1 and T2) assuming B01–B04 baseline checks pass. No technician is "
            "double-booked, and every action duration already includes local technical validation.</p>",
            unsafe_allow_html=True,
        )
        render_baseline_gantt()

    render_section_header(
        "Six documented workstreams",
        "Select any workstream to inspect its analysis, interactive evidence and source document",
    )

    task_items = list(TASKS.items())
    for row_start in (0, 3):
        cols = st.columns(3, gap="medium")
        for offset in range(3):
            idx = row_start + offset
            title, task = task_items[idx]
            with cols[offset]:
                st.markdown(
                    f"""
                    <article class="bc-ws-card" aria-label="Workstream {task['number']} {html.escape(task['short_title'])}">
                      <div>
                        <div class="bc-ws-top">
                          <span class="bc-ws-num">Workstream {task['number']}</span>
                          <span class="bc-ws-marks">{html.escape(task['marks'])}</span>
                        </div>
                        <div class="bc-ws-title">{html.escape(task['short_title'])}</div>
                        <div class="bc-ws-meta-label">Purpose</div>
                        <p class="bc-prose">{html.escape(task['purpose'])}</p>
                        <div class="bc-ws-meta-label">Key decision / evidence</div>
                        <p class="bc-prose">{html.escape(task['key_evidence'])}</p>
                      </div>
                      <div class="bc-ws-risk">{html.escape(task['risk_note'])}</div>
                    </article>
                    """,
                    unsafe_allow_html=True,
                )
                st.button(
                    f"Open Workstream {task['number']}",
                    key=f"open_ws_{idx}",
                    type="primary",
                    on_click=open_task,
                    args=(title,),
                    **stretch_kwargs(st.button),
                )
        if row_start == 0:
            st.markdown('<div style="height: 0.75rem;"></div>', unsafe_allow_html=True)


def render_workstreams() -> None:
    render_hero(compact=True)
    render_scope_notice()

    task_titles = list(TASKS.keys())
    if "workstream" not in st.session_state or st.session_state["workstream"] not in TASKS:
        st.session_state["workstream"] = task_titles[0]

    render_section_header(
        "Assessment workstreams",
        "Inspect each documented task, its interactive analysis and full Markdown source",
        first=True,
    )

    sel_col, btn_col = st.columns([2.2, 1], gap="medium")
    with sel_col:
        selected = st.selectbox(
            "Choose a workstream",
            options=task_titles,
            key="workstream",
        )
    task = TASKS[selected]
    with btn_col:
        st.markdown('<div class="bc-desktop-label-spacer"></div>', unsafe_allow_html=True)
        st.link_button(
            "Open source folder on GitHub",
            f"{REPO_URL}/tree/{BRANCH}/{task['directory']}",
            **stretch_kwargs(st.link_button),
        )

    st.markdown(
        f"""
        <div class="bc-panel bc-panel-teal">
          <div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0.5rem; margin-bottom: 0.45rem;">
            <span class="bc-eyebrow" style="margin: 0;">Workstream {task['number']} · {html.escape(task['marks'])}</span>
            <span class="bc-pill bc-pill-amber">{html.escape(task['risk_note'])}</span>
          </div>
          <div class="bc-panel-title">{html.escape(task['short_title'])}</div>
          <p class="bc-prose"><strong>Purpose:</strong> {html.escape(task['purpose'])}</p>
          <p class="bc-prose"><strong>Key documented evidence:</strong> {html.escape(task['key_evidence'])}</p>
          <p class="bc-left" style="margin: 0.45rem 0 0 0; color: var(--bc-slate);"><strong>Evidence classification:</strong> {html.escape(task['status'])}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_workstream_visual_aid(task["directory"])

    render_section_header(
        f"Source document · {task['directory']}/README.md",
        "Complete task documentation from the repository",
    )

    raw_md = read_task(task["directory"])
    processed_md, mermaid_blocks = format_markdown_for_app(raw_md)

    segments = re.split(r"\[\[MERMAID_SLOT_(\d+)\]\]", processed_md)
    for idx, seg in enumerate(segments):
        if idx % 2 == 0:
            if seg.strip():
                render_justified_markdown(seg)
        else:
            slot_num = int(seg)
            if task["directory"] == "01-business-impact-analysis":
                render_dependency_diagram()
            elif task["directory"] == "05-recovery-schedule-exercise":
                render_baseline_gantt()
            if slot_num < len(mermaid_blocks):
                with st.expander("View original Mermaid source from repository README"):
                    st.code(mermaid_blocks[slot_num], language="text")

    # Previous / Next workstream navigation
    cur_idx = task_titles.index(selected)
    st.markdown('<div style="height: 0.75rem;"></div>', unsafe_allow_html=True)
    nav_left, nav_mid, nav_right = st.columns([1, 1, 1], gap="medium")
    with nav_left:
        if cur_idx > 0:
            prev_title = task_titles[cur_idx - 1]
            st.button(
                f"← Workstream {TASKS[prev_title]['number']}",
                key="nav_prev_ws",
                type="secondary",
                on_click=open_task,
                args=(prev_title,),
                **stretch_kwargs(st.button),
            )
    with nav_mid:
        st.button(
            "Back to Overview",
            key="nav_back_overview",
            type="secondary",
            on_click=lambda: st.session_state.update({"page": "Overview"}),
            **stretch_kwargs(st.button),
        )
    with nav_right:
        if cur_idx < len(task_titles) - 1:
            next_title = task_titles[cur_idx + 1]
            st.button(
                f"Workstream {TASKS[next_title]['number']} →",
                key="nav_next_ws",
                on_click=open_task,
                args=(next_title,),
                **stretch_kwargs(st.button),
            )


def render_evidence_library() -> None:
    render_hero(compact=True)
    render_scope_notice()

    render_section_header(
        "Source documents",
        "Consolidated assessment report and supporting repository files",
        first=True,
    )

    st.markdown(
        '<p class="bc-prose">The repository Markdown files and the consolidated final report '
        "form the authoritative source of truth for this case study. Every figure, schedule "
        "timestamp, decision role, corrective action and KPI presented in the app traces directly "
        "to these documents.</p>",
        unsafe_allow_html=True,
    )

    col_report, col_repo = st.columns(2, gap="medium")
    with col_report:
        st.markdown(
            """
            <article class="bc-ev-card">
              <div class="bc-section-label">Consolidated report</div>
              <div class="bc-panel-title">GRC205 Business Continuity and Disaster Recovery</div>
              <p class="bc-prose">
                Complete academic assessment covering Tasks 1–6, worked tables, recovery planning,
                references and AI-assistance acknowledgement in PDF and Word formats.
              </p>
            </article>
            """,
            unsafe_allow_html=True,
        )
        st.link_button("Open PDF report", PDF_REPORT_URL, **stretch_kwargs(st.link_button))
        st.link_button("Open Word report (.docx)", DOCX_REPORT_URL, **stretch_kwargs(st.link_button))

    with col_repo:
        st.markdown(
            """
            <article class="bc-ev-card">
              <div class="bc-section-label">Source repository</div>
              <div class="bc-panel-title">Six task directories and supporting analysis</div>
              <p class="bc-prose">
                Browse the full repository structure, task-level Markdown notes, calculations,
                RACI definitions, tabletop log, governance framework and submission folder guide.
              </p>
            </article>
            """,
            unsafe_allow_html=True,
        )
        st.link_button("Browse the GitHub repository", REPO_URL, **stretch_kwargs(st.link_button))
        st.link_button("Read the project overview (README.md)", README_URL, **stretch_kwargs(st.link_button))

    render_section_header(
        "Workstream evidence index",
        "Direct links to all six task folders and in-app walkthroughs",
    )

    rows_html = ""
    for title, task in TASKS.items():
        gh_url = f"{REPO_URL}/tree/{BRANCH}/{task['directory']}"
        rows_html += (
            "<tr>"
            f"<td><strong>Workstream {task['number']} · {html.escape(task['short_title'])}</strong></td>"
            f"<td>{html.escape(task['marks'])}</td>"
            f"<td>{html.escape(task['status'])}</td>"
            f'<td><a href="{gh_url}" target="_blank" rel="noopener noreferrer" style="color: var(--bc-teal-dark); font-weight: 600;">{html.escape(task["directory"])}</a></td>'
            "</tr>"
        )

    st.markdown(
        f"""
        <div class="bc-table-wrap">
          <table class="bc-table">
            <thead>
              <tr>
                <th>Workstream</th>
                <th>Weight</th>
                <th>Evidence classification</th>
                <th>GitHub source folder</th>
              </tr>
            </thead>
            <tbody>{rows_html}</tbody>
          </table>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_section_header(
        "Scope and interpretation",
        "Boundaries governing every figure and claim in this case study",
    )

    st.markdown(
        """
        <div class="bc-panel bc-panel-amber">
          <ul style="margin: 0.15rem 0 0 1.2rem; padding: 0;">
            <li style="margin-bottom: 0.45rem;"><strong>Fictional organisation and incident:</strong> Northbridge Skills Institute, its 1,800 learners, 90 staff and the Day 0 flooding and power outage are part of an academic exercise scenario.</li>
            <li style="margin-bottom: 0.45rem;"><strong>Modelled calculations and timings:</strong> Financial exposure (NGN 1.2m / 3.36m), annual strategy budgets (NGN 1.2m / 2.1m / 3.0m), baseline completion times (11:45 / 12:15) and tabletop decisions are modelled exercise results, not observed losses or live operational metrics.</li>
            <li style="margin-bottom: 0.45rem;"><strong>Proposed controls only:</strong> This coursework does not prove that continuity procedures, supplier SLAs, separated backup credentials or corrective actions have been implemented or tested in a live organisation.</li>
            <li><strong>Educational framework alignment:</strong> References to NIST SP 800-34 Revision 1 and ISO 22301 (including Amendment 1:2024 climate considerations) demonstrate study-based alignment rather than verified compliance or certification.</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> str:
    with st.sidebar:
        st.markdown(
            """
            <div class="bc-sidebar-brand">
              <div class="bc-sidebar-title">BC/DR Case Study</div>
              <div class="bc-sidebar-sub">Northbridge Skills Institute</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        page = st.radio(
            "Navigate workspace",
            ["Overview", "Workstreams", "Evidence library"],
            key="page",
        )

        st.markdown('<div class="bc-ws-meta-label" style="margin-top: 1rem;">Quick workstream jump</div>', unsafe_allow_html=True)
        for title, task in TASKS.items():
            is_active = page == "Workstreams" and st.session_state.get("workstream") == title
            st.button(
                f"{task['number']} · {task['short_title']}",
                key=f"sb_jump_{task['number']}",
                type="primary" if is_active else "secondary",
                on_click=open_task,
                args=(title,),
                **stretch_kwargs(st.button),
            )

        st.markdown(
            """
            <div class="bc-sidebar-note">
              <strong>Fictional exercise</strong><br/>
              Modelled academic results only; no live organisation data or verified operational
              certification.
            </div>
            """,
            unsafe_allow_html=True,
        )

    return page


def init_navigation_state() -> None:
    """Initialise page and workstream state, respecting optional URL query params on load."""
    task_titles = list(TASKS.keys())
    num_to_title = {meta["number"]: title for title, meta in TASKS.items()}
    page_aliases = {
        "overview": "Overview",
        "workstreams": "Workstreams",
        "evidence": "Evidence library",
        "evidence library": "Evidence library",
    }

    if "nav_initialised" not in st.session_state:
        qp_page = str(st.query_params.get("page", "")).strip().lower()
        qp_task = str(st.query_params.get("task", "")).strip().zfill(2) if st.query_params.get("task") else ""

        if qp_page in page_aliases:
            st.session_state["page"] = page_aliases[qp_page]
        elif "page" not in st.session_state:
            st.session_state["page"] = "Overview"

        if qp_task in num_to_title:
            st.session_state["workstream"] = num_to_title[qp_task]
            if not qp_page:
                st.session_state["page"] = "Workstreams"
        elif "workstream" not in st.session_state:
            st.session_state["workstream"] = task_titles[0]

        st.session_state["nav_initialised"] = True

    if st.session_state.get("page") not in ("Overview", "Workstreams", "Evidence library"):
        st.session_state["page"] = "Overview"
    if st.session_state.get("workstream") not in TASKS:
        st.session_state["workstream"] = task_titles[0]


def main() -> None:
    inject_styles()
    init_navigation_state()

    page = render_sidebar()

    if page == "Overview":
        render_overview()
    elif page == "Workstreams":
        render_workstreams()
    else:
        render_evidence_library()

    st.markdown(
        f"""
        <footer class="bc-footer">
          GRC205 · Business Continuity and Disaster Recovery · Academic case study ·
          <a href="{REPO_URL}" target="_blank" rel="noopener noreferrer" style="color: var(--bc-teal-dark); font-weight: 600;">Source repository on GitHub</a>
        </footer>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
