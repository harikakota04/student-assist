import streamlit as st
import requests

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Teaching Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #EEF2FF 0%, #FFFFFF 50%, #F5F3FF 100%); }
    #MainMenu, footer, header { visibility: hidden; }

    .card {
        background: white;
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 1px 8px rgba(0,0,0,0.07);
        border: 1px solid #E5E7EB;
        margin-bottom: 16px;
    }
    .section-title {
        font-size: 17px;
        font-weight: 700;
        color: #1F2937;
        margin-bottom: 14px;
    }
    .badge {
        display: inline-block;
        padding: 4px 14px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 600;
        margin: 3px;
    }
    .badge-blue   { background:#DBEAFE; color:#1D4ED8; border:1px solid #BFDBFE; }
    .badge-purple { background:#EDE9FE; color:#6D28D9; border:1px solid #DDD6FE; }
    .badge-green  { background:#D1FAE5; color:#065F46; border:1px solid #A7F3D0; }
    .badge-yellow { background:#FEF3C7; color:#92400E; border:1px solid #FDE68A; }
    .badge-red    { background:#FEE2E2; color:#991B1B; border:1px solid #FECACA; }

    .explanation-box {
        background: linear-gradient(135deg, #EFF6FF, #F5F3FF);
        border-left: 4px solid #4F46E5;
        border-radius: 0 12px 12px 0;
        padding: 16px 20px;
        margin: 10px 0 16px 0;
        font-size: 14px;
        color: #1E3A8A;
        line-height: 1.7;
    }

    /* Intent-specific explanation box colors */
    .topic-box-explanation {
        background: #F0F9FF;
        border-left: 4px solid #0284C7;
        border-radius: 0 12px 12px 0;
        padding: 18px 20px;
        margin: 10px 0 16px 0;
        font-size: 14px;
        color: #0C4A6E;
        line-height: 1.8;
    }
    .topic-box-example {
        background: #F0FDF4;
        border-left: 4px solid #16A34A;
        border-radius: 0 12px 12px 0;
        padding: 18px 20px;
        margin: 10px 0 16px 0;
        font-size: 14px;
        color: #14532D;
        line-height: 1.8;
    }
    .topic-box-doubt {
        background: #FFF7ED;
        border-left: 4px solid #EA580C;
        border-radius: 0 12px 12px 0;
        padding: 18px 20px;
        margin: 10px 0 16px 0;
        font-size: 14px;
        color: #7C2D12;
        line-height: 1.8;
    }
    .topic-box-revision {
        background: #FAF5FF;
        border-left: 4px solid #9333EA;
        border-radius: 0 12px 12px 0;
        padding: 18px 20px;
        margin: 10px 0 16px 0;
        font-size: 14px;
        color: #581C87;
        line-height: 1.8;
    }

    .tip-box {
        background: #FFFBEB;
        border: 1px solid #FDE68A;
        border-radius: 12px;
        padding: 14px 18px;
        margin: 12px 0;
        font-size: 14px;
        color: #92400E;
        line-height: 1.6;
    }
    .step-item {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        margin-bottom: 10px;
        padding: 12px 14px;
        background: #F9FAFB;
        border-radius: 10px;
        border: 1px solid #E5E7EB;
    }
    .step-num {
        background: #4F46E5;
        color: white;
        border-radius: 50%;
        min-width: 28px;
        height: 28px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 13px;
        font-weight: bold;
        flex-shrink: 0;
    }
    .video-card {
        background: white;
        border: 1px solid #E5E7EB;
        border-radius: 14px;
        overflow: hidden;
        margin-bottom: 12px;
        transition: box-shadow 0.2s;
    }
    .video-card:hover { box-shadow: 0 4px 16px rgba(79,70,229,0.12); border-color: #C7D2FE; }
    .video-thumb {
        width: 100%;
        height: 160px;
        object-fit: cover;
        background: #F3F4F6;
    }
    .video-info { padding: 12px 14px; }
    .video-title {
        font-weight: 700;
        font-size: 13px;
        color: #1F2937;
        margin-bottom: 6px;
        line-height: 1.4;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
    }
    .video-desc {
        font-size: 11px;
        color: #6B7280;
        margin-bottom: 10px;
        line-height: 1.4;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
    }
    .tag {
        display: inline-block;
        background: #F3F4F6;
        color: #374151;
        border-radius: 6px;
        padding: 3px 10px;
        font-size: 12px;
        margin: 2px;
        border: 1px solid #E5E7EB;
    }
    .prereq-tag {
        display: inline-block;
        background: #FEF2F2;
        color: #B91C1C;
        border-radius: 8px;
        padding: 4px 12px;
        font-size: 12px;
        margin: 3px;
        border: 1px solid #FECACA;
    }
    .next-tag {
        display: inline-block;
        background: #F0FDF4;
        color: #166534;
        border-radius: 8px;
        padding: 4px 12px;
        font-size: 12px;
        margin: 3px;
        border: 1px solid #BBF7D0;
    }
    .conf-track {
        background: #E5E7EB;
        border-radius: 6px;
        height: 8px;
        overflow: hidden;
        margin-top: 6px;
    }
    .app-header {
        background: white;
        border-radius: 16px;
        padding: 20px 28px;
        box-shadow: 0 1px 6px rgba(0,0,0,0.06);
        border: 1px solid #E5E7EB;
        margin-bottom: 24px;
    }
    .yt-watch-btn {
        display: inline-block;
        background: #FF0000;
        color: white !important;
        font-size: 12px;
        font-weight: 600;
        padding: 6px 14px;
        border-radius: 8px;
        text-decoration: none !important;
    }
    .yt-watch-btn:hover { background: #CC0000; }
    .intent-label {
        display: inline-block;
        font-size: 11px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        padding: 3px 10px;
        border-radius: 6px;
        margin-bottom: 10px;
    }
    .intent-explanation { background:#DBEAFE; color:#1D4ED8; }
    .intent-example     { background:#D1FAE5; color:#065F46; }
    .intent-doubt       { background:#FFEDD5; color:#9A3412; }
    .intent-revision    { background:#EDE9FE; color:#6D28D9; }
</style>
""", unsafe_allow_html=True)

API_BASE = "http://localhost:8000/api"

SAMPLE_QUERIES = [
    "I don't understand backpropagation.",
    "Explain World War 1 for a beginner.",
    "Give me an example of how transformers work.",
    "What's the difference between L1 and L2 regularization?",
    "Explain photosynthesis simply.",
    "Revise key points of gradient descent for my exam.",
]

DIFFICULTY_BADGE = {
    "Beginner":     ("badge-green",  "🟢 Beginner"),
    "Intermediate": ("badge-yellow", "🟡 Intermediate"),
    "Advanced":     ("badge-red",    "🔴 Advanced"),
}

INTENT_EMOJI = {
    "Explanation":         "💡",
    "Example":             "🔍",
    "Doubt Clarification": "❓",
    "Revision":            "📖",
}

# Maps intent → (box CSS class, label CSS class, label text, section title prefix)
INTENT_UI = {
    "Explanation": (
        "topic-box-explanation",
        "intent-explanation",
        "💡 Explanation",
        "💡 Explanation:",
    ),
    "Example": (
        "topic-box-example",
        "intent-example",
        "🔍 Example",
        "🔍 Example:",
    ),
    "Doubt Clarification": (
        "topic-box-doubt",
        "intent-doubt",
        "❓ Doubt Clarification",
        "❓ Clarification:",
    ),
    "Revision": (
        "topic-box-revision",
        "intent-revision",
        "📖 Revision",
        "📖 Revision Summary:",
    ),
}


def get_youtube_thumbnail(url: str) -> str:
    if "watch?v=" in url:
        video_id = url.split("watch?v=")[-1].split("&")[0]
        return f"https://img.youtube.com/vi/{video_id}/mqdefault.jpg"
    return ""


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🤖 AI Teaching Assistant")
    st.markdown("*Powered by MiniLM + Groq + YouTube*")
    st.markdown("---")
    st.markdown("### ⚙️ Settings")
    api_url = st.text_input("Backend API URL", value=API_BASE)
    st.markdown("---")
    st.markdown("### 🧠 How It Works")
    st.markdown("""
1. **MiniLM** converts your query to embeddings
2. **Pattern matching** detects intent & difficulty
3. **Groq LLaMA** generates intent-aware explanation & path
4. **YouTube API** fetches real video resources
5. Everything is **personalized** to your level
    """)
    st.markdown("---")
    st.markdown("### 🎯 Intent Types")
    for intent, emoji in [
        ("Explanation",         "💡"),
        ("Example",             "🔍"),
        ("Doubt Clarification", "❓"),
        ("Revision",            "📖"),
    ]:
        st.markdown(f"{emoji} **{intent}**")
    st.markdown("---")
    st.caption("ThinkPlus AI/ML Engineer Assignment")


# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="app-header">
  <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;">
    <div>
      <div style="font-size:24px;font-weight:800;color:#1F2937;">🤖 AI Teaching Assistant</div>
      <div style="font-size:13px;color:#6B7280;margin-top:4px;">
        Ask anything — get a smart explanation + real YouTube resources + personalized learning path
      </div>
    </div>
    <div>
      <span class="badge badge-blue">NLP</span>
      <span class="badge badge-purple">Groq LLM</span>
      <span class="badge badge-red">🎬 YouTube</span>
      <span class="badge badge-green">Adaptive</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# ─── Input ────────────────────────────────────────────────────────────────────
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">💬 Ask Your Question</div>', unsafe_allow_html=True)

st.markdown("**Try a sample:**")
cols = st.columns(3)
for i, q in enumerate(SAMPLE_QUERIES):
    label = q[:42] + ("…" if len(q) > 42 else "")
    if cols[i % 3].button(label, key=f"s_{i}", use_container_width=True):
        st.session_state["query_input"] = q

st.markdown("<br>", unsafe_allow_html=True)

query = st.text_area(
    "Your question:",
    value=st.session_state.get("query_input", ""),
    placeholder="Ask anything — backpropagation, World War 1, photosynthesis, Python loops...",
    height=90,
    key="query_input",
)

prev_topics = st.text_input(
    "Previously studied topics (optional, comma-separated):",
    placeholder="e.g. Neural Networks, History, Python",
)

analyze_btn = st.button("🚀 Get Answer & Learning Path", type="primary", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)


# ─── API Call ─────────────────────────────────────────────────────────────────
if analyze_btn and query.strip():
    payload = {
        "query": query.strip(),
        "student_id": "streamlit_user",
        "previous_topics": [t.strip() for t in prev_topics.split(",") if t.strip()] if prev_topics else [],
    }
    with st.spinner("🧠 Generating explanation and fetching YouTube resources..."):
        try:
            resp = requests.post(f"{api_url}/full-analysis", json=payload, timeout=40)
            resp.raise_for_status()
            st.session_state["result"] = resp.json()
            st.session_state["error"] = None
        except requests.exceptions.ConnectionError:
            st.session_state["error"] = "Cannot connect to backend. Make sure FastAPI is running on port 8000."
            st.session_state["result"] = None
        except Exception as e:
            st.session_state["error"] = f"Error: {e}"
            st.session_state["result"] = None

elif analyze_btn:
    st.warning("Please enter a question first.")

if st.session_state.get("error"):
    st.error(f"❌ {st.session_state['error']}")


# ─── Results ──────────────────────────────────────────────────────────────────
if st.session_state.get("result"):
    result = st.session_state["result"]
    qa     = result.get("query_analysis", {})
    lp     = result.get("learning_path", {})

    topic             = qa.get("topic", "—")
    intent            = qa.get("intent", "Explanation")
    difficulty        = qa.get("difficulty_level", "—")
    confidence        = qa.get("confidence", 0)
    what_you_need     = qa.get("explanation", "")
    keywords          = qa.get("keywords", [])
    topic_explanation = lp.get("topic_explanation", "")
    steps             = lp.get("recommended_path", [])
    resources         = lp.get("resources", [])
    prerequisites     = lp.get("prerequisites", [])
    next_topics       = lp.get("next_topics", [])
    est_time          = lp.get("estimated_completion", "")
    tip               = lp.get("personalized_tip", "")

    intent_emoji       = INTENT_EMOJI.get(intent, "📚")
    diff_cls, diff_lbl = DIFFICULTY_BADGE.get(difficulty, ("badge-blue", difficulty))
    pct                = int(confidence * 100)
    bar_color          = "#10B981" if pct > 70 else "#F59E0B" if pct > 40 else "#EF4444"

    # Resolve intent UI config
    box_cls, lbl_cls, lbl_text, section_prefix = INTENT_UI.get(
        intent, INTENT_UI["Explanation"]
    )

    # ── Row 1: Analysis + Intent-Aware Explanation ────────────────────────────
    col1, col2 = st.columns([1, 1], gap="medium")

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🧠 Query Analysis</div>', unsafe_allow_html=True)

        st.markdown(f"""
        <div style="margin-bottom:16px;">
            <span class="badge badge-blue">{intent_emoji} {intent}</span>
            <span class="badge {diff_cls}">{diff_lbl}</span>
            <span class="badge badge-purple">📌 {topic}</span>
        </div>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div style="margin-bottom:16px;">
          <div style="font-size:12px;color:#6B7280;font-weight:600;text-transform:uppercase;
                      letter-spacing:0.05em;margin-bottom:6px;">Model Confidence</div>
          <div style="display:flex;align-items:center;gap:10px;">
            <div class="conf-track" style="flex:1;">
              <div style="background:{bar_color};height:8px;width:{pct}%;border-radius:6px;"></div>
            </div>
            <span style="font-size:13px;font-weight:700;color:{bar_color};min-width:38px;">{pct}%</span>
          </div>
        </div>""", unsafe_allow_html=True)

        if what_you_need:
            st.markdown(f"""
            <div style="margin-bottom:14px;">
              <div style="font-size:12px;color:#6B7280;font-weight:600;text-transform:uppercase;
                          letter-spacing:0.05em;margin-bottom:6px;">What You Need</div>
              <div class="explanation-box">💬 {what_you_need}</div>
            </div>""", unsafe_allow_html=True)

        if keywords:
            st.markdown('<div style="font-size:12px;color:#6B7280;font-weight:600;'
                        'text-transform:uppercase;letter-spacing:0.05em;margin-bottom:6px;">'
                        'Detected Keywords</div>', unsafe_allow_html=True)
            kw_html = "".join([f'<span class="tag">{kw}</span>' for kw in keywords])
            st.markdown(f"<div>{kw_html}</div>", unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        # Intent-aware section title
        st.markdown(
            f'<div class="section-title">{section_prefix} {topic}</div>',
            unsafe_allow_html=True,
        )

        # Intent label pill
        st.markdown(
            f'<span class="intent-label {lbl_cls}">{lbl_text}</span>',
            unsafe_allow_html=True,
        )

        # Intent-aware coloured explanation box
        if topic_explanation:
            st.markdown(
                f'<div class="{box_cls}">{topic_explanation}</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<div style="color:#9CA3AF;font-size:13px;">Explanation not available.</div>',
                unsafe_allow_html=True,
            )

        if prerequisites:
            st.markdown('<div style="font-size:12px;color:#6B7280;font-weight:600;'
                        'text-transform:uppercase;letter-spacing:0.05em;margin:12px 0 6px;">'
                        '⚠️ Prerequisites</div>', unsafe_allow_html=True)
            st.markdown("".join([f'<span class="prereq-tag">{p}</span>' for p in prerequisites]),
                        unsafe_allow_html=True)

        if next_topics:
            st.markdown('<div style="font-size:12px;color:#6B7280;font-weight:600;'
                        'text-transform:uppercase;letter-spacing:0.05em;margin:12px 0 6px;">'
                        '🚀 What to Learn Next</div>', unsafe_allow_html=True)
            st.markdown("".join([f'<span class="next-tag">→ {t}</span>' for t in next_topics]),
                        unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 2: Learning Path ──────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f"""
    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:14px;">
      <div class="section-title" style="margin-bottom:0;">🗺️ Your Personalized Learning Path</div>
      <div style="font-size:13px;color:#6B7280;background:#F3F4F6;
                  padding:4px 14px;border-radius:20px;">⏱️ {est_time}</div>
    </div>""", unsafe_allow_html=True)

    if tip:
        st.markdown(f'<div class="tip-box">✨ <strong>Tip:</strong> {tip}</div>',
                    unsafe_allow_html=True)

    if steps:
        steps_html = "".join([
            f'<div class="step-item">'
            f'<div class="step-num">{i}</div>'
            f'<div style="font-size:14px;color:#374151;padding-top:3px;line-height:1.6;">{step}</div>'
            f'</div>'
            for i, step in enumerate(steps, 1)
        ])
        st.markdown(steps_html, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 3: YouTube Resources ──────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🎬 Recommended YouTube Videos</div>',
                unsafe_allow_html=True)

    if resources:
        res_cols = st.columns(min(len(resources), 3))
        for i, r in enumerate(resources):
            url       = r.get("url", "")
            title     = r.get("title", "Video")
            desc      = r.get("description", "")
            diff      = r.get("difficulty", "")
            est       = r.get("estimated_time", "")
            d_cls, d_lbl = DIFFICULTY_BADGE.get(diff, ("badge-blue", diff))
            thumb_url = get_youtube_thumbnail(url)

            with res_cols[i % 3]:
                thumb_html = (
                    f'<img src="{thumb_url}" class="video-thumb" '
                    f'onerror="this.style.display=\'none\'">'
                    if thumb_url else
                    '<div style="height:160px;background:#F3F4F6;display:flex;'
                    'align-items:center;justify-content:center;font-size:32px;">🎬</div>'
                )
                watch_btn = (
                    f'<a href="{url}" target="_blank" class="yt-watch-btn">▶ Watch on YouTube</a>'
                    if url else ""
                )
                st.markdown(f"""
                <div class="video-card">
                  {thumb_html}
                  <div class="video-info">
                    <div class="video-title">{title}</div>
                    <div class="video-desc">{desc}</div>
                    <div style="margin-bottom:10px;">
                      <span class="badge {d_cls}" style="font-size:11px;padding:2px 10px;">{d_lbl}</span>
                      <span style="font-size:11px;color:#9CA3AF;margin-left:6px;">⏱ {est}</span>
                    </div>
                    {watch_btn}
                  </div>
                </div>""", unsafe_allow_html=True)
    else:
        search_q = topic.replace(" ", "+")
        st.markdown(f"""
        <div style="text-align:center;padding:28px 20px;">
          <div style="font-size:36px;margin-bottom:12px;">🎬</div>
          <div style="font-size:15px;font-weight:600;color:#374151;margin-bottom:8px;">
            YouTube API key not configured
          </div>
          <div style="font-size:13px;color:#6B7280;margin-bottom:16px;">
            Add your YouTube API key to the <code>.env</code> file to see real video resources here.
          </div>
          <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
            <a href="https://www.youtube.com/results?search_query={search_q}+explained"
               target="_blank"
               style="background:#FF0000;color:white;padding:8px 20px;border-radius:8px;
                      text-decoration:none;font-weight:600;font-size:13px;">
               🎬 Search YouTube
            </a>
            <a href="https://en.wikipedia.org/wiki/{topic.replace(' ', '_')}"
               target="_blank"
               style="background:#4F46E5;color:white;padding:8px 20px;border-radius:8px;
                      text-decoration:none;font-weight:600;font-size:13px;">
               📖 Wikipedia
            </a>
            <a href="https://scholar.google.com/scholar?q={search_q}"
               target="_blank"
               style="background:#059669;color:white;padding:8px 20px;border-radius:8px;
                      text-decoration:none;font-weight:600;font-size:13px;">
               🔬 Google Scholar
            </a>
          </div>
        </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ─── Welcome Screen ───────────────────────────────────────────────────────────
if not st.session_state.get("result") and not st.session_state.get("error"):
    st.markdown("""
    <div class="card" style="text-align:center;padding:40px 20px;">
        <div style="font-size:48px;margin-bottom:16px;">🎓</div>
        <div style="font-size:20px;font-weight:700;color:#1F2937;margin-bottom:8px;">
            Welcome to your AI Teaching Assistant
        </div>
        <div style="font-size:14px;color:#6B7280;max-width:520px;margin:0 auto 28px;">
            Ask <strong>any question</strong> on any topic. You'll get a dynamic explanation
            from Groq LLaMA, real YouTube videos, and a personalized learning path.
        </div>
        <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
            <div style="background:#EEF2FF;border-radius:12px;padding:16px 20px;min-width:130px;">
                <div style="font-size:28px;">💡</div>
                <div style="font-size:12px;font-weight:600;color:#4F46E5;margin-top:6px;">Explanation</div>
            </div>
            <div style="background:#F0FDF4;border-radius:12px;padding:16px 20px;min-width:130px;">
                <div style="font-size:28px;">🔍</div>
                <div style="font-size:12px;font-weight:600;color:#16A34A;margin-top:6px;">Example</div>
            </div>
            <div style="background:#FFF7ED;border-radius:12px;padding:16px 20px;min-width:130px;">
                <div style="font-size:28px;">❓</div>
                <div style="font-size:12px;font-weight:600;color:#EA580C;margin-top:6px;">Doubt Clarification</div>
            </div>
            <div style="background:#FAF5FF;border-radius:12px;padding:16px 20px;min-width:130px;">
                <div style="font-size:28px;">📖</div>
                <div style="font-size:12px;font-weight:600;color:#9333EA;margin-top:6px;">Revision</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)