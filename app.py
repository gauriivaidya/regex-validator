import streamlit as st
import re

# ---------------------------------
# CONFIG
# ---------------------------------
st.set_page_config(
    page_title="Regex Label Validator",
    layout="centered"
)

st.title("Regex-based Label Prediction Validator")

st.markdown(
    """
This app applies a regex rule to input text and validates
the predicted label internally against a fixed ground truth.
"""
)

# ---------------------------------
# FIXED GROUND TRUTH (HIDDEN)
# Minimal change nephropathy – histologically proven
# ---------------------------------
GROUND_TRUTH_CODE = 1100

# ---------------------------------
# LABEL OPTIONS (CODE + DESCRIPTION)
# ---------------------------------
LABEL_OPTIONS = [
    "1042 - Congenital nephrotic syndrome (CNS) - Finnish type - histologically proven",
    "1057 - Congenital nephrotic syndrome (CNS) - diffuse mesangial sclerosis",
    "1061 - Congenital nephrotic syndrome (CNS) - focal segmental glomerulosclerosis (FSGS)",
    "1100 - Minimal change nephropathy - histologically proven",
    "1128 - IgA nephropathy - histologically proven",
    "1144 - Familial IgA nephropathy - histologically proven",
    "1163 - IgA nephropathy secondary to liver cirrhosis - histologically proven",
    "1171 - IgM - associated nephropathy",
    "1185 - Membranous nephropathy - idiopathic",
    "1192 - Membranous nephropathy - malignancy associated",
    "1205 - Membranous nephropathy - drug induced",
    "1214 - Membranous nephropathy - infection associated",
    "1222 - Mesangiocapillary glomerulonephritis type 1",
    "1233 - Mesangiocapillary glomerulonephritis type 2 (dense deposit disease)",
    "1246 - Mesangiocapillary glomerulonephritis type 3",
    "1251 - Idiopathic rapidly progressive (crescentic) glomerulonephritis",
    "1267 - Primary focal segmental glomerulosclerosis (FSGS)",
    "1280 - Familial focal segmental glomerulosclerosis (FSGS) - autosomal recessive",
    "1308 - Familial focal segmental glomerulosclerosis (FSGS) - autosomal dominant",
    "1320 - Focal segmental glomerulosclerosis (FSGS) secondary to obesity",
    "3754 - Focal segmental glomerulosclerosis (FSGS) secondary to HIV",
    "3765 - Focal segmental glomerulosclerosis (FSGS) secondary to lithium",
    "3777 - Focal segmental glomerulosclerosis (FSGS) secondary to sickle cell",
    "1331 - Diffuse endocapillary glomerulonephritis",
    "1349 - Mesangial proliferative glomerulonephritis",
    "1354 - Focal and segmental proliferative glomerulonephritis",
    "1365 - Glomerulonephritis - secondary to systemic disease",
    "1377 - Glomerulonephritis - histologically indeterminate",
    "1383 - Systemic vasculitis - ANCA negative - histologically proven",
    "3852 - Systemic vasculitis - ANCA positive - histologically proven",
    "1417 - Granulomatosis with polyangiitis - histologically proven",
    "1429 - Microscopic polyangiitis - histologically proven",
    "1440 - Churg-Strauss syndrome - histologically proven",
    "1472 - Anti-GBM disease / Goodpasture's syndrome - histologically proven",
    "1493 - Systemic lupus erythematosus / nephritis - histologically proven",
    "1515 - Henoch-Schönlein purpura / nephritis - histologically proven",
    "1536 - Renal scleroderma / systemic sclerosis - histologically proven",
    "1558 - Essential mixed cryoglobulinaemia - histologically proven",
    "1570 - Cryoglobulinaemia secondary to hepatitis C - histologically proven",
    "1591 - Cryoglobulinaemia secondary to systemic disease - histologically proven"
]

# ---------------------------------
# USER INPUTS
# ---------------------------------
text_input = st.text_area(
    "Input Text",
    placeholder="Enter biopsy or clinical text here",
    height=150
)

regex_pattern = st.text_input(
    "Regex Pattern",
    placeholder=r"e.g. \bminimal change\b"
)

selected_label = st.selectbox(
    "Predicted Label (assigned if regex matches)",
    LABEL_OPTIONS
)

# ---------------------------------
# PREDICTION LOGIC
# ---------------------------------
if st.button("Run Prediction"):

    if not text_input or not regex_pattern:
        st.warning("Please provide both input text and regex pattern.")

    else:
        try:
            match_found = re.search(
                regex_pattern,
                text_input,
                re.IGNORECASE
            )

            if match_found:
                predicted_code = int(selected_label.split(" - ")[0])
                st.write("Regex matched the text.")
            else:
                predicted_code = None
                st.write("Regex did not match the text.")

            # ---------------------------------
            # VALIDATION (GROUND TRUTH HIDDEN)
            # ---------------------------------
            st.subheader("Validation Result")

            if predicted_code == GROUND_TRUTH_CODE:
                st.success("Prediction is correct.")
            else:
                st.error("Prediction is incorrect.")

        except re.error as e:
            st.error(f"Invalid regex pattern: {e}")
