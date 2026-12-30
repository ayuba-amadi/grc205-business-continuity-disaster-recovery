from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).parent
REPOSITORY = "ayuba-amadi/grc205-business-continuity-disaster-recovery"
BRANCH = "master"
REPO_URL = f"https://github.com/{REPOSITORY}"
RAW_URL = f"https://raw.githubusercontent.com/{REPOSITORY}/{BRANCH}"

TASKS = {
    "Task 1 · Business impact analysis": {
        "directory": "01-business-impact-analysis",
        "summary": "Identify critical services, disruption impacts, dependencies and recovery priority.",
    },
    "Task 2 · Recovery objectives and backups": {
        "directory": "02-recovery-objectives-backups",
        "summary": "Set and justify recovery targets, examine checkpoint gaps and define protected backup validation.",
    },
    "Task 3 · Strategy and budget": {
        "directory": "03-strategy-and-budget",
        "summary": "Compare cold, warm and hot recovery options, costs, assumptions and residual risks.",
    },
    "Task 4 · Continuity and recovery plan": {
        "directory": "04-continuity-recovery-plan",
        "summary": "Coordinate activation, governance, interim services, recovery execution and controlled return.",
    },
    "Task 5 · Schedule and tabletop exercise": {
        "directory": "05-recovery-schedule-exercise",
        "summary": "Review the constrained recovery schedule, tabletop injects and corrective actions.",
    },
    "Task 6 · Governance and KPIs": {
        "directory": "06-governance-and-kpis",
        "summary": "Set plan ownership, testing cadence, assurance measures and a maturity improvement path.",
    },
}

st.set_page_config(
    page_title="BC/DR Planning and Recovery Simulation",
    page_icon="B",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .block-container {max-width: 1280px; padding-top: 2rem; padding-bottom: 3.5rem;}
      [data-testid="stMetric"] {
        background: var(--secondary-background-color);
        border: 1px solid rgba(0, 127, 115, .22);
        border-radius: 14px;
        padding: 1rem 1.1rem;
        min-height: 112px;
      }
      .bc-hero {
        border: 1px solid rgba(0, 127, 115, .38);
        border-radius: 18px;
        padding: clamp(1.4rem, 4vw, 2.7rem);
        margin: .35rem 0 1.35rem;
        background: linear-gradient(130deg, rgba(0,127,115,.12), rgba(18,54,74,.025) 62%);
      }
      .bc-eyebrow {
        color: #08796e; font-size: .76rem; font-weight: 800;
        letter-spacing: .12em; text-transform: uppercase; margin-bottom: .7rem;
      }
      .bc-hero h1 {font-size: clamp(2rem, 4vw, 3.15rem); line-height: 1.08; margin: 0 0 .8rem;}
      .bc-hero p {max-width: 70ch; font-size: 1.05rem; line-height: 1.6; margin: 0;}
      .bc-tag {
        display: inline-block; padding: .28rem .62rem; margin-top: 1rem;
        border-radius: 999px; border: 1px solid rgba(0,127,115,.36);
        font-size: .72rem; font-weight: 750; letter-spacing: .07em;
      }
      .bc-card {
        height: 100%; min-height: 180px; box-sizing: border-box;
        padding: 1.1rem 1.15rem; border: 1px solid rgba(88,112,132,.28);
        border-radius: 14px; background: var(--secondary-background-color);
        transition: transform 160ms ease, border-color 160ms ease, box-shadow 160ms ease;
      }
      .bc-card:hover {
        transform: translateY(-2px); border-color: #078779;
        box-shadow: 0 10px 26px rgba(8,42,57,.09);
      }
      .bc-card h3 {font-size: 1.03rem; line-height: 1.3; margin: 0 0 .55rem;}
      .bc-card p {font-size: .93rem; line-height: 1.5; margin: 0; opacity: .86;}
      .bc-section-label {
        color: #08796e; text-transform: uppercase; letter-spacing: .1em;
        font-size: .72rem; font-weight: 800; margin-bottom: .35rem;
      }
      .bc-note {
        border-left: 4px solid #078779; border-radius: 0 10px 10px 0;
        background: rgba(0,127,115,.08); padding: .85rem 1rem; margin: .6rem 0 1.2rem;
      }
      div[data-testid="stButton"] button, div[data-testid="stLinkButton"] a {
        border-radius: 10px;
      }
      @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {transition-duration: .01ms !important; scroll-behavior: auto !important;}
      }
      @media (max-width: 700px) {
        .block-container {padding-top: 1.2rem;}
        .bc-card {min-height: 0;}
      }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def read_task(directory: str) -> str:
    path = ROOT / directory / "README.md"
    return path.read_text(encoding="utf-8") if path.exists() else "Task notes are not available in this checkout."


def open_task(title: str) -> None:
    st.session_state["page"] = "Workstreams"
    st.session_state["workstream"] = title


st.sidebar.markdown("### BC/DR workspace")
st.sidebar.caption("Northbridge Skills Institute · fictional exercise")
page = st.sidebar.radio(
    "Navigate",
    ["Overview", "Workstreams", "Evidence library"],
    key="page",
)
st.sidebar.markdown("---")
st.sidebar.caption("Academic simulation · no live organisation data")

st.markdown(
    """
    <section class="bc-hero">
      <div class="bc-eyebrow">GRC205 · Incident Management and Business Continuity</div>
      <h1>Business continuity and disaster recovery</h1>
      <p>A structured walkthrough of the scenario, impact analysis, recovery choices,
      coordinated plan and assurance work documented in this assessment.</p>
      <span class="bc-tag">FICTIONAL SCENARIO · MODELLED RESULTS</span>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="bc-note">
      This is an academic planning and recovery simulation for a fictional training provider.
      Figures are modelled exercise outputs. They are not observed losses, live system results,
      or evidence of an implemented continuity programme.
    </div>
    """,
    unsafe_allow_html=True,
)

if page == "Overview":
    st.markdown('<div class="bc-section-label">Scenario at a glance</div>', unsafe_allow_html=True)
    st.subheader("A flood and power failure disrupt the main site")

    metrics = st.columns(4)
    metrics[0].metric("Learners", "1,800")
    metrics[1].metric("Staff", "90")
    metrics[2].metric("Initial site closure", "72 hours")
    metrics[3].metric("Annual strategy budget", "NGN 3.0m")

    st.markdown("#### Decisions the exercise examines")
    left, right = st.columns([1.1, 1], gap="large")
    with left:
        st.markdown(
            """
            The scenario begins at 08:00 WAT on Day 0. Flooding and a power failure make
            the main site and local systems unavailable. The assessment considers learner
            safety, critical services, recovery dependencies, data protection, alternate
            facilities, staffing and affordability.
            
            The immediate examination constraint is material: 40 candidates need a
            workstation, while 25 are available at the alternate premises. That leaves a
            15-workstation shortfall to resolve through a documented business decision.
            """
        )
    with right:
        st.markdown(
            """
            **Shared recovery dependencies**
            
            - Recovery network, AUTH01 and DB01
            - LMS01, FIN01, REG01 and HR01
            - FS01 for records
            - Two technicians, supported by business coordinators
            
            **Service acceptance matters.** A restored server is not, by itself, proof that
            a service is safe, accessible, accurate or approved for business use.
            """
        )

    st.markdown("#### Modelled financial exposure")
    chart_a, chart_b = st.columns(2, gap="large")
    with chart_a:
        st.caption("Estimated disruption impact if no recovery or continuity action is available")
        impact = pd.DataFrame(
            {"Estimated impact (NGN)": [1_200_000, 3_360_000]},
            index=["8 hours", "24 hours"],
        )
        st.bar_chart(impact, color="#08796e")
    with chart_b:
        st.caption("Annual package costs, including the additions documented in the assessment")
        costs = pd.DataFrame(
            {"Annual cost (NGN)": [1_200_000, 2_100_000, 3_000_000]},
            index=["Cold site", "Warm site", "Hot site"],
        )
        st.bar_chart(costs, color="#1b7794")
    st.caption("The assessment recommends a warm-site approach provisionally, with workarounds and explicit recovery-objective exceptions.")

    st.markdown("#### Six documented workstreams")
    cards = st.columns(3, gap="medium")
    for index, (title, task) in enumerate(TASKS.items()):
        with cards[index % 3]:
            st.markdown(
                f'<article class="bc-card"><div class="bc-section-label">Workstream {index + 1:02d}</div>'
                f'<h3>{title.split(" · ", 1)[1]}</h3><p>{task["summary"]}</p></article>',
                unsafe_allow_html=True,
            )
            st.button(
                "Open workstream",
                key=f"open_{index}",
                use_container_width=True,
                on_click=open_task,
                args=(title,),
            )

elif page == "Workstreams":
    st.markdown('<div class="bc-section-label">Assessment workstreams</div>', unsafe_allow_html=True)
    selected = st.selectbox("Choose a workstream", list(TASKS), key="workstream")
    task = TASKS[selected]
    st.subheader(selected.split(" · ", 1)[1])
    st.write(task["summary"])
    st.link_button(
        "Open source folder on GitHub",
        f"{REPO_URL}/tree/{BRANCH}/{task['directory']}",
    )
    st.markdown("---")
    st.markdown(read_task(task["directory"]))

elif page == "Evidence library":
    st.markdown('<div class="bc-section-label">Source documents</div>', unsafe_allow_html=True)
    st.subheader("Assessment report and repository")
    st.write(
        "Open the consolidated assessment or browse the supporting task documents. "
        "The task pages above render the Markdown source files from this repository."
    )
    evidence = st.columns(2, gap="medium")
    with evidence[0]:
        st.markdown(
            '<article class="bc-card"><div class="bc-section-label">Consolidated report</div>'
            '<h3>GRC205 Business Continuity and Disaster Recovery</h3>'
            '<p>Academic assessment in Word and PDF formats.</p></article>',
            unsafe_allow_html=True,
        )
        st.link_button(
            "Open PDF report",
            f"{RAW_URL}/final-submission/GRC205_BCDR_Assignment_2025-GCR-12684.pdf",
            use_container_width=True,
        )
        st.link_button(
            "Open Word report",
            f"{REPO_URL}/blob/{BRANCH}/final-submission/GRC205_BCDR_Assignment_2025-GCR-12684.docx",
            use_container_width=True,
        )
    with evidence[1]:
        st.markdown(
            '<article class="bc-card"><div class="bc-section-label">Source repository</div>'
            '<h3>Six task folders and supporting analysis</h3>'
            '<p>Review the calculations, assumptions, schedules, governance notes and references.</p></article>',
            unsafe_allow_html=True,
        )
        st.link_button("Browse the GitHub repository", REPO_URL, use_container_width=True)
        st.link_button(
            "Read the project overview",
            f"{REPO_URL}/blob/{BRANCH}/README.md",
            use_container_width=True,
        )

    st.markdown("---")
    st.markdown("#### Scope and interpretation")
    st.markdown(
        """
        - Organisation and incident details are part of the fictional assessment scenario.
        - Financial figures, timings and recovery outcomes are modelled calculations or exercise results.
        - The work describes a proposed plan; it does not certify that controls have been implemented or tested in a live organisation.
        - Framework references support the academic analysis and should be checked against the authoritative source before operational adoption.
        """
    )

st.markdown("---")
st.caption(
    "GRC205 · Business Continuity and Disaster Recovery · "
    "Documented academic work by Ayuba Amadi"
)
