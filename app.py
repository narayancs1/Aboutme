import streamlit as st

st.set_page_config(
    page_title="Narayanan Anbalagan | AI Engineering & Leadership",
    page_icon="🧠",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

    .stApp {
        background: radial-gradient(ellipse at 12% 0%, #14233b 0, #0b1220 42%, #080d17 100%);
        color: #e8eef8;
        font-family: 'DM Sans', sans-serif;
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebar"] { background: #0c1422; border-right: 1px solid #1c2a3e; }
    h1, h2, h3 { font-family: 'Space Grotesk', sans-serif !important; color: #f4f7fc !important; }
    .eyebrow { color: #62d6c6; text-transform: uppercase; letter-spacing: .16em; font-size: .78rem; font-weight: 700; }
    .hero-title { font-family: 'Space Grotesk', sans-serif; font-size: clamp(2.6rem, 6vw, 4.7rem); line-height: 1.03; font-weight: 700; margin: .55rem 0; color: #f4f7fc; }
    .hero-subtitle { color: #a9bad1; font-size: 1.2rem; margin-bottom: 1rem; }
    .hero-copy { max-width: 760px; color: #cfdae9; font-size: 1.05rem; line-height: 1.75; }
    .initials { width: 76px; height: 76px; border-radius: 22px; display: grid; place-items: center; background: linear-gradient(135deg, #1d9eae, #6e6be8); color: white; font: 700 1.55rem 'Space Grotesk', sans-serif; box-shadow: 0 12px 40px #11a6b533; }
    .portfolio-card { height: 100%; padding: 1.25rem 1.35rem; border: 1px solid #26364d; border-radius: 18px; background: linear-gradient(145deg, #121e30, #0e1725); }
    .portfolio-card p { color: #a9bad1; margin-bottom: .35rem; }
    .portfolio-card h3 { margin-top: 0; }
    .metric-value { color: #66dfcc; font: 700 2rem 'Space Grotesk', sans-serif; }
    .metric-label { color: #a9bad1; font-size: .9rem; }
    .tech { color: #8da7c6; font-size: .86rem; }
    .impact { color: #75e2d1; font-weight: 700; }
    .timeline-date { color: #66dfcc; font-weight: 700; }
    .section-note { color: #a9bad1; margin-top: -.5rem; }
    div[data-testid="stMarkdownContainer"] a { color: #70dfcf; }
    hr { border-color: #26364d; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown('<div class="initials">NA</div>', unsafe_allow_html=True)
    st.markdown("### Narayanan Anbalagan")
    st.caption("AI Engineering · Architecture · Leadership")
    st.markdown("📍 Columbus, Ohio, USA")
    st.divider()
    st.markdown("**Explore this portfolio**")
    section = st.radio(
        "Portfolio sections",
        ["Overview", "AI innovations", "Career journey", "Credentials"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Building intelligent systems. Delivering enterprise impact.")

if section == "Overview":
    left, right = st.columns([5, 1], vertical_alignment="center")
    with left:
        st.markdown('<div class="eyebrow">AI Engineering & Leadership</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-title">Narayanan<br>Anbalagan</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-subtitle">Building intelligent systems. Delivering enterprise impact.</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="hero-copy">Engineering leader specializing in agentic AI, RAG, distributed platforms and enterprise software architecture.</div>',
            unsafe_allow_html=True,
        )
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("📍 Columbus, Ohio, USA")
    with right:
        st.markdown('<div class="initials">NA</div>', unsafe_allow_html=True)

    st.markdown("### At a glance")
    metric_columns = st.columns(4)
    metrics = [
        ("20+", "Years of experience"),
        ("16+", "Engineers mentored"),
        ("80%", "Less manual log analysis"),
        ("5,000+", "Automated tests supported"),
    ]
    for column, (value, label) in zip(metric_columns, metrics):
        with column:
            st.markdown(
                f'<div class="portfolio-card"><div class="metric-value">{value}</div><div class="metric-label">{label}</div></div>',
                unsafe_allow_html=True,
            )

    st.markdown("### Engineering focus")
    st.markdown(
        "`Agentic AI`　`Retrieval-Augmented Generation`　`Distributed Platforms`　`Enterprise Architecture`"
    )

elif section == "AI innovations":
    st.markdown('<div class="eyebrow">Selected work</div>', unsafe_allow_html=True)
    st.title("Featured AI innovations")
    st.markdown('<p class="section-note">Applying AI and automation to high-impact engineering challenges.</p>', unsafe_allow_html=True)

    projects = [
        {
            "title": "Multi-Agent Engineering Platform",
            "tech": "LangGraph · MCP · Jira · Splunk",
            "impact": "50% reduction in engineering effort",
            "description": "An agentic workflow connecting engineering tools to streamline investigation and delivery activities.",
        },
        {
            "title": "Intelligent RAG Log Analysis",
            "tech": "Embeddings · Vector search · LLMs",
            "impact": "50K+ logs analyzed",
            "description": "Retrieval-augmented analysis that helps teams find relevant signals across large volumes of logs.",
        },
        {
            "title": "AI-Powered Observability",
            "tech": "Analytics · Event processing · Automation",
            "impact": "100K+ daily events",
            "description": "An observability approach using analytics and automation to process operational event streams.",
        },
    ]
    project_columns = st.columns(3)
    for column, project in zip(project_columns, projects):
        with column:
            st.markdown(
                f'''<div class="portfolio-card">
                    <h3>{project["title"]}</h3>
                    <p class="tech">{project["tech"]}</p>
                    <p>{project["description"]}</p>
                    <div class="impact">{project["impact"]}</div>
                </div>''',
                unsafe_allow_html=True,
            )

elif section == "Career journey":
    st.markdown('<div class="eyebrow">Experience</div>', unsafe_allow_html=True)
    st.title("Career journey")
    st.markdown('<p class="section-note">A progression through engineering, consulting and technical leadership.</p>', unsafe_allow_html=True)

    roles = [
        ("JPMorgan Chase", "Senior Lead Engineer", "2018 – Present"),
        ("Virtusa", "Lead Consultant", "2014 – 2018"),
        ("Mindtree", "Technical Specialist", "2010 – 2013"),
        ("Verizon", "Software Engineer", "2009 – 2010"),
        ("CSC", "Software Engineer", "2006 – 2009"),
    ]
    for index, (company, title, dates) in enumerate(roles, start=1):
        st.markdown(
            f'''<div class="portfolio-card" style="margin-bottom: 12px;">
                <span class="timeline-date">{index:02d} &nbsp;·&nbsp; {dates}</span>
                <h3 style="margin: .45rem 0 .1rem;">{company}</h3>
                <p style="margin: 0;">{title}</p>
            </div>''',
            unsafe_allow_html=True,
        )

else:
    st.markdown('<div class="eyebrow">Learning & credentials</div>', unsafe_allow_html=True)
    st.title("Credentials")
    credential_columns = st.columns(2)
    with credential_columns[0]:
        st.markdown(
            '<div class="portfolio-card"><p class="eyebrow">Cloud</p><h3>AWS Certified Cloud Practitioner</h3><p>Amazon Web Services</p></div>',
            unsafe_allow_html=True,
        )
    with credential_columns[1]:
        st.markdown(
            '<div class="portfolio-card"><p class="eyebrow">Business education</p><h3>MBA</h3><p>Wilmington University</p><p class="impact">Expected January 2027</p></div>',
            unsafe_allow_html=True,
        )

st.markdown("<br><hr>", unsafe_allow_html=True)
st.caption("AI Engineering · Architecture · Leadership")

