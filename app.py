
import streamlit as st
import html
from datetime import datetime, timedelta

# =========================================================
# VIT SMARTSTUDY AI
# =========================================================

st.set_page_config(
    page_title="VIT SmartStudy AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "registration": "",
    "quiz_score": {},
    "quiz_attempts": {},
    "lesson_history": [],
    "campus_search": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: #101322;
    color: #F3F4F6;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#171B30,#111426);
    border-right: 1px solid #353957;
}

[data-testid="stSidebar"] h1 {
    color: #FFFFFF;
    font-size: 23px;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #D0D3E5;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 10px 12px;
    margin: 3px 0;
    transition: 0.2s;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #292D49;
    border-color: #6255A5;
}

.hero {
    background: linear-gradient(120deg,#171B3A,#35246B,#493B91);
    padding: 42px 35px;
    border-radius: 22px;
    border: 1px solid #6654AD;
    margin: 10px 0 28px 0;
}

.hero-tag {
    color: #C4B5FD;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 2px;
}

.hero h1 {
    color: white;
    font-size: 40px;
    line-height: 1.2;
}

.hero p {
    color: #DDD6FE;
    font-size: 16px;
    line-height: 1.8;
}

.hero-reg {
    color: white;
    background: #ffffff18;
    border: 1px solid #ffffff35;
    padding: 12px 16px;
    border-radius: 10px;
    display: inline-block;
    margin-top: 12px;
}

.app-card {
    background: linear-gradient(145deg,#20243B,#171A2C);
    border: 1px solid #393D5C;
    border-radius: 17px;
    padding: 23px 19px;
    min-height: 225px;
    margin-bottom: 12px;
}

.app-card:hover {
    border-color: #A78BFA;
}

.app-icon {
    font-size: 35px;
    margin-bottom: 14px;
}

.app-card h3 {
    color: white;
    font-size: 20px;
}

.app-card p {
    color: #B9BDD0;
    font-size: 14px;
    line-height: 1.7;
}

.app-label {
    color: #C4B5FD;
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 1px;
}

.info-card {
    background: #1B2036;
    border: 1px solid #383D5D;
    border-radius: 14px;
    padding: 18px;
    margin-bottom: 12px;
}

.info-card h4 {
    color: #C4B5FD;
}

.info-card p {
    color: #D1D5E5;
    line-height: 1.7;
}

.section-tag {
    color: #A78BFA;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 2px;
}

.bottom-banner {
    background: #24213D;
    border: 1px solid #51417D;
    border-radius: 15px;
    padding: 22px;
    margin-top: 15px;
}

.bottom-banner h4 {
    color: white;
}

.bottom-banner p {
    color: #C4C1D8;
}

.stButton button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
}

div[data-testid="stMetric"] {
    background: #1B2036;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #383D5D;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# NAVIGATION
# =========================================================

st.sidebar.markdown("# 🎓 VIT SmartStudy AI")
st.sidebar.caption("YOUR PERSONAL LEARNING COMPANION")
st.sidebar.markdown("---")

st.sidebar.markdown("### Student Profile")

st.sidebar.text_input(
    "Registration Number",
    key="registration",
    placeholder="Enter your VIT registration number"
)

st.sidebar.markdown("---")
st.sidebar.markdown("### APPLICATIONS")

page = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Home",
        "📅 Study Planner",
        "🏫 Smart Campus",
        "👨‍🏫 AI Tutor"
    ],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div style="background:#252944;padding:15px;border-radius:12px;">
<p style="color:#C4B5FD;font-size:11px;font-weight:bold;">
SMART LEARNING ECOSYSTEM
</p>
<p style="color:white;font-size:13px;">
Plan your time.<br>
Explore your campus.<br>
Learn without limits.
</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.caption("BACSE205 | VIT Winter Semester 2026–27")


# ---------------- REGISTRATION DISPLAY ----------------

registration = st.session_state.registration.strip()
safe_registration = html.escape(registration)

st.markdown(
    f"**Registration Number:** "
    f"{safe_registration if safe_registration else 'Enter your registration number in the sidebar'}"
)

st.markdown("---")


# =========================================================
# HOME PAGE
# =========================================================

if page == "🏠 Home":

    st.markdown(f"""
    <div class="hero">
        <div class="hero-tag">VIT • SMART LEARNING ECOSYSTEM</div>
        <h1>Learn Smarter.<br>Plan Better. Achieve More.</h1>
        <p>
        Your personal AI-powered study companion.
        Manage your academic schedule, explore campus
        facilities and understand difficult concepts
        through personalised learning.
        </p>
        <div class="hero-reg">
        🎓 Registration Number:
        {safe_registration if safe_registration else "Enter your registration number"}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-tag">YOUR PERSONAL AI TOOLS</div>',
                unsafe_allow_html=True)

    st.header("Everything you need to study smarter.")

    st.write(
        "Three intelligent applications designed to make "
        "your academic experience easier and more productive."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="app-card">
            <div class="app-icon">📅</div>
            <div class="app-label">01 • PRODUCTIVITY</div>
            <h3>AI Study Planner</h3>
            <p>
            Create personalised study schedules using
            subject difficulty, exam dates and available time.
            Organise your preparation effectively.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="app-card">
            <div class="app-icon">🏫</div>
            <div class="app-label">02 • CAMPUS ASSISTANCE</div>
            <h3>Smart Campus</h3>
            <p>
            Explore academic blocks, libraries, food courts,
            sports facilities and student support services.
            Find relevant campus information quickly.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="app-card">
            <div class="app-icon">🧑‍🏫</div>
            <div class="app-label">03 • PERSONAL LEARNING</div>
            <h3>AI Tutor</h3>
            <p>
            Understand concepts with detailed explanations,
            practical examples and quizzes at three
            different learning levels.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown('<div class="section-tag">PLATFORM OVERVIEW</div>',
                unsafe_allow_html=True)

    st.header("One assistant. Three powerful capabilities.")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("AI Applications", "03")
        st.caption("Integrated student assistants")

    with c2:
        st.metric("Learning Levels", "03")
        st.caption("Basic to Advanced")

    with c3:
        st.metric("Learning Focus", "Personalised")
        st.caption("Student-centred learning")

    st.markdown("""
    <div class="bottom-banner">
        <h4>✨ Your academic journey starts here.</h4>
        <p>
        Select an application from the navigation panel
        and explore your personal study assistant.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# STUDY PLANNER
# =========================================================

elif page == "📅 Study Planner":

    st.title("📅 AI Study Timetable Agent")

    st.write(
        "Generate a personalised study timetable based on "
        "your subjects, difficulty, exam urgency and available hours."
    )

    st.info(
        "The planner uses a priority-based rule system to "
        "allocate more time to difficult and urgent subjects."
    )

    st.subheader("1. Enter Your Subjects")

    subjects_input = st.text_area(
        "Enter one subject per line: Subject, Difficulty, Days until exam",
        value=(
            "Mathematics, High, 3\n"
            "Python, Medium, 10\n"
            "DBMS, Low, 15"
        ),
        height=125
    )

    c1, c2 = st.columns(2)

    with c1:
        study_hours = st.slider(
            "Available study hours per day",
            1, 12, 4
        )

    with c2:
        start_time = st.time_input(
            "Preferred study start time",
            value=datetime.strptime("08:00", "%H:%M").time()
        )

    if st.button("🚀 Generate My Timetable", type="primary"):

        subjects = []
        errors = []

        for number, line in enumerate(subjects_input.splitlines(), 1):

            if not line.strip():
                continue

            parts = [x.strip() for x in line.split(",")]

            if len(parts) != 3:
                errors.append(f"Line {number}: Invalid format.")
                continue

            name, difficulty, days = parts

            try:
                days = int(days)
            except ValueError:
                errors.append(f"Line {number}: Enter valid exam days.")
                continue

            difficulty = difficulty.capitalize()

            if difficulty not in ["High", "Medium", "Low"]:
                errors.append(f"Line {number}: Invalid difficulty.")
                continue

            if days < 0 or not name:
                errors.append(f"Line {number}: Invalid subject information.")
                continue

            subjects.append({
                "name": name,
                "difficulty": difficulty,
                "days": days
            })

        if errors:
            for error in errors:
                st.error(error)

        elif not subjects:
            st.error("Please enter at least one valid subject.")

        elif len(subjects) > 20:
            st.error("Maximum 20 subjects allowed.")

        else:

            weights = []

            for subject in subjects:

                weight = {
                    "High": 3,
                    "Medium": 2,
                    "Low": 1
                }[subject["difficulty"]]

                if subject["days"] <= 7:
                    weight += 2
                elif subject["days"] <= 14:
                    weight += 1

                weights.append(weight)

            total_blocks = study_hours * 2
            allocations = [0] * len(subjects)

            for _ in range(total_blocks):

                index = max(
                    range(len(subjects)),
                    key=lambda i: (
                        weights[i] / (allocations[i] + 1),
                        -i
                    )
                )

                allocations[index] += 1

            st.success("Your timetable has been generated!")

            st.subheader("2. Subject Priority")

            for i, subject in enumerate(subjects):

                minutes = allocations[i] * 30

                st.write(
                    f"**{subject['name']}** — "
                    f"{minutes} minutes"
                )

                st.progress(allocations[i] / total_blocks)

            st.subheader("3. Your Daily Timetable")

            current = datetime.combine(
                datetime.today(),
                start_time
            )

            timetable = []
            session_number = 0

            for i, subject in enumerate(subjects):

                for _ in range(allocations[i]):

                    session_number += 1

                    end = current + timedelta(minutes=30)

                    timetable.append({
                        "Session": session_number,
                        "Start Time": current.strftime("%I:%M %p"),
                        "End Time": end.strftime("%I:%M %p"),
                        "Subject": subject["name"],
                        "Difficulty": subject["difficulty"],
                        "Duration": "30 minutes"
                    })

                    current = end

                    if session_number % 2 == 0:
                        current += timedelta(minutes=10)

            st.dataframe(
                timetable,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("4. Recommendations")

            highest = max(
                range(len(subjects)),
                key=lambda i: weights[i]
            )

            st.info(
                f"Your highest priority subject is "
                f"{subjects[highest]['name']}. "
                "Complete its allocated sessions first."
            )

            st.caption(
                "Decision method: Weighted priority based on "
                "subject difficulty and exam urgency."
            )


# =========================================================
# SMART CAMPUS
# =========================================================

elif page == "🏫 Smart Campus":

    st.title("🏫 VIT Smart Campus Assistant")

    st.write(
        "Explore campus facilities and discover useful "
        "locations based on your daily requirements."
    )

    st.info(
        "Campus location information below is for VIT Vellore. "
        "Use the official campus information for final directions."
    )

    # Facility database

    facilities = [

        {
            "name": "Periyar EVR Central Library",
            "category": "Academic",
            "icon": "📚",
            "location": "Central Library, VIT Vellore campus.",
            "details": "A major academic resource centre with books, journals, e-books, research resources, online catalogue and RFID-enabled library services.",
            "keywords": ["library", "books", "reading", "research", "study"]
        },

        {
            "name": "Silver Jubilee Tower (SJT)",
            "category": "Academic",
            "icon": "🏢",
            "location": "SJT academic block.",
            "details": "An important academic building with classrooms and teaching facilities.",
            "keywords": ["sjt", "silver jubilee", "class", "classroom"]
        },

        {
            "name": "Technology Tower (TT)",
            "category": "Academic",
            "icon": "💻",
            "location": "Technology Tower, VIT campus.",
            "details": "An academic and research block associated with engineering and technology teaching facilities.",
            "keywords": ["tt", "technology tower", "engineering", "computer"]
        },

        {
            "name": "G.D. Naidu Block (GDN)",
            "category": "Academic",
            "icon": "🏫",
            "location": "GDN academic block.",
            "details": "An academic building with teaching facilities and a campus canteen.",
            "keywords": ["gdn", "naidu", "classes", "canteen"]
        },

        {
            "name": "Mahatma Gandhi Block",
            "category": "Academic",
            "icon": "🏛️",
            "location": "Gandhi Block, VIT Vellore.",
            "details": "An academic block. The lower-ground area also has a food court.",
            "keywords": ["gandhi", "mgb", "food court"]
        },

        {
            "name": "SMV Building",
            "category": "Academic",
            "icon": "🔬",
            "location": "Sri M. Visvesvaraya Building.",
            "details": "An academic and laboratory building on the VIT campus.",
            "keywords": ["smv", "visvesvaraya", "hexagon", "lab"]
        },

        {
            "name": "CDMM Building",
            "category": "Academic",
            "icon": "🏢",
            "location": "Centre for Disaster Mitigation and Management building.",
            "details": "A specialised academic and research facility.",
            "keywords": ["cdmm", "disaster", "research"]
        },

        {
            "name": "Pearl Research Park (PRP)",
            "category": "Academic",
            "icon": "🧪",
            "location": "PRP academic and research area.",
            "details": "A research-oriented campus facility.",
            "keywords": ["prp", "pearl", "research", "hexagon"]
        },

        {
            "name": "Anna Auditorium",
            "category": "Events",
            "icon": "🎤",
            "location": "Beside the volleyball and basketball courts.",
            "details": "A major auditorium used for university events, conferences and student programmes.",
            "keywords": ["anna", "auditorium", "event", "seminar", "conference"]
        },

        {
            "name": "Periyar EVR Central Library Study Resources",
            "category": "Academic",
            "icon": "📖",
            "location": "Periyar EVR Central Library.",
            "details": "Students can access academic books, journals, digital resources and research materials.",
            "keywords": ["journal", "ebook", "digital library", "resources"]
        },

        {
            "name": "Food Court near Technology Tower",
            "category": "Food",
            "icon": "🍔",
            "location": "Central campus area near Technology Tower.",
            "details": "One of the campus dining areas. VIT describes a canteen near Technology Tower.",
            "keywords": ["food", "food court", "eat", "hungry", "lunch"]
        },

        {
            "name": "GDN Canteen",
            "category": "Food",
            "icon": "🍱",
            "location": "G.D. Naidu Block area.",
            "details": "A campus canteen serving meals and refreshments.",
            "keywords": ["gdn canteen", "canteen", "snacks", "breakfast"]
        },

        {
            "name": "SJT Canteen",
            "category": "Food",
            "icon": "☕",
            "location": "Silver Jubilee Tower area.",
            "details": "A campus dining option associated with the SJT area.",
            "keywords": ["sjt canteen", "coffee", "food"]
        },

        {
            "name": "Sri Narayani Health Centre",
            "category": "Health",
            "icon": "🏥",
            "location": "Dr. A.L. Mudaliar Block.",
            "details": "The campus health centre provides medical assistance to the campus community.",
            "keywords": ["health", "hospital", "doctor", "medical", "sick"]
        },

        {
            "name": "Campus Sports Facilities",
            "category": "Sports",
            "icon": "⚽",
            "location": "Sports facilities distributed across the campus.",
            "details": "VIT provides outdoor playgrounds and indoor sports courts across its sports infrastructure.",
            "keywords": ["sports", "football", "basketball", "cricket", "volleyball", "play"]
        },

        {
            "name": "Gymnasium",
            "category": "Sports",
            "icon": "🏋️",
            "location": "Campus and hostel sports facilities.",
            "details": "Fitness facilities are available as part of the campus sports and hostel amenities.",
            "keywords": ["gym", "fitness", "workout", "exercise"]
        },

        {
            "name": "Swimming Pool",
            "category": "Sports",
            "icon": "🏊",
            "location": "Campus sports and aquatics facilities.",
            "details": "Swimming facilities are included in VIT's sports infrastructure. Check current access arrangements.",
            "keywords": ["swimming", "pool", "swim"]
        },

        {
            "name": "Hostel Facilities",
            "category": "Residential",
            "icon": "🏠",
            "location": "Separate men's and women's hostel zones.",
            "details": "Residential facilities include study furniture, Wi-Fi, laundry, food kiosks, sports amenities and other student services.",
            "keywords": ["hostel", "room", "residence", "accommodation"]
        },

        {
            "name": "Office of Students' Welfare",
            "category": "Student Support",
            "icon": "🤝",
            "location": "VIT campus student-support services.",
            "details": "A student-support office associated with student activities and welfare services.",
            "keywords": ["welfare", "student support", "clubs", "activities"]
        },

        {
            "name": "Centre for VIT Happiness and Well Being",
            "category": "Student Support",
            "icon": "💚",
            "location": "SMV / Hexagon Building.",
            "details": "A campus support centre focused on student happiness and well-being.",
            "keywords": ["counselling", "wellbeing", "happiness", "support", "stress"]
        },

        {
            "name": "VTOP",
            "category": "Digital Services",
            "icon": "🌐",
            "location": "Online student portal.",
            "details": "The university's digital portal for student academic and administrative services.",
            "keywords": ["vtop", "portal", "attendance", "marks", "course", "academic"]
        },

        {
            "name": "Auditorium Facilities",
            "category": "Events",
            "icon": "🎭",
            "location": "Multiple auditorium venues across the campus.",
            "details": "VIT has multiple auditoriums used for seminars, lectures, conferences and events.",
            "keywords": ["auditorium", "event hall", "stage", "seminar"]
        }
    ]

    # Search and filters

    st.subheader("🔎 Find a Campus Facility")

    search_text = st.text_input(
        "Search by facility, building or requirement",
        placeholder="Example: library, food, sports, TT, doctor..."
    )

    categories = [
        "All",
        "Academic",
        "Food",
        "Health",
        "Sports",
        "Residential",
        "Events",
        "Student Support",
        "Digital Services"
    ]

    selected_category = st.selectbox(
        "Filter by category",
        categories
    )

    filtered = []

    for facility in facilities:

        matches_category = (
            selected_category == "All"
            or facility["category"] == selected_category
        )

        search_space = (
            facility["name"] + " " +
            facility["location"] + " " +
            facility["details"] + " " +
            " ".join(facility["keywords"])
        ).lower()

        matches_search = (
            not search_text.strip()
            or search_text.lower() in search_space
        )

        if matches_category and matches_search:
            filtered.append(facility)

    st.caption(f"{len(filtered)} matching facilities")

    if filtered:

        for facility in filtered:

            with st.expander(
                f"{facility['icon']}  {facility['name']}  •  {facility['category']}"
            ):

                st.write("**Location / Area**")
                st.write(facility["location"])

                st.write("**About this facility**")
                st.write(facility["details"])

                query = facility["name"] + " VIT Vellore"

                map_url = (
                    "https://www.google.com/maps/search/?api=1&query="
                    + __import__("urllib.parse", fromlist=["quote"]).quote(query)
                )

                st.link_button(
                    "📍 Search on Google Maps",
                    map_url
                )

    else:

        st.warning("No matching facility found. Try another search.")

    st.markdown("---")

    # Natural language recommendation

    st.subheader("🤖 Campus Recommendation Assistant")

    requirement = st.text_input(
        "Tell me what you need",
        placeholder="Example: I want a quiet place to study"
    )

    if st.button("Recommend a Facility", type="primary"):

        words = requirement.lower().split()

        scored = []

        for facility in facilities:

            keywords = facility["keywords"]

            score = 0

            for keyword in keywords:

                if keyword in requirement.lower():
                    score += 3
                elif keyword in words:
                    score += 1

            if score > 0:
                scored.append((score, facility))

        scored.sort(key=lambda x: x[0], reverse=True)

        if scored:

            st.success("Here are your recommended facilities.")

            for score, facility in scored[:3]:

                st.markdown(f"### {facility['icon']} {facility['name']}")

                st.write(facility["details"])

                st.caption("Location: " + facility["location"])

        else:

            st.warning(
                "I couldn't understand that requirement. "
                "Try words such as library, food, gym, medical or sports."
            )

    st.markdown("---")

    st.subheader("🌐 Official Campus Resources")

    st.markdown(
        "- [VIT Infrastructure](https://vit.ac.in/about/infrastructure)"
    )

    st.markdown(
        "- [VIT Academic Blocks](https://vit.ac.in/academic-blocks-geo-tagged-photos)"
    )

    st.markdown(
        "- [VIT Library](https://vit.ac.in/academics/library)"
    )

    st.markdown(
        "- [VIT Campus Tour](https://campustour.vit.ac.in/)"
    )

    st.caption(
        "Facility descriptions are informational. Verify exact room numbers, "
        "access rules and current operating hours before travelling."
    )


# =========================================================
# AI TUTOR
# =========================================================

elif page == "👨‍🏫 AI Tutor":

    st.title("👨‍🏫 AI Personal Tutor")

    st.write(
        "Learn academic subjects with detailed explanations, "
        "step-by-step examples and level-based learning."
    )

    st.info(
        "Choose a subject, topic and learning level. "
        "The tutor will provide a structured lesson and a knowledge check."
    )

    # -----------------------------------------------------
    # DETAILED LEARNING CONTENT
    # -----------------------------------------------------

    tutor_data = {

        "Python": {

            "Loops": {

                "Basic": {

                    "definition": """
A loop is a programming structure that allows us to execute
a particular block of code repeatedly.

Instead of writing the same instruction many times,
we use a loop to repeat the operation automatically.

Python mainly provides two types of loops:
1. For loop
2. While loop
""",

                    "working": """
A for loop is generally used when we want to iterate over
a sequence such as a list, string or range of numbers.

A while loop is used when we want to repeat instructions
as long as a particular condition remains true.
""",

                    "example": """
for i in range(1, 6):
    print(i)

Output:
1
2
3
4
5
""",

                    "application": """
Loops are commonly used for:
• Printing multiple values.
• Processing lists of student marks.
• Repeating calculations.
• Reading records from files.
• Performing repetitive tasks automatically.
""",

                    "takeaways": [
                        "Loops reduce repeated code.",
                        "For loops iterate over sequences.",
                        "While loops depend on conditions.",
                        "Indentation defines the loop body."
                    ]
                },

                "Intermediate": {

                    "definition": """
Python provides for and while loops to control repeated execution.

The for loop takes an iterable object and processes its elements
one by one. The while loop checks a Boolean condition before
every iteration.
""",

                    "working": """
A for loop is suitable when the number of iterations is known
or when we need to process a collection.

A while loop is suitable when repetition depends on a changing
condition.

Python also provides:
• break – terminates a loop.
• continue – skips the current iteration.
• else – executes when a loop finishes normally.
""",

                    "example": """
numbers = [10, 20, 30, 40]

total = 0

for number in numbers:
    total += number

print("Total:", total)

Output:
Total: 100
""",

                    "application": """
Loops are useful in:
• Searching and sorting algorithms.
• Processing database records.
• Analysing student performance.
• Reading data from files.
• Automating repeated calculations.
""",

                    "takeaways": [
                        "For loops process iterable objects.",
                        "While loops depend on conditions.",
                        "Break terminates the loop.",
                        "Continue skips one iteration.",
                        "Nested loops contain another loop inside."
                    ]
                },

                "Advanced": {

                    "definition": """
Loops are control-flow constructs that repeatedly execute
a statement block. Their performance depends on the number
of iterations and the work performed inside each iteration.

Nested loops can increase computational complexity significantly.
""",

                    "working": """
Consider a nested loop where both the outer and inner loops
execute n times.

The total number of iterations becomes approximately n × n.

Therefore, the time complexity is O(n²).

A single loop that processes n elements generally has O(n)
time complexity.

Python also supports iterators and generators, which can
process large sequences efficiently without storing every
element in memory.
""",

                    "example": """
numbers = [1, 2, 3, 4]

for i in numbers:
    for j in numbers:
        print(i, j)

Output:
(1,1), (1,2), (1,3), (1,4)
...
(4,4)

Total iterations = 4 × 4 = 16
Time complexity = O(n²)
""",

                    "application": """
Advanced loop concepts are important in:
• Matrix operations.
• Graph traversal.
• Searching and sorting.
• Data processing pipelines.
• Algorithm optimisation.
• Large-scale dataset processing.
""",

                    "takeaways": [
                        "Nested loops may produce quadratic complexity.",
                        "Loop complexity depends on iteration count.",
                        "Generators can reduce memory consumption.",
                        "Avoid unnecessary nested iterations.",
                        "Algorithm efficiency matters for large datasets."
                    ]
                }
            },

            "Functions": {

                "Basic": {

                    "definition": """
A function is a reusable block of code that performs a
particular task.

Functions help us organise a program into smaller parts.
Instead of writing the same code repeatedly, we define it
once and call it whenever needed.
""",

                    "working": """
In Python, the def keyword is used to define a function.

A function can receive input values called parameters.
It can also return a result using the return statement.
""",

                    "example": """
def greet():
    print("Welcome to VIT!")

greet()

Output:
Welcome to VIT!
""",

                    "application": """
Functions are useful for:
• Reusing code.
• Performing calculations.
• Organising large programs.
• Separating different tasks.
• Making code easier to understand.
""",

                    "takeaways": [
                        "Use def to define a function.",
                        "Call a function using its name.",
                        "Parameters provide input.",
                        "Return provides an output."
                    ]
                },

                "Intermediate": {

                    "definition": """
Functions allow programmers to divide a program into
independent and reusable components.

They improve modularity, readability and maintainability.
""",

                    "working": """
Functions can use positional arguments, keyword arguments
and default parameters.

The return statement sends a result back to the caller.

Python also supports variable-length arguments using *args
and **kwargs.
""",

                    "example": """
def calculate_total(a, b=10):
    return a + b

result = calculate_total(20)

print(result)

Output:
30
""",

                    "application": """
Functions are used in:
• Backend development.
• API implementation.
• Data analysis.
• Software testing.
• Mathematical calculations.
• Machine learning pipelines.
""",

                    "takeaways": [
                        "Functions support code reusability.",
                        "Default parameters provide fallback values.",
                        "Return sends results to the caller.",
                        "Functions make programs modular."
                    ]
                },

                "Advanced": {

                    "definition": """
Advanced Python functions support functional programming
concepts, recursion, decorators and higher-order functions.

These concepts allow flexible and reusable program designs.
""",

                    "working": """
A recursive function calls itself to solve a smaller version
of a problem.

A lambda function creates a small anonymous function.

A decorator modifies or extends another function's behaviour
without changing its original implementation.

Higher-order functions accept functions as arguments
or return functions as results.
""",

                    "example": """
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)

print(factorial(5))

Output:
120
""",

                    "application": """
Advanced functions are used in:
• Web frameworks.
• Function decorators for logging.
• Recursive algorithms.
• Data transformation.
• Functional programming.
• Reusable software libraries.
""",

                    "takeaways": [
                        "Recursion requires a base condition.",
                        "Lambda functions are anonymous functions.",
                        "Decorators extend function behaviour.",
                        "Recursive calls use the call stack.",
                        "Higher-order functions improve flexibility."
                    ]
                }
            }
        },

        "DBMS": {

            "Keys": {

                "Basic": {

                    "definition": """
A key is an attribute or a group of attributes used to
identify records in a database table.

Keys help us distinguish one record from another.
""",

                    "working": """
A primary key uniquely identifies every row in a table.

A foreign key connects one table with another table
by referring to its primary key.
""",

                    "example": """
STUDENT TABLE

Register_No | Name
101         | Rahul
102         | Priya
103         | Aman

Register_No is the Primary Key.
""",

                    "application": """
Keys are useful for:
• Identifying students.
• Connecting related tables.
• Preventing duplicate records.
• Maintaining database relationships.
""",

                    "takeaways": [
                        "Primary keys uniquely identify records.",
                        "Foreign keys connect tables.",
                        "A primary key cannot contain duplicate values.",
                        "Keys maintain data consistency."
                    ]
                },

                "Intermediate": {

                    "definition": """
Database keys are used to enforce entity integrity
and establish relationships between tables.

Important types include primary, candidate, alternate,
foreign and composite keys.
""",

                    "working": """
A candidate key is a minimal set of attributes
that uniquely identifies a record.

One candidate key is selected as the primary key.

Other candidate keys become alternate keys.

A composite key uses multiple attributes together
to uniquely identify a row.
""",

                    "example": """
ENROLLMENT TABLE

Student_ID | Course_ID | Grade
101        | CS101     | A
101        | CS102     | B
102        | CS101     | A

(Student_ID, Course_ID) can form a composite key.
""",

                    "application": """
Keys are essential in:
• Student management systems.
• Banking databases.
• E-commerce platforms.
• Employee management.
• Course registration systems.
""",

                    "takeaways": [
                        "Candidate keys are minimal superkeys.",
                        "Alternate keys are unused candidate keys.",
                        "Composite keys contain multiple attributes.",
                        "Foreign keys enforce relationships."
                    ]
                },

                "Advanced": {

                    "definition": """
Keys are fundamental to relational database theory.
They are closely connected with functional dependencies,
superkeys and relational integrity constraints.
""",

                    "working": """
A superkey is any set of attributes that uniquely
identifies a tuple.

A candidate key is a minimal superkey.

For a functional dependency X → Y, X determines Y.

A primary key is selected from the candidate keys
and is used to enforce entity integrity.
""",

                    "example": """
Consider:

STUDENT(Register_No, Name, Department)

Functional dependency:

Register_No → Name, Department

Register_No determines the other attributes.

Therefore, Register_No can be a candidate key
and can be selected as the primary key.
""",

                    "application": """
Advanced key concepts are important in:
• Relational database design.
• Normalisation.
• Query optimisation.
• Referential integrity.
• Preventing inconsistent database records.
""",

                    "takeaways": [
                        "Every candidate key is a superkey.",
                        "Not every superkey is a candidate key.",
                        "Functional dependencies describe attribute relationships.",
                        "Primary keys enforce entity integrity.",
                        "Foreign keys enforce referential integrity."
                    ]
                }
            },

            "Normalization": {

                "Basic": {

                    "definition": """
Normalization is the process of organising database
tables to reduce unnecessary repeated information.

It helps prevent data duplication and inconsistency.
""",

                    "working": """
Normalization divides large and poorly organised
tables into smaller related tables.

The most commonly studied forms are:
1NF – First Normal Form.
2NF – Second Normal Form.
3NF – Third Normal Form.
""",

                    "example": """
Instead of storing multiple phone numbers in one cell,
store each value in a proper row or related table.

This helps make database information more organised.
""",

                    "application": """
Normalization is used in:
• Student databases.
• Banking systems.
• Hospital records.
• Inventory systems.
• Employee databases.
""",

                    "takeaways": [
                        "Normalization reduces redundancy.",
                        "It improves data organisation.",
                        "It reduces update anomalies.",
                        "It uses multiple normal forms."
                    ]
                },

                "Intermediate": {

                    "definition": """
Normalization is a systematic process of decomposing
relations to reduce redundancy and prevent anomalies.
""",

                    "working": """
First Normal Form:
Each attribute contains atomic values.

Second Normal Form:
The relation is in 1NF and has no partial dependency
of non-prime attributes on a candidate key.

Third Normal Form:
The relation is in 2NF and has no transitive dependency
of non-prime attributes on a candidate key.
""",

                    "example": """
STUDENT(Student_ID, Student_Name, Department_ID)

DEPARTMENT(Department_ID, Department_Name)

Department details are stored separately instead of
being repeated for every student.
""",

                    "application": """
Normalization is used in:
• Database schema design.
• Enterprise information systems.
• Transaction management.
• Relational database development.
""",

                    "takeaways": [
                        "1NF requires atomic values.",
                        "2NF removes partial dependencies.",
                        "3NF removes relevant transitive dependencies.",
                        "Good decomposition preserves information."
                    ]
                },

                "Advanced": {

                    "definition": """
Advanced normalization uses functional dependencies,
candidate keys and decomposition principles to construct
well-structured relational schemas.
""",

                    "working": """
Boyce-Codd Normal Form (BCNF) requires every determinant
of a non-trivial functional dependency to be a superkey.

A decomposition should ideally satisfy:
1. Lossless join property.
2. Dependency preservation.

Lossless decomposition ensures that joining decomposed
relations does not introduce spurious tuples.
""",

                    "example": """
Consider:

R(Student, Course, Instructor)

If:

Course → Instructor

but Course is not a superkey, the relation may violate BCNF.

Decomposition can separate course and instructor
information into another relation.
""",

                    "application": """
Advanced normalization is useful in:
• Complex database architecture.
• Large relational systems.
• Reducing update anomalies.
• Designing scalable schemas.
• Maintaining data integrity.
""",

                    "takeaways": [
                        "BCNF is stricter than 3NF.",
                        "Functional dependencies guide decomposition.",
                        "Lossless joins preserve original information.",
                        "Dependency preservation helps maintain constraints.",
                        "Normalization balances integrity and efficiency."
                    ]
                }
            }
        },

        "Artificial Intelligence": {

            "Machine Learning": {

                "Basic": {

                    "definition": """
Machine Learning is a branch of Artificial Intelligence
that allows computers to learn patterns from data.

Instead of writing every rule manually, we train a model
using examples so that it can make predictions.
""",

                    "working": """
The basic process is:

1. Collect data.
2. Prepare and clean data.
3. Train a model.
4. Test the model.
5. Use the model to make predictions.
""",

                    "example": """
Suppose we provide a model with previous student
attendance and examination marks.

The model may learn patterns that help predict
future academic performance.
""",

                    "application": """
Machine Learning is used in:
• Recommendation systems.
• Email spam detection.
• Image recognition.
• Fraud detection.
• Weather prediction.
""",

                    "takeaways": [
                        "Machine Learning is a subset of AI.",
                        "Models learn from data.",
                        "Training helps identify patterns.",
                        "Predictions depend on model quality."
                    ]
                },

                "Intermediate": {

                    "definition": """
Machine Learning uses algorithms to learn relationships
from training data and generalise to unseen examples.
""",

                    "working": """
There are three major learning categories:

Supervised Learning:
Uses labelled data.

Unsupervised Learning:
Finds patterns in unlabelled data.

Reinforcement Learning:
Learns actions using rewards and penalties.
""",

                    "example": """
A supervised learning model can use previous house
prices, area and number of rooms to predict the price
of a new house.

The training data contains input features and known outputs.
""",

                    "application": """
Machine Learning is applied in:
• Customer segmentation.
• Predictive maintenance.
• Medical image analysis.
• Recommendation engines.
• Credit risk analysis.
""",

                    "takeaways": [
                        "Supervised learning uses labelled examples.",
                        "Unsupervised learning finds hidden patterns.",
                        "Reinforcement learning uses rewards.",
                        "Training and testing data should be separated."
                    ]
                },

                "Advanced": {

                    "definition": """
Machine Learning models learn a function from data
by optimising an objective or loss function.

The objective is to generalise well to unseen data,
rather than simply memorising training examples.
""",

                    "working": """
A typical model development pipeline includes:

1. Feature engineering.
2. Model selection.
3. Loss function definition.
4. Parameter optimisation.
5. Hyperparameter tuning.
6. Validation and evaluation.

Overfitting occurs when a model performs well on training
data but poorly on unseen data.

Regularisation and cross-validation help manage this problem.
""",

                    "example": """
For a linear regression model:

y = mx + c

The model estimates m and c using training data.

Mean Squared Error can measure prediction error:

MSE = (1/n) × Σ(y - ŷ)²

The model attempts to minimise this error.
""",

                    "application": """
Advanced Machine Learning is used in:
• Financial forecasting.
• Autonomous systems.
• Natural language processing.
• Computer vision.
• Large-scale recommendation engines.
• Predictive analytics.
""",

                    "takeaways": [
                        "Models optimise objective functions.",
                        "Generalisation is more important than memorisation.",
                        "Overfitting reduces performance on unseen data.",
                        "Regularisation controls model complexity.",
                        "Evaluation metrics depend on the task."
                    ]
                }
            },

            "AI Agents": {

                "Basic": {

                    "definition": """
An AI agent is a system that observes its environment,
receives information and performs actions to achieve a goal.
""",

                    "working": """
An agent generally follows four stages:

1. Receive an input.
2. Understand the current situation.
3. Select an appropriate action.
4. Perform the action.
""",

                    "example": """
A study timetable assistant receives:

• Subject names.
• Difficulty levels.
• Examination dates.
• Available study hours.

It then recommends a suitable timetable.
""",

                    "application": """
AI agents are used in:
• Virtual assistants.
• Navigation systems.
• Smart homes.
• Educational assistants.
• Customer support.
""",

                    "takeaways": [
                        "Agents receive information from an environment.",
                        "They select actions to achieve goals.",
                        "They can operate using rules or learned models.",
                        "An agent's performance depends on its objective."
                    ]
                },

                "Intermediate": {

                    "definition": """
Intelligent agents perceive their environment through
inputs or sensors and act through available actions.

They use an agent function to map percepts to actions.
""",

                    "working": """
An agent may contain:

• Perception module.
• Decision-making module.
• Action module.
• Feedback mechanism.

A rule-based agent selects actions using predefined
conditions, while a learning agent can improve
through experience.
""",

                    "example": """
IF student has an exam soon:
    Increase subject priority.

IF student needs a quiet place:
    Recommend the library.

The agent maps user requirements to suitable actions.
""",

                    "application": """
AI agents are useful in:
• Campus management.
• Personal productivity.
• Automated customer support.
• Study planning.
• Smart resource management.
""",

                    "takeaways": [
                        "Perception provides information.",
                        "Decision-making selects actions.",
                        "Rules can determine agent behaviour.",
                        "Feedback can help evaluate performance.",
                        "Learning agents can improve using experience."
                    ]
                },

                "Advanced": {

                    "definition": """
An intelligent agent can be modelled as a system
that maps percept histories to actions.

Agent design depends on its environment, available actions,
performance measure and internal architecture.
""",

                    "working": """
Common agent architectures include:

1. Simple reflex agents.
2. Model-based reflex agents.
3. Goal-based agents.
4. Utility-based agents.
5. Learning agents.

A rational agent selects actions expected to maximise
its performance measure based on available information.
""",

                    "example": """
A smart study agent can:

1. Observe exam dates and subject difficulty.
2. Maintain a representation of the student's schedule.
3. Set the goal of completing preparation.
4. Evaluate possible timetable allocations.
5. Select the timetable with the best priority balance.
6. Update recommendations when inputs change.
""",

                    "application": """
Advanced agent architectures are useful in:
• Autonomous robotics.
• Intelligent transportation.
• Automated planning.
• Multi-agent systems.
• Resource allocation.
• Adaptive educational platforms.
""",

                    "takeaways": [
                        "Rational agents optimise a performance measure.",
                        "Goal-based agents evaluate possible outcomes.",
                        "Utility-based agents compare preferences.",
                        "Learning agents improve through experience.",
                        "Environment characteristics influence agent design."
                    ]
                }
            }
        }
    }

    # -----------------------------------------------------
    # SUBJECT AND TOPIC SELECTION
    # -----------------------------------------------------

    st.subheader("1. Choose Your Learning Path")

    c1, c2, c3 = st.columns(3)

    with c1:
        subject = st.selectbox(
            "Subject",
            list(tutor_data.keys())
        )

    with c2:
        topic = st.selectbox(
            "Topic",
            list(tutor_data[subject].keys())
        )

    with c3:
        level = st.selectbox(
            "Learning Level",
            ["Basic", "Intermediate", "Advanced"]
        )

    lesson = tutor_data[subject][topic][level]

    st.markdown("---")

    # -----------------------------------------------------
    # GENERATE LESSON
    # -----------------------------------------------------

    if st.button("📖 Start Learning", type="primary"):

        st.session_state.lesson_history.append(
            f"{subject} – {topic} – {level}"
        )

        st.session_state.current_lesson = (
            subject, topic, level
        )

    current_lesson = st.session_state.get(
        "current_lesson", None
    )

    if current_lesson == (subject, topic, level):

        st.success(
            f"Your {level} lesson on {topic} is ready!"
        )

        st.markdown(
            f"## {subject}: {topic}"
        )

        st.markdown(
            f"**Learning level:** {level}"
        )

        with st.container(border=True):

            st.subheader("📘 1. Concept Explanation")

            st.write(lesson["definition"])

        with st.container(border=True):

            st.subheader("⚙️ 2. How It Works")

            st.write(lesson["working"])

        with st.container(border=True):

            st.subheader("💻 3. Practical Example")

            st.code(
                lesson["example"],
                language="python"
            )

        with st.container(border=True):

            st.subheader("🌍 4. Real-World Applications")

            st.write(lesson["application"])

        with st.container(border=True):

            st.subheader("⭐ 5. Key Takeaways")

            for point in lesson["takeaways"]:
                st.markdown(f"- {point}")

        st.markdown("---")

        st.subheader("🧠 Check Your Understanding")

        # Quiz bank

        quiz_bank = {

            "Python": {

                "Loops": {
                    "question": "Which loop is commonly used to iterate over a sequence?",
                    "options": [
                        "if loop",
                        "for loop",
                        "switch loop",
                        "case loop"
                    ],
                    "answer": "for loop",
                    "explanation": "A for loop iterates over an iterable such as a list, string or range."
                },

                "Functions": {
                    "question": "Which keyword defines a function in Python?",
                    "options": [
                        "function",
                        "def",
                        "method",
                        "create"
                    ],
                    "answer": "def",
                    "explanation": "Python uses the def keyword to define a function."
                }
            },

            "DBMS": {

                "Keys": {
                    "question": "Which key uniquely identifies a record?",
                    "options": [
                        "Foreign Key",
                        "Primary Key",
                        "Duplicate Key",
                        "Temporary Key"
                    ],
                    "answer": "Primary Key",
                    "explanation": "A primary key uniquely identifies each record in a relation."
                },

                "Normalization": {
                    "question": "Which normal form requires atomic attribute values?",
                    "options": [
                        "1NF",
                        "2NF",
                        "3NF",
                        "BCNF"
                    ],
                    "answer": "1NF",
                    "explanation": "First Normal Form requires atomic values and no repeating groups."
                }
            },

            "Artificial Intelligence": {

                "Machine Learning": {
                    "question": "Which learning method uses labelled data?",
                    "options": [
                        "Unsupervised Learning",
                        "Supervised Learning",
                        "Random Learning",
                        "Manual Learning"
                    ],
                    "answer": "Supervised Learning",
                    "explanation": "Supervised learning trains models using labelled input-output examples."
                },

                "AI Agents": {
                    "question": "What does an AI agent do?",
                    "options": [
                        "Only stores data",
                        "Observes and acts to achieve goals",
                        "Only displays images",
                        "Only performs calculations"
                    ],
                    "answer": "Observes and acts to achieve goals",
                    "explanation": "An AI agent perceives its environment and performs actions to achieve a goal."
                }
            }
        }

        question = quiz_bank[subject][topic]

        st.markdown("### Question")

        st.write(question["question"])

        answer = st.radio(
            "Select your answer",
            question["options"],
            key=f"answer_{subject}_{topic}"
        )

        if st.button("Submit My Answer"):

            correct = answer == question["answer"]

            st.session_state.quiz_score[
                f"{subject}_{topic}"
            ] = int(correct)

            st.session_state.quiz_attempts[
                f"{subject}_{topic}"
            ] = True

        quiz_key = f"{subject}_{topic}"

        if st.session_state.quiz_attempts.get(quiz_key):

            if st.session_state.quiz_score.get(quiz_key) == 1:

                st.success("🎉 Correct answer! Excellent work.")

                st.metric("Your Score", "1 / 1")

            else:

                st.error("Not quite right. Let's understand it.")

                st.metric("Your Score", "0 / 1")

            st.info(
                "**Explanation:** " + question["explanation"]
            )

    else:

        st.info(
            "Select a subject, topic and learning level, "
            "then click Start Learning to view your lesson."
        )

    st.markdown("---")

    st.subheader("📚 Your Learning Activity")

    if st.session_state.lesson_history:

        for item in st.session_state.lesson_history[-5:]:
            st.write("📖 " + item)

    else:

        st.caption("Your completed lessons will appear here.")


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "VIT SmartStudy AI | BACSE205 – Fundamentals of AI and ML Lab "
    "| Winter Semester 2026-27"
)
