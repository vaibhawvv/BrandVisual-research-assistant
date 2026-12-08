import streamlit as st
from datetime import datetime

st.set_page_config(page_title="BrandVisual", page_icon="◆", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
:root {
  --ink: #17191a;
  --paper: #f5f3ee;
  --yellow: #ffcd38;
  --blue: #5b67f1;
  --orange: #f36d45;
  --line: #d8d5ce;
}
html, body, [data-testid="stAppViewContainer"] { background: var(--paper); color: var(--ink); }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"] { right: 1rem; }
.block-container { max-width: 1180px; padding-top: 1.25rem; }
.nav { display:flex; align-items:center; justify-content:space-between; border-bottom:1.5px solid var(--ink); padding-bottom:14px; margin-bottom:34px; }
.logo { font-weight:900; font-size:22px; letter-spacing:-1px; }
.logo-dot { color:var(--orange); }
.nav-right { display:flex; gap:24px; font-size:13px; font-weight:700; }
.hero { display:grid; grid-template-columns:1.15fr .85fr; gap:56px; align-items:center; margin-bottom:48px; }
.eyebrow { font-size:12px; font-weight:900; letter-spacing:2px; text-transform:uppercase; }
h1 { font-size:64px !important; line-height:.96 !important; letter-spacing:-4px; margin:14px 0 20px !important; }
.hero-copy { max-width:530px; font-size:17px; line-height:1.65; color:#55534e; }
.preview { height:390px; background:#27292b; border:1.5px solid var(--ink); border-radius:3px; position:relative; overflow:hidden; box-shadow:10px 10px 0 var(--yellow); }
.preview-window { position:absolute; inset:18px; border:1px solid #c9c8c3; background:#f7f6f1; }
.preview-top { height:42px; border-bottom:1px solid #cac8c1; display:flex; align-items:center; gap:6px; padding:0 12px; }
.preview-top i { width:8px; height:8px; border-radius:50%; background:#aaa; display:block; }
.preview-grid { display:grid; grid-template-columns:38% 62%; height:328px; }
.preview-side { border-right:1px solid #cac8c1; padding:22px 14px; }
.preview-side div { height:8px; background:#ddd; margin-bottom:14px; }
.preview-content { padding:35px 26px; }
.preview-orb { width:90px; height:90px; border-radius:50%; background:var(--blue); margin:8px 0 25px 55%; }
.preview-line { height:10px; background:#242628; margin-bottom:12px; }
.preview-card { width:48%; height:72px; background:var(--orange); float:left; margin-right:4%; }
.preview-card.blue { background:var(--yellow); }
.section-title { font-size:26px; letter-spacing:-1px; margin-bottom:16px; }
.step-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; margin-bottom:44px; }
.step { border:1.5px solid var(--ink); min-height:145px; padding:18px; background:#fffdfa; }
.step-num { display:inline-flex; width:30px; height:30px; align-items:center; justify-content:center; background:var(--ink); color:white; border-radius:50%; font-weight:900; }
.step h3 { margin:14px 0 6px; font-size:17px; }
.step p { font-size:13px; color:#65625c; margin:0; }
.panel { border:1.5px solid var(--ink); background:#fffdfa; padding:26px; }
stTextInput>div>div>input, stTextArea>div>div>textarea { border:1.5px solid #aaa79f !important; border-radius:2px !important; background:white !important; }
stButton>button, stDownloadButton>button { border:1.5px solid var(--ink) !important; border-radius:2px !important; height:46px; font-weight:900; }
stButton>button[kind="primary"] { background:var(--yellow) !important; color:var(--ink) !important; box-shadow:4px 4px 0 var(--ink); }
[data-testid="stMetric"] { background:white; border:1px solid var(--line); padding:12px; }
.result-box { border:1.5px solid var(--ink); background:white; padding:28px; }
footer { visibility:hidden; }
@media(max-width:800px) { .hero { grid-template-columns:1fr; } h1 { font-size:48px !important; } .preview { height:300px; } .step-grid { grid-template-columns:1fr; } }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="nav"><div class="logo">BrandVisual<span class="logo-dot">.</span></div><div class="nav-right"><span>Research</span><span>Brief builder</span></div></div>', unsafe_allow_html=True)

if "brief" not in st.session_state:
    st.session_state.brief = None

if st.session_state.brief is None:
    left, right = st.columns([1.13, .87], gap="large")
    with left:
        st.markdown('<div class="eyebrow">Brand intelligence for designers</div>', unsafe_allow_html=True)
        st.markdown("# Research the brand.<br>Build with purpose.", unsafe_allow_html=True)
        st.markdown('<p class="hero-copy">Turn websites, screenshots, and brand references into a practical visual direction—colors, typography, imagery, layout, and creative ideas for your next graphic.</p>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="preview"><div class="preview-window"><div class="preview-top"><i></i><i></i><i></i></div><div class="preview-grid"><div class="preview-side"><div style="width:65%"></div><div style="width:90%"></div><div style="width:75%"></div><div style="width:82%"></div></div><div class="preview-content"><div class="preview-orb"></div><div class="preview-line" style="width:74%"></div><div class="preview-line" style="width:52%"></div><div class="preview-card"></div><div class="preview-card blue"></div></div></div></div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">How it works</div>', unsafe_allow_html=True)
    st.markdown('<div class="step-grid"><div class="step"><span class="step-num">1</span><h3>Add references</h3><p>Paste a website or upload screenshots and brand guidelines.</p></div><div class="step"><span class="step-num">2</span><h3>Define the project</h3><p>Set the format, goal, audience, and required message.</p></div><div class="step"><span class="step-num">3</span><h3>Get the brief</h3><p>Receive an editable visual research report and concept direction.</p></div></div>', unsafe_allow_html=True)

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        website = st.text_input("Website URL", placeholder="https://example.com")
        social = st.text_input("Instagram or social URL", placeholder="https://instagram.com/brand")
        references = st.text_area("Brand guide or notes", placeholder="Paste any known brand details here…", height=115)
    with c2:
        project = st.selectbox("Design type", ["Instagram post", "Instagram story", "LinkedIn post", "Poster", "Banner", "Presentation", "Other"])
        size = st.text_input("Format / size", placeholder="1080 × 1080 px")
        goal = st.selectbox("Project goal", ["Promote", "Announce", "Educate", "Celebrate", "Engage", "Launch", "Other"])
        message = st.text_area("Required message / CTA", placeholder="Headline, offer, call to action…", height=115)
    uploaded = st.file_uploader("Upload screenshots or brand assets", type=["png", "jpg", "jpeg", "webp", "pdf"], accept_multiple_files=True)

    audience = st.text_input("Target audience", placeholder="Who is this design for?")
    generate = st.button("Generate brand brief", type="primary", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if generate:
        if not website and not social and not uploaded and not references:
            st.warning("Add at least one website, social link, reference, or image.")
        else:
            st.session_state.brief = {
                "website": website or "Not provided",
                "social": social or "Not provided",
                "references": references or "No additional notes",
                "project": project,
                "size": size or "Not specified",
                "goal": goal,
                "message": message or "Not specified",
                "audience": audience or "Not specified",
                "files": len(uploaded) if uploaded else 0,
            }
            st.rerun()
else:
    data = st.session_state.brief

    top1, top2 = st.columns([.75, .25])
    with top1:
        st.markdown("## Brand research brief")
        st.caption(f"Generated {datetime.now().strftime('%d %B %Y · %H:%M')}  ·  Template mode")
    with top2:
        if st.button("Start new brief", use_container_width=True):
            st.session_state.brief = None
            st.rerun()

    st.info("This demo creates an editable framework. Connect an AI/provider API and public web reader to add live brand analysis.")

    brief_text = f"""# BRAND VISUAL RESEARCH BRIEF

## Project
- **Type:** {data['project']}
- **Format:** {data['size']}
- **Goal:** {data['goal']}
- **Audience:** {data['audience']}
- **Required message:** {data['message']}

## Sources
- **Website:** {data['website']}
- **Social:** {data['social']}
- **Additional references:** {data['references']}
- **Uploaded files:** {data['files']}

## A. Brand snapshot
- What the brand does: [Confirm from the website]
- Apparent positioning: [Describe the market position]
- Brand personality: [Professional / friendly / bold / calm / playful]
- Target audience: {data['audience']}

## B. Visual identity
- **Primary and supporting colors:** [Identify colors and confirm HEX values]
- **Typography:** [Identify style and exact fonts only if verified]
- **Logo usage:** [Describe size, placement, clear space, and treatment]
- **Photography:** [Describe subjects, lighting, crop, and editing]
- **Graphic elements:** [Shapes, patterns, icons, illustrations, textures]
- **Layout habits:** [Grid, alignment, spacing, borders, negative space]

## C. Communication style
- **Tone of voice:** [Describe tone]
- **Vocabulary:** [List repeated wording or phrases]
- **Headlines and captions:** [Note patterns]
- **Calls to action:** [Describe CTA phrasing and placement]

## D. Recurring design patterns
- [Observe repeated features across reviewed sources]
- [Note differences between website and social presence]

## E. Practical designer guide
### Preserve
- [List the non-negotiables]

### Flexible
- [List elements that can evolve]

### Avoid
- [List unreliable or inconsistent elements]

### Accessibility
- Use readable type sizes and strong text/background contrast.
- Do not rely on color alone to communicate meaning.
- Provide clear space and test the result at real display size.

## F. Design direction
- **Main idea:** [Create one original concept]
- **Headline:** [Write a concise headline]
- **Supporting copy:** [Write supportive copy]
- **Visual hierarchy:** [Explain title, image, offer, and CTA hierarchy]
- **Color direction:** [Choose and justify brand-aligned colors]
- **Typography direction:** [Choose an on-brand hierarchy]
- **Image or graphic direction:** [Describe the art direction]
- **CTA placement:** [State position and prominence]
- **Why it fits:** [Explain the connection to observed brand traits]

## Assumptions to confirm
- Exact brand colors and HEX values
- Official font names and weights
- Logo usage rules
- Photography and illustration permissions
- Claimed product, audience, or offer details
"""

    c1, c2 = st.columns([.65, .35], gap="large")
    with c1:
        edited = st.text_area("Editable brief", value=brief_text, height=650, label_visibility="collapsed")
    with c2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("### Quick project notes")
        st.markdown(f"**Format**  \n{data['size']}")
        st.markdown(f"**Goal**  \n{data['goal']}")
        st.markdown(f"**Platform**  \n{data['project']}")
        st.markdown("### Status")
        st.caption("Framework generated")
        st.progress(1.0)
        st.markdown('</div>', unsafe_allow_html=True)

    st.download_button("Download Markdown", data=edited, file_name="brand_visual_brief.md", mime="text/markdown", use_container_width=True)
