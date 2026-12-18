import json
from pathlib import Path
from urllib.parse import quote

import streamlit as st


ROOT = Path(__file__).parent
ICON_PATH = ROOT / "public" / "ai-teach-icon.png"
WHATSAPP_NUMBER = "923431999885"

PAGE_NAMES = {
    "en": ["Home", "Course", "About", "Projects", "Resources", "Contact", "Join next batch"],
    "ur": ["ہوم", "کورس", "تعارف", "پروجیکٹس", "وسائل", "رابطہ", "بیچ میں شامل ہوں"],
    "ps": ["کور", "کورس", "په اړه", "پروژې", "وسایل", "اړیکه", "ټولګي کې شامل شئ"],
}


@st.cache_data
def load_messages(locale):
    with (ROOT / "messages" / f"{locale}.json").open("r", encoding="utf-8") as file:
        return json.load(file)


st.set_page_config(
    page_title="AI Teach",
    page_icon=str(ICON_PATH) if ICON_PATH.is_file() else "🤖",
    layout="wide",
)

st.markdown(
    """
    <style>
    :root {
        --ink: #102a43;
        --ink-soft: #5d7186;
        --teal: #087f8c;
        --paper: #ffffff;
        --mist: #f4f8fa;
        --line: #dde7ec;
    }
    .stApp {
        background: var(--paper);
        color: var(--ink);
        font-family: "Segoe UI", Arial, sans-serif;
    }
    section[data-testid="stSidebar"] {
        background: #f4f8fa;
        border-right: 1px solid #dde7ec;
    }
    h1, h2, h3 {
        color: var(--ink) !important;
        letter-spacing: -0.03em;
    }
    p, li, label {
        color: var(--ink-soft);
    }
    .hero {
        padding: 72px 52px;
        border-radius: 24px;
        background: linear-gradient(135deg, #0b1f33 0%, #102b43 58%, #0d3d4b 100%);
        color: white;
        overflow: hidden;
    }
    .hero h1, .hero p {
        color: white !important;
        max-width: 800px;
    }
    .hero h1 { font-size: 3.6rem; margin-bottom: 18px; }
    .hero p { font-size: 1.15rem; }
    .eyebrow {
        color: #087f8c;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: .12em;
    }
    .card {
        height: 100%;
        padding: 24px;
        border: 1px solid #dde7ec;
        border-radius: 16px;
        background: white;
        box-shadow: 0 10px 35px rgba(16,42,67,.06);
    }
    .metric-card {
        padding: 18px;
        border: 1px solid #dde7ec;
        border-radius: 14px;
        background: #f4f8fa;
        margin-bottom: 12px;
    }
    .week-row {
        display: flex;
        gap: 16px;
        padding: 16px 0;
        border-top: 1px solid #dde7ec;
    }
    .week-number {
        min-width: 42px;
        height: 42px;
        display: grid;
        place-items: center;
        border-radius: 50%;
        background: #eef6f7;
        color: #087f8c;
        font-weight: 800;
    }
    .final-cta {
        padding: 36px;
        border-radius: 18px;
        background: linear-gradient(115deg, #087f8c, #0b4f67);
        color: white;
    }
    .final-cta h2, .final-cta p { color: white !important; }
    .rtl { direction: rtl; text-align: right; }
    .stButton > button, .stLinkButton > a {
        border-radius: 10px;
        min-height: 48px;
        font-weight: 750;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


locale = st.session_state.get("locale", "en")
with st.sidebar:
    if ICON_PATH.is_file():
        st.image(str(ICON_PATH), width=70)
    else:
        st.markdown("## 🤖")
    st.markdown("### AI Teach")
    locale = st.selectbox(
        "Language / زبان / ژبه",
        ["en", "ur", "ps"],
        index=["en", "ur", "ps"].index(locale),
        format_func={"en": "English", "ur": "اردو", "ps": "پښتو"}.get,
    )
    st.session_state["locale"] = locale

    pages = PAGE_NAMES[locale]
    page = st.radio("Navigation", pages, label_visibility="collapsed")

text = load_messages(locale)
rtl = locale != "en"
if rtl:
    st.markdown('<div class="rtl">', unsafe_allow_html=True)


def whatsapp_link(message):
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"


def show_course_details():
    cols = st.columns(4)
    facts = [
        (text["common"]["duration"], "2 months · 8 weeks"),
        (text["common"]["price"], "PKR 12,000"),
        (text["common"]["mode"], "Live online classes"),
        ("Next batch", "[DATE TO BE CONFIRMED]"),
    ]
    for column, (label, value) in zip(cols, facts):
        with column:
            st.markdown(f'<div class="metric-card"><strong>{value}</strong><br><small>{label}</small></div>', unsafe_allow_html=True)


def show_home():
    home = text["home"]
    st.markdown(
        f"""
        <div class="hero">
          <p class="eyebrow" style="color:#83ded6">{home["eyebrow"]}</p>
          <h1>{home["headline"]}</h1>
          <p>{home["intro"]}</p>
          <p><strong>{text["common"]["tagline"]}</strong></p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    c1, c2, c3 = st.columns(3)
    for column, title, body in zip(
        [c1, c2, c3],
        [home["webTitle"], home["appTitle"], home["botTitle"]],
        [home["webText"], home["appText"], home["botText"]],
    ):
        with column:
            st.markdown(f'<div class="card"><h3>{title}</h3><p>{body}</p></div>', unsafe_allow_html=True)

    st.markdown("## " + home["learnTitle"])
    st.write(home["learnIntro"])
    show_course_details()

    st.markdown("## " + home["roadmapTitle"])
    st.write(home["roadmapIntro"])
    course_weeks = [
        ("AI foundations", "Understand what AI is and use tools safely."),
        ("Prompt engineering", "Write clear prompts for better results."),
        ("AI for study and work", "Use AI for research and productivity."),
        ("AI for freelancing", "Explore practical AI workflows."),
        ("Web development with AI", "Plan and build a website."),
        ("App development with AI", "Turn an idea into an app prototype."),
        ("Build an AI chatbot", "Create a working web chatbot."),
        ("Final project", "Present work and plan your next step."),
    ]
    for index, (title, body) in enumerate(course_weeks, 1):
        st.markdown(
            f'<div class="week-row"><div class="week-number">{index}</div><div><h3>{title}</h3><p>{body}</p></div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("## " + home["faqTitle"])
    for question, answer in home["faq"]:
        with st.expander(question):
            st.write(answer)

    st.markdown(
        f"""
        <div class="final-cta">
          <h2>{home["finalTitle"]}</h2>
          <p>{home["finalText"]}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    st.link_button(text["common"]["join"], whatsapp_link(text["common"]["whatsappPrefill"]), type="primary")


def show_course():
    course = text["course"]
    st.markdown('<p class="eyebrow">' + course["eyebrow"] + "</p>", unsafe_allow_html=True)
    st.title(course["headline"])
    st.write(course["intro"])
    show_course_details()

    st.markdown("## " + course["outlineTitle"])
    course_weeks = [
        ("AI foundations", "Understand what AI is and use tools safely."),
        ("Prompt engineering", "Write clear prompts for better results."),
        ("AI for study and work", "Use AI for research and productivity."),
        ("AI for freelancing", "Explore practical AI workflows."),
        ("Web development with AI", "Plan and build a website."),
        ("App development with AI", "Turn an idea into an app prototype."),
        ("Build an AI chatbot", "Create a working web chatbot."),
        ("Final project", "Present work and plan your next step."),
    ]
    for index, (title, body) in enumerate(course_weeks, 1):
        st.markdown(
            f'<div class="week-row"><div class="week-number">{index}</div><div><h3>{title}</h3><p>{body}</p></div></div>',
            unsafe_allow_html=True,
        )

    left, right = st.columns(2)
    with left:
        st.markdown("## " + course["toolsTitle"])
        for item in course["tools"]:
            st.markdown(f"- {item}")
        st.caption(course["toolsNote"])
    with right:
        st.markdown("## " + course["projectsTitle"])
        for item in course["projects"]:
            st.markdown(f"- {item}")
        st.info(course["projectsNote"])

    st.markdown("## " + course["audienceTitle"])
    st.write(" • ".join(course["audience"]))
    st.markdown("## " + course["requirementsTitle"])
    st.write(course["requirements"])
    st.success(course["outcome"])


def show_about():
    about = text["about"]
    st.markdown('<p class="eyebrow">' + about["eyebrow"] + "</p>", unsafe_allow_html=True)
    st.title(about["headline"])
    st.write(about["intro"])
    left, right = st.columns([1, 3])
    with left:
        profile = ROOT / "public" / "instructor-profile.webp"
        if profile.exists():
            st.image(str(profile), width=230)
    with right:
        st.markdown("### " + about["storyTitle"])
        st.write(about["story"])
    st.markdown("## " + about["approachTitle"])
    for index, item in enumerate(about["approach"], 1):
        st.markdown(f"**0{index}.** {item}")
    st.caption(about["placeholder"])


def show_projects():
    projects = text["projects"]
    st.markdown('<p class="eyebrow">' + projects["eyebrow"] + "</p>", unsafe_allow_html=True)
    st.title(projects["headline"])
    st.write(projects["intro"])
    st.markdown(
        f'<div class="card"><h3>{projects["emptyTitle"]}</h3><p>{projects["emptyText"]}</p></div>',
        unsafe_allow_html=True,
    )


def show_resources():
    resources = text["resources"]
    st.markdown('<p class="eyebrow">' + resources["eyebrow"] + "</p>", unsafe_allow_html=True)
    st.title(resources["headline"])
    st.write(resources["intro"])
    for title, body in resources["items"]:
        with st.expander(title):
            st.write(body)
    st.info(resources["cta"])


def show_contact():
    contact = text["contact"]
    st.markdown('<p class="eyebrow">' + contact["eyebrow"] + "</p>", unsafe_allow_html=True)
    st.title(contact["headline"])
    st.write(contact["intro"])
    st.link_button(
        text["common"]["whatsapp"],
        whatsapp_link(text["common"]["whatsappPrefill"]),
        type="primary",
    )
    st.write("**" + contact["locationTitle"] + ":** " + text["common"]["location"])
    st.write(f"**WhatsApp:** +92 343 1999885")


def show_enroll():
    enroll = text["enroll"]
    st.markdown('<p class="eyebrow">' + enroll["eyebrow"] + "</p>", unsafe_allow_html=True)
    st.title(enroll["headline"])
    st.write(enroll["intro"])

    with st.form("enquiry"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input(enroll["name"], max_chars=100)
            phone = st.text_input(enroll["phone"], max_chars=30)
            city = st.text_input(enroll["city"], max_chars=100)
        with col2:
            email = st.text_input(enroll["email"], max_chars=254)
            level = st.selectbox(enroll["level"], enroll["levelOptions"])
            language = st.selectbox(enroll["language"], enroll["languageOptions"])
        message = st.text_area(enroll["message"], max_chars=1500)
        submitted = st.form_submit_button(enroll["submit"], type="primary")

    if submitted:
        if not name or not phone or not email or not city or level == enroll["levelOptions"][0] or language == enroll["languageOptions"][0]:
            st.error(enroll["invalid"])
        else:
            whatsapp_message = (
                f"Hi AI Teach, I want to join the AI Master Class.\n"
                f"Name: {name}\n"
                f"WhatsApp: {phone}\n"
                f"Email: {email}\n"
                f"City: {city}\n"
                f"Current level: {level}\n"
                f"Preferred class language: {language}\n"
                f"Message: {message or '(none)'}"
            )
            st.success(enroll["successText"])
            st.link_button(enroll["sendViaWhatsApp"], whatsapp_link(whatsapp_message), type="primary")


page_index = {
    "Home": show_home,
    "Course": show_course,
    "About": show_about,
    "Projects": show_projects,
    "Resources": show_resources,
    "Contact": show_contact,
    "Join next batch": show_enroll,
}.get(page)

if page_index:
    page_index()
else:
    # Urdu/Pashto share the English section logic through the localized labels.
    localized_index = pages.index(page)
    english_pages = ["Home", "Course", "About", "Projects", "Resources", "Contact", "Join next batch"]
    mapping = dict(zip(pages, english_pages))
    {
        "Home": show_home,
        "Course": show_course,
        "About": show_about,
        "Projects": show_projects,
        "Resources": show_resources,
        "Contact": show_contact,
        "Join next batch": show_enroll,
    }[mapping[page]]()

if rtl:
    st.markdown("</div>", unsafe_allow_html=True)
