import streamlit as st

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="BMSCE SGPA Calculator",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------
# CUSTOM CSS
# -------------------------------
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
.title {
    text-align:center;
    color:#003366;
    font-size:42px;
    font-weight:bold;
}
.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
}
.card{
    padding:20px;
    border-radius:15px;
    background:white;
    box-shadow:0px 2px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# HEADER
# -------------------------------
st.markdown(
    "<div class='title'>🎓 BMSCE 1st Year SGPA Calculator</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>SEE Calculator + SGPA Predictor</div>",
    unsafe_allow_html=True
)

st.divider()

# -------------------------------
# FUNCTIONS
# -------------------------------
def get_grade(total):
    if total >= 90:
        return 10
    elif total >= 80:
        return 9
    elif total >= 70:
        return 8
    elif total >= 60:
        return 7
    elif total >= 50:
        return 6
    elif total >= 40:
        return 5
    else:
        return 0


# -------------------------------
# CYCLE SELECTION
# -------------------------------
cycle = st.selectbox(
    "Select Cycle",
    ["P", "C"]
)

# -------------------------------
# SUBJECT CONFIGURATION
# -------------------------------
if cycle == "P":

    subjects = {
        "MSC": 4,
        "PHY": 4,
        "PSC": 4,
        "ELECTIVE": 3,
        "CAED": 3,
        "AEC": 1,
        "KANNADA": 1
    }

    lab_subjects = ["PHY", "PSC"]

    ncmc_subject = "IDT"

else:

    subjects = {
        "MSC": 4,
        "CHEM": 4,
        "PLC": 4,
        "ELECTIVE": 3,
        "AI": 3,
        "IDEA LAB": 1,
        "COMMUNICATION": 1
    }

    lab_subjects = ["CHEM", "PLC"]

    ncmc_subject = "ICE"

# -------------------------------
# MODE
# -------------------------------
mode = st.radio(
    "Choose Mode",
    ["SEE Completed", "SEE Prediction"]
)

st.divider()

st.subheader("📚 Subject Details")

subject_data = {}

# -------------------------------
# INPUTS
# -------------------------------
for subject in subjects:

    with st.expander(subject, expanded=False):

        # IDEA LAB
        if subject == "IDEA LAB":

            internal = st.number_input(
                f"{subject} Internal (/50)",
                0.0, 50.0, 0.0,
                key=f"{subject}_internal"
            )

            subject_data[subject] = {
                "internal": round(internal)
            }

        # COMMUNICATION
        elif subject == "COMMUNICATION":

            cie1 = st.number_input(
                f"{subject} CIE 1 (/25)",
                0.0, 25.0, 0.0,
                key=f"{subject}_cie1"
            )

            cie2 = st.number_input(
                f"{subject} CIE 2 (/25)",
                0.0, 25.0, 0.0,
                key=f"{subject}_cie2"
            )

            internal = cie1 + cie2

            st.success(f"Internal = {round(internal)}/50")

            subject_data[subject] = {
                "internal": round(internal)
            }

        else:

            cie1 = st.number_input(
                f"{subject} CIE1 (/40)",
                0.0, 40.0, 0.0,
                key=f"{subject}_cie1"
            )

            cie2 = st.number_input(
                f"{subject} CIE2 (/40)",
                0.0, 40.0, 0.0,
                key=f"{subject}_cie2"
            )

            cie3 = st.number_input(
                f"{subject} CIE3 (/40)",
                0.0, 40.0, 0.0,
                key=f"{subject}_cie3"
            )

            best_two = sum(
                sorted([cie1, cie2, cie3], reverse=True)[:2]
            )

            if subject in lab_subjects:

                lab = st.number_input(
                    f"{subject} Lab (/25)",
                    0.0, 25.0, 0.0,
                    key=f"{subject}_lab"
                )

                aat = st.number_input(
                    f"{subject} AAT (/5)",
                    0.0, 5.0, 0.0,
                    key=f"{subject}_aat"
                )

                internal = (best_two / 4) + lab + aat

            else:

                aat = st.number_input(
                    f"{subject} AAT (/10)",
                    0.0, 10.0, 0.0,
                    key=f"{subject}_aat"
                )

                internal = (best_two / 2) + aat

            st.success(f"Internal = {round(internal)}/50")

            subject_data[subject] = {
                "internal": round(internal)
            }

st.divider()
# -------------------------------
# NCMC STATUS
# -------------------------------
ncmc_status = st.selectbox(
    f"{ncmc_subject} Status",
    ["Pass", "Fail"]
)

# -------------------------------
# CALCULATE BUTTON
# -------------------------------
if st.button("🚀 Calculate SGPA", use_container_width=True):

    total_credit_points = 0
    failed_subjects = []

    prediction_points_avg = 0
    prediction_points_good = 0
    prediction_points_excellent = 0

    st.divider()

    # ===========================
    # SEE COMPLETED MODE
    # ===========================
    if mode == "SEE Completed":

        st.subheader("📊 Results")

        for subject, credit in subjects.items():

            internal = subject_data[subject]["internal"]

            if internal < 20:
                failed_subjects.append(subject)
                st.error(f"{subject} : Not Eligible For SEE")
                continue

            see100 = st.number_input(
                f"{subject} SEE Marks (/100)",
                0.0,
                100.0,
                0.0,
                key=f"{subject}_see"
            )

            see50 = see100 / 2

            if see50 < 20:
                failed_subjects.append(subject)
                st.error(f"{subject} : Failed In SEE")
                continue

            total = round(internal + see50)

            grade = get_grade(total)

            if grade == 0:
                failed_subjects.append(subject)
                continue

            credit_points = grade * credit

            total_credit_points += credit_points

            st.success(
                f"{subject} | Internal: {internal} | "
                f"Total: {total} | Grade: {grade}"
            )

        sgpa = total_credit_points / 20

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Credit Points",
                total_credit_points
            )

        with col2:
            st.metric(
                "SGPA",
                round(sgpa, 2)
            )

        if failed_subjects:

            st.error("❌ Failed Subjects")

            for sub in failed_subjects:
                st.write("•", sub)

        else:
            st.success("✅ All Subjects Passed")

    # ===========================
    # PREDICTION MODE
    # ===========================
    else:

        st.subheader("🎯 SEE Targets")

        for subject, credit in subjects.items():

            internal = subject_data[subject]["internal"]

            if internal < 20:
                failed_subjects.append(subject)
                continue

            pass_marks = max(20, 40 - internal)

            grade8 = 70 - internal
            grade9 = 80 - internal
            grade10 = 90 - internal

            st.info(f"📘 {subject}")

            st.write(
                f"Pass Marks Needed : {round(pass_marks*2,1)} /100"
            )

            if grade8 <= 50:
                st.write(
                    f"Grade 8 Target : {round(grade8*2,1)} /100"
                )

            if grade9 <= 50:
                st.write(
                    f"Grade 9 Target : {round(grade9*2,1)} /100"
                )

            if grade10 <= 50:
                st.write(
                    f"Grade 10 Target : {round(grade10*2,1)} /100"
                )

            avg_total = internal + 30
            good_total = internal + 40
            excellent_total = internal + 45

            prediction_points_avg += (
                get_grade(avg_total) * credit
            )

            prediction_points_good += (
                get_grade(good_total) * credit
            )

            prediction_points_excellent += (
                get_grade(excellent_total) * credit
            )

        st.divider()

        sgpa_avg = prediction_points_avg / 20
        sgpa_good = prediction_points_good / 20
        sgpa_excellent = prediction_points_excellent / 20

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Average Performance",
                round(sgpa_avg, 2)
            )

        with col2:
            st.metric(
                "Good Performance",
                round(sgpa_good, 2)
            )

        with col3:
            st.metric(
                "Excellent Performance",
                round(sgpa_excellent, 2)
            )

    # ===========================
    # NCMC CHECK
    # ===========================
    if ncmc_status == "Fail":
        st.warning(
            f"⚠ {ncmc_subject} Not Cleared"
        )

    st.divider()
    st.success(
        "🎓 Thank You For Using BMSCE SGPA Calculator"
    )