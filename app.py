"""
VisionAPI – Streamlit Frontend
Run: streamlit run app.py
"""

import streamlit as st
import requests

# ---------------------------------------------------------------------------
# CONFIG
# ---------------------------------------------------------------------------
try:
    API_BASE = st.secrets["API_BASE_URL"]
except (FileNotFoundError, KeyError):
    API_BASE = "http://localhost:8000"

# ---------------------------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="VisionAPI – Image Classification",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,300;9..40,500;9..40,700&family=JetBrains+Mono:wght@400;600&display=swap');

    :root {
        --primary: #6C5CE7;
        --accent: #00CEC9;
        --bg-card: #1A1A2E;
        --text-muted: #9CA3AF;
        --danger: #FF6B6B;
        --success: #00B894;
    }

    .stApp { font-family: 'DM Sans', sans-serif; }

    .main-header {
        background: linear-gradient(135deg, #6C5CE7 0%, #00CEC9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.8rem;
        font-weight: 700;
        margin-bottom: 0;
    }

    .admin-header {
        background: linear-gradient(135deg, #FDCB6E 0%, #FF6B6B 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.8rem;
        font-weight: 700;
        margin-bottom: 0;
    }

    .sub-header {
        color: #9CA3AF;
        font-size: 1.1rem;
        margin-top: -10px;
        margin-bottom: 30px;
    }

    .metric-card {
        background: linear-gradient(145deg, #1A1A2E, #16213E);
        border: 1px solid rgba(108, 92, 231, 0.2);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #6C5CE7, #00CEC9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .metric-label {
        color: #9CA3AF;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 4px;
    }

    .admin-metric-card {
        background: linear-gradient(145deg, #1A1A2E, #2D1B00);
        border: 1px solid rgba(253, 203, 110, 0.25);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
    }
    .admin-metric-value {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #FDCB6E, #FF6B6B);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .admin-metric-label {
        color: #9CA3AF;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 4px;
    }

    .api-key-box {
        background: #0F0F1A;
        border: 1px solid #6C5CE7;
        border-radius: 10px;
        padding: 16px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        color: #00CEC9;
        word-break: break-all;
    }

    .prediction-result {
        background: linear-gradient(145deg, #1A1A2E, #16213E);
        border: 1px solid rgba(0, 206, 201, 0.3);
        border-radius: 16px;
        padding: 30px;
        text-align: center;
    }
    .pred-label {
        font-size: 2rem;
        font-weight: 700;
        color: #00CEC9;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    .pred-confidence {
        font-size: 1.2rem;
        color: #A29BFE;
        margin-top: 8px;
    }

    .tier-badge {
        display: inline-block;
        padding: 4px 14px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .tier-free     { background: rgba(108,92,231,0.2);  color: #A29BFE; }
    .tier-starter  { background: rgba(0,206,201,0.2);   color: #00CEC9; }
    .tier-business { background: rgba(253,203,110,0.2); color: #FDCB6E; }
    .tier-enterprise { background: rgba(255,107,107,0.2); color: #FF6B6B; }

    .status-active   { color: #00B894; font-weight: 600; }
    .status-inactive { color: #FF6B6B; font-weight: 600; }

    .admin-badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 12px;
        background: rgba(253,203,110,0.2);
        color: #FDCB6E;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-left: 8px;
    }

    .code-block {
        background: #0F0F1A;
        border: 1px solid rgba(108,92,231,0.3);
        border-radius: 10px;
        padding: 20px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.82rem;
        color: #FAFAFA;
        overflow-x: auto;
    }

    .section-divider {
        border: none;
        border-top: 1px solid rgba(108,92,231,0.15);
        margin: 24px 0;
    }

    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0F0F1A 0%, #1A1A2E 100%);
    }

    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        font-family: 'DM Sans', sans-serif;
    }

    .sidebar-section-label {
        color: #6C5CE7;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin: 16px 0 6px 4px;
    }
    .sidebar-section-label-admin {
        color: #FDCB6E;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin: 16px 0 6px 4px;
    }

    table { width: 100%; }
    th { color: #9CA3AF !important; font-size: 0.8rem !important; text-transform: uppercase; }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------------------------
for key in ["token", "user_email", "user_name", "is_admin", "page"]:
    if key not in st.session_state:
        st.session_state[key] = None
if st.session_state.page is None:
    st.session_state.page = "login"


# ---------------------------------------------------------------------------
# API HELPERS
# ---------------------------------------------------------------------------
def api_post(endpoint, json_data=None, files=None, headers=None):
    try:
        return requests.post(f"{API_BASE}{endpoint}", json=json_data, files=files, headers=headers, timeout=60)
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend. Make sure the API server is running.")
        return None

def api_get(endpoint, headers=None, params=None):
    try:
        return requests.get(f"{API_BASE}{endpoint}", headers=headers, params=params, timeout=30)
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend.")
        return None

def api_patch(endpoint, headers=None):
    try:
        return requests.patch(f"{API_BASE}{endpoint}", headers=headers, timeout=30)
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend.")
        return None

def api_delete(endpoint, headers=None):
    try:
        return requests.delete(f"{API_BASE}{endpoint}", headers=headers, timeout=30)
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend.")
        return None

def auth_headers():
    return {"Authorization": f"Bearer {st.session_state.token}"}

def nav(page: str):
    st.session_state.page = page
    st.rerun()


# ---------------------------------------------------------------------------
# LOGIN / SIGNUP PAGE
# ---------------------------------------------------------------------------
def show_login_page():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<p class="main-header">🔬 VisionAPI</p>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">B2B Image Classification Platform</p>', unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["🔑 Login", "📝 Sign Up"])

        with tab1:
            with st.form("login_form"):
                email = st.text_input("Email", placeholder="you@company.com")
                password = st.text_input("Password", type="password", placeholder="••••••••")
                submitted = st.form_submit_button("Login", use_container_width=True, type="primary")
                if submitted and email and password:
                    resp = api_post("/api/auth/login", {"email": email, "password": password})
                    if resp and resp.status_code == 200:
                        data = resp.json()
                        st.session_state.token = data["access_token"]
                        st.session_state.user_email = email
                        me = api_get("/api/auth/me", auth_headers())
                        if me and me.status_code == 200:
                            me_data = me.json()
                            st.session_state.user_name = me_data["name"]
                            st.session_state.is_admin = me_data.get("is_admin", False)
                        st.session_state.page = "admin_stats" if st.session_state.is_admin else "dashboard"
                        st.rerun()
                    elif resp:
                        st.error(resp.json().get("detail", "Login failed"))

        with tab2:
            with st.form("signup_form"):
                name = st.text_input("Full Name", placeholder="Jane Doe")
                email2 = st.text_input("Email", placeholder="you@company.com")
                password2 = st.text_input("Password", type="password", placeholder="Min 8 characters")
                confirm = st.text_input("Confirm Password", type="password", placeholder="••••••••")
                submitted2 = st.form_submit_button("Create Account", use_container_width=True, type="primary")
                if submitted2:
                    if not all([name, email2, password2, confirm]):
                        st.error("All fields are required")
                    elif password2 != confirm:
                        st.error("Passwords don't match")
                    elif len(password2) < 8:
                        st.error("Password must be at least 8 characters")
                    else:
                        resp = api_post("/api/auth/signup", {"email": email2, "password": password2, "name": name})
                        if resp and resp.status_code == 200:
                            data = resp.json()
                            st.session_state.token = data["access_token"]
                            st.session_state.user_email = email2
                            st.session_state.user_name = name
                            st.session_state.is_admin = False
                            st.session_state.page = "dashboard"
                            st.rerun()
                        elif resp:
                            st.error(resp.json().get("detail", "Signup failed"))


# ---------------------------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------------------------
def show_sidebar():
    with st.sidebar:
        st.markdown("### 🔬 VisionAPI")
        admin_badge = '<span class="admin-badge">Admin</span>' if st.session_state.is_admin else ""
        st.markdown(
            f"**{st.session_state.user_name or st.session_state.user_email}**{admin_badge}",
            unsafe_allow_html=True,
        )
        st.divider()

        # User pages
        st.markdown('<div class="sidebar-section-label">My Account</div>', unsafe_allow_html=True)
        user_pages = {
            "📊 Dashboard": "dashboard",
            "🖼️  Predict": "predict",
            "🔑 API Keys": "api_keys",
            "📖 API Docs": "docs",
            "⚙️  Settings": "settings",
        }
        for label, page_key in user_pages.items():
            is_active = st.session_state.page == page_key
            if st.button(label, use_container_width=True, type="primary" if is_active else "secondary", key=f"nav_{page_key}"):
                nav(page_key)

        # Admin pages (only visible to admins)
        if st.session_state.is_admin:
            st.markdown('<div class="sidebar-section-label-admin">⚡ Admin Panel</div>', unsafe_allow_html=True)
            admin_pages = {
                "📈 Platform Stats": "admin_stats",
                "👥 Users": "admin_users",
                "🔮 All Predictions": "admin_predictions",
                "🗝️  All API Keys": "admin_keys",
            }
            for label, page_key in admin_pages.items():
                is_active = st.session_state.page == page_key
                if st.button(label, use_container_width=True, type="primary" if is_active else "secondary", key=f"nav_{page_key}"):
                    nav(page_key)

        st.divider()
        if st.button("🚪 Logout", use_container_width=True):
            for key in ["token", "user_email", "user_name", "is_admin"]:
                st.session_state[key] = None
            st.session_state.page = "login"
            st.rerun()


# ===========================================================================
# USER PAGES
# ===========================================================================

# ---------------------------------------------------------------------------
# DASHBOARD
# ---------------------------------------------------------------------------
def show_dashboard():
    st.markdown('<p class="main-header">Dashboard</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Your API usage at a glance</p>', unsafe_allow_html=True)

    resp = api_get("/api/usage", auth_headers())
    if resp and resp.status_code == 200:
        data = resp.json()

        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-value">{data['total_predictions']}</div>
                <div class="metric-label">Total Predictions</div>
            </div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-value">{data['api_keys_count']}</div>
                <div class="metric-label">Active API Keys</div>
            </div>""", unsafe_allow_html=True)
        with c3:
            total_hourly = sum(data.get("usage_per_key_last_hour", {}).values())
            st.markdown(f"""<div class="metric-card">
                <div class="metric-value">{total_hourly}</div>
                <div class="metric-label">Requests (Last Hour)</div>
            </div>""", unsafe_allow_html=True)

        st.markdown("### Recent Predictions")
        recent = data.get("recent_predictions", [])
        if recent:
            for p in recent[:5]:
                c1, c2, c3 = st.columns([2, 1, 1])
                with c1:
                    st.write(f"🏷️ **{p['label']}**  —  `{p['filename'] or 'unknown'}`")
                with c2:
                    st.write(f"Confidence: `{p['confidence']:.1%}`")
                with c3:
                    st.write(f"🕐 {p['timestamp'][:19]}")
        else:
            st.info("No predictions yet. Go to **Predict** to get started!")

        if data.get("usage_per_key_last_hour"):
            st.markdown("### Usage Per Key (Last Hour)")
            for key_preview, count in data["usage_per_key_last_hour"].items():
                st.write(f"`{key_preview}` — **{count}** requests")
    else:
        st.warning("Could not load usage data.")


# ---------------------------------------------------------------------------
# PREDICT
# ---------------------------------------------------------------------------
def show_predict():
    st.markdown('<p class="main-header">Image Prediction</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Upload an image to classify it instantly</p>', unsafe_allow_html=True)

    health = api_get("/api/health")
    if health and health.status_code == 200:
        h = health.json()
        if not h.get("model_loaded"):
            st.warning("⚠️ **Demo mode** — No model loaded. Place your `.keras` or `.h5` model file and restart the backend for real predictions.")

    uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png", "webp", "bmp"])

    if uploaded:
        col1, col2 = st.columns(2)
        with col1:
            st.image(uploaded, caption="Uploaded Image", use_container_width=True)
        with col2:
            if st.button("🚀 Classify Image", use_container_width=True, type="primary"):
                with st.spinner("Analyzing image..."):
                    files = {"file": (uploaded.name, uploaded.getvalue(), uploaded.type)}
                    resp = api_post("/api/predict", files=files, headers=auth_headers())

                if resp and resp.status_code == 200:
                    result = resp.json()
                    st.markdown(f"""<div class="prediction-result">
                        <div class="pred-label">{result['label']}</div>
                        <div class="pred-confidence">Confidence: {result['confidence']:.1%}</div>
                        <div style="color:#9CA3AF;font-size:0.85rem;margin-top:12px">{result['timestamp'][:19]}</div>
                    </div>""", unsafe_allow_html=True)
                    st.markdown("#### Raw Response")
                    st.json(result)
                elif resp:
                    st.error(f"Prediction failed: {resp.json().get('detail', 'Unknown error')}")


# ---------------------------------------------------------------------------
# API KEYS
# ---------------------------------------------------------------------------
def show_api_keys():
    st.markdown('<p class="main-header">API Keys</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Generate and manage your API keys for programmatic access</p>', unsafe_allow_html=True)

    st.markdown("### Generate New Key")
    col1, col2 = st.columns([2, 1])
    with col1:
        tier = st.selectbox("Select Tier", ["free", "starter", "business", "enterprise"])
    with col2:
        rate_limits = {"free": 50, "starter": 500, "business": 5000, "enterprise": 50000}
        prices = {"free": "$0", "starter": "$29/mo", "business": "$99/mo", "enterprise": "$499/mo"}
        st.metric("Rate Limit", f"{rate_limits[tier]:,}/hr")
        st.caption(f"Price: {prices[tier]}")

    if st.button("🔑 Generate API Key", type="primary"):
        resp = api_post("/api/keys/generate", {"tier": tier}, headers=auth_headers())
        if resp and resp.status_code == 200:
            data = resp.json()
            st.success("API Key generated successfully!")
            st.markdown(f'<div class="api-key-box">{data["api_key"]}</div>', unsafe_allow_html=True)
            st.warning("⚠️ Copy this key now. You won't see the full key again.")
        elif resp:
            st.error(resp.json().get("detail", "Failed"))

    st.markdown("---")
    st.markdown("### Your API Keys")
    resp = api_get("/api/keys/list", auth_headers())
    if resp and resp.status_code == 200:
        keys = resp.json().get("keys", [])
        if keys:
            for k in keys:
                col1, col2, col3, col4, col5 = st.columns([3, 1, 1, 1, 1])
                with col1:
                    st.code(k["api_key"], language=None)
                with col2:
                    st.markdown(f'<span class="tier-badge tier-{k["tier"]}">{k["tier"]}</span>', unsafe_allow_html=True)
                with col3:
                    if k["is_active"]:
                        st.markdown('<span class="status-active">● Active</span>', unsafe_allow_html=True)
                    else:
                        st.markdown('<span class="status-inactive">● Revoked</span>', unsafe_allow_html=True)
                with col4:
                    st.caption(k["created_at"][:10])
                with col5:
                    if k["is_active"]:
                        if st.button("Revoke", key=f"revoke_{k['full_key']}", type="secondary"):
                            r = api_delete(f"/api/keys/{k['full_key']}", headers=auth_headers())
                            if r and r.status_code == 200:
                                st.rerun()
        else:
            st.info("No API keys yet. Generate one above!")


# ---------------------------------------------------------------------------
# API DOCS
# ---------------------------------------------------------------------------
def show_docs():
    st.markdown('<p class="main-header">API Documentation</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Integrate image classification into your application</p>', unsafe_allow_html=True)

    st.markdown("### Base URL")
    st.code(API_BASE, language=None)

    st.markdown("### Authentication")
    st.write("All API requests require an `X-API-Key` header with your API key.")

    st.markdown("### Predict Endpoint")
    st.markdown("**`POST /api/v1/predict`** — Classify an uploaded image. Send as `multipart/form-data`.")

    st.markdown("#### cURL Example")
    st.markdown(f"""<div class="code-block">
curl -X POST {API_BASE}/api/v1/predict \\<br>
&nbsp;&nbsp;-H "X-API-Key: YOUR_API_KEY" \\<br>
&nbsp;&nbsp;-F "file=@image.jpg"
    </div>""", unsafe_allow_html=True)

    st.markdown("#### Python Example")
    st.code(f'''import requests

url = "{API_BASE}/api/v1/predict"
headers = {{"X-API-Key": "YOUR_API_KEY"}}

with open("image.jpg", "rb") as f:
    response = requests.post(url, headers=headers, files={{"file": f}})

result = response.json()
print(f"Label: {{result['label']}}")
print(f"Confidence: {{result['confidence']:.1%}}")''', language="python")

    st.markdown("#### JavaScript Example")
    st.code(f'''const formData = new FormData();
formData.append("file", fileInput.files[0]);

const response = await fetch("{API_BASE}/api/v1/predict", {{
    method: "POST",
    headers: {{ "X-API-Key": "YOUR_API_KEY" }},
    body: formData,
}});

const result = await response.json();
console.log(`Label: ${{result.label}}, Confidence: ${{result.confidence}}`);''', language="javascript")

    st.markdown("#### Response Format")
    st.json({"label": "cat", "confidence": 0.9542, "class_index": 0, "timestamp": "2026-04-14T10:30:00"})

    st.markdown("### Rate Limits & Pricing")
    st.table({
        "Tier":           ["Free",    "Starter",  "Business", "Enterprise"],
        "Requests/Hour":  ["50",      "500",      "5,000",    "50,000"],
        "Price":          ["$0",      "$29/mo",   "$99/mo",   "$499/mo"],
        "Best For":       ["Testing", "Small apps","Production","High-scale"],
    })

    st.markdown("### Error Codes")
    st.table({"Code": [401, 429, 400], "Meaning": ["Invalid or revoked API key", "Rate limit exceeded", "Invalid file (not an image)"]})


# ---------------------------------------------------------------------------
# SETTINGS
# ---------------------------------------------------------------------------
def show_settings():
    st.markdown('<p class="main-header">Settings</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Account information and backend status</p>', unsafe_allow_html=True)

    resp = api_get("/api/auth/me", auth_headers())
    if resp and resp.status_code == 200:
        user = resp.json()
        st.markdown("### Account Details")
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Name:** {user['name']}")
            st.write(f"**Email:** {user['email']}")
        with col2:
            st.write(f"**Member since:** {user['created_at'][:10]}")
            role = "👑 Administrator" if user.get("is_admin") else "👤 User"
            st.write(f"**Role:** {role}")

    st.markdown("---")
    st.markdown("### Backend Health")
    health = api_get("/api/health")
    if health and health.status_code == 200:
        h = health.json()
        st.success(f"✅ Backend is **{h['status']}**")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.write(f"Database: `{h['database']}`")
        with col2:
            st.write(f"Model loaded: `{h['model_loaded']}`")
        with col3:
            st.write(f"Timestamp: `{h['timestamp'][:19]}`")
    else:
        st.error("❌ Backend unreachable")


# ===========================================================================
# ADMIN PAGES
# ===========================================================================

def _admin_guard():
    """Redirect non-admins away from admin pages."""
    if not st.session_state.get("is_admin"):
        st.error("⛔ Admin access required.")
        st.stop()


# ---------------------------------------------------------------------------
# ADMIN — PLATFORM STATS
# ---------------------------------------------------------------------------
def show_admin_stats():
    _admin_guard()
    st.markdown('<p class="admin-header">📈 Platform Stats</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Real-time overview of your VisionAPI platform</p>', unsafe_allow_html=True)

    resp = api_get("/api/admin/stats", auth_headers())
    if not resp or resp.status_code != 200:
        st.error("Failed to load stats.")
        return

    d = resp.json()

    # Top KPI row
    c1, c2, c3, c4, c5 = st.columns(5)
    kpis = [
        (d["total_users"],       "Total Users"),
        (d["active_users"],      "Active Users"),
        (d["total_predictions"], "Total Predictions"),
        (d["total_active_keys"], "Active API Keys"),
        (f"${d['mrr']:,}",       "Est. MRR"),
    ]
    for col, (val, label) in zip([c1, c2, c3, c4, c5], kpis):
        with col:
            st.markdown(f"""<div class="admin-metric-card">
                <div class="admin-metric-value">{val}</div>
                <div class="admin-metric-label">{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # Signups + Predictions charts side by side
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Signups — Last 7 Days")
        signup_data = d.get("signups_by_day", [])
        if signup_data:
            import pandas as pd
            df = pd.DataFrame(signup_data)
            df = df.set_index("date")
            st.bar_chart(df["signups"])
        else:
            st.info("No signup data.")

    with col2:
        st.markdown("#### Predictions — Last 7 Days")
        pred_data = d.get("predictions_by_day", [])
        if pred_data:
            import pandas as pd
            df2 = pd.DataFrame(pred_data)
            df2 = df2.set_index("date")
            st.bar_chart(df2["predictions"])
        else:
            st.info("No prediction data.")

    st.markdown("---")

    # Tier breakdown
    st.markdown("#### Active Keys by Tier")
    tier_counts = d.get("tier_counts", {})
    tier_prices = d.get("tier_prices", {})

    tier_cols = st.columns(4)
    tier_labels = ["free", "starter", "business", "enterprise"]
    tier_colors = ["tier-free", "tier-starter", "tier-business", "tier-enterprise"]
    for i, tier in enumerate(tier_labels):
        with tier_cols[i]:
            count = tier_counts.get(tier, 0)
            price = tier_prices.get(tier, 0)
            revenue = count * price
            st.markdown(f"""<div class="admin-metric-card">
                <div class="admin-metric-value">{count}</div>
                <div class="admin-metric-label">{tier}</div>
                <div style="color:#9CA3AF;font-size:0.75rem;margin-top:4px">${price}/mo · ${revenue:,} MRR</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"#### Last 24 Hours")
    st.markdown(f"""<div class="admin-metric-card" style="display:inline-block;min-width:220px">
        <div class="admin-metric-value">{d['predictions_24h']}</div>
        <div class="admin-metric-label">Predictions in last 24h</div>
    </div>""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# ADMIN — USERS
# ---------------------------------------------------------------------------
def show_admin_users():
    _admin_guard()
    st.markdown('<p class="admin-header">👥 Users</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Manage all user accounts on the platform</p>', unsafe_allow_html=True)

    page_num = st.session_state.get("admin_users_page", 1)

    resp = api_get("/api/admin/users", auth_headers(), params={"page": page_num, "limit": 20})
    if not resp or resp.status_code != 200:
        st.error("Failed to load users.")
        return

    data = resp.json()
    users = data["users"]
    total = data["total"]

    st.caption(f"Showing {len(users)} of {total} users")

    if not users:
        st.info("No users found.")
        return

    # Header row
    hc = st.columns([2, 2, 1, 1, 1, 1, 1])
    for col, h in zip(hc, ["Name", "Email", "Predictions", "Keys", "Joined", "Status", "Action"]):
        with col:
            st.markdown(f"**{h}**")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    for u in users:
        c1, c2, c3, c4, c5, c6, c7 = st.columns([2, 2, 1, 1, 1, 1, 1])
        with c1:
            admin_tag = " 👑" if u["is_admin"] else ""
            st.write(f"{u['name']}{admin_tag}")
        with c2:
            st.write(u["email"])
        with c3:
            st.write(str(u["total_predictions"]))
        with c4:
            st.write(str(u["active_keys"]))
        with c5:
            st.caption(u["created_at"][:10])
        with c6:
            if u["is_active"]:
                st.markdown('<span class="status-active">● Active</span>', unsafe_allow_html=True)
            else:
                st.markdown('<span class="status-inactive">● Inactive</span>', unsafe_allow_html=True)
        with c7:
            if not u["is_admin"]:
                btn_label = "Deactivate" if u["is_active"] else "Activate"
                if st.button(btn_label, key=f"toggle_user_{u['id']}", type="secondary"):
                    r = api_patch(f"/api/admin/users/{u['id']}/toggle", headers=auth_headers())
                    if r and r.status_code == 200:
                        st.rerun()
            else:
                st.caption("—")

    # Pagination
    total_pages = max(1, (total + 19) // 20)
    if total_pages > 1:
        st.markdown("---")
        pc1, pc2, pc3 = st.columns([1, 2, 1])
        with pc1:
            if page_num > 1:
                if st.button("← Previous"):
                    st.session_state.admin_users_page = page_num - 1
                    st.rerun()
        with pc2:
            st.caption(f"Page {page_num} of {total_pages}")
        with pc3:
            if page_num < total_pages:
                if st.button("Next →"):
                    st.session_state.admin_users_page = page_num + 1
                    st.rerun()


# ---------------------------------------------------------------------------
# ADMIN — ALL PREDICTIONS
# ---------------------------------------------------------------------------
def show_admin_predictions():
    _admin_guard()
    st.markdown('<p class="admin-header">🔮 All Predictions</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Every prediction made across the platform</p>', unsafe_allow_html=True)

    page_num = st.session_state.get("admin_preds_page", 1)

    resp = api_get("/api/admin/predictions", auth_headers(), params={"page": page_num, "limit": 20})
    if not resp or resp.status_code != 200:
        st.error("Failed to load predictions.")
        return

    data = resp.json()
    preds = data["predictions"]
    total = data["total"]

    st.caption(f"Showing {len(preds)} of {total} predictions")

    if not preds:
        st.info("No predictions yet.")
        return

    # Header
    hc = st.columns([2, 2, 1, 1, 2, 2])
    for col, h in zip(hc, ["User", "Email", "Label", "Confidence", "File", "Timestamp"]):
        with col:
            st.markdown(f"**{h}**")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    for p in preds:
        c1, c2, c3, c4, c5, c6 = st.columns([2, 2, 1, 1, 2, 2])
        with c1:
            st.write(p["user_name"])
        with c2:
            st.caption(p["user_email"])
        with c3:
            st.write(f"**{p['label']}**")
        with c4:
            st.write(f"`{p['confidence']:.1%}`")
        with c5:
            st.caption(p["filename"] or "—")
        with c6:
            st.caption(p["timestamp"][:19])

    # Pagination
    total_pages = max(1, (total + 19) // 20)
    if total_pages > 1:
        st.markdown("---")
        pc1, pc2, pc3 = st.columns([1, 2, 1])
        with pc1:
            if page_num > 1:
                if st.button("← Previous", key="pred_prev"):
                    st.session_state.admin_preds_page = page_num - 1
                    st.rerun()
        with pc2:
            st.caption(f"Page {page_num} of {total_pages}")
        with pc3:
            if page_num < total_pages:
                if st.button("Next →", key="pred_next"):
                    st.session_state.admin_preds_page = page_num + 1
                    st.rerun()


# ---------------------------------------------------------------------------
# ADMIN — ALL API KEYS
# ---------------------------------------------------------------------------
def show_admin_keys():
    _admin_guard()
    st.markdown('<p class="admin-header">🗝️ All API Keys</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Oversight and management of every API key on the platform</p>', unsafe_allow_html=True)

    page_num = st.session_state.get("admin_keys_page", 1)

    resp = api_get("/api/admin/keys", auth_headers(), params={"page": page_num, "limit": 20})
    if not resp or resp.status_code != 200:
        st.error("Failed to load keys.")
        return

    data = resp.json()
    keys = data["keys"]
    total = data["total"]

    st.caption(f"Showing {len(keys)} of {total} API keys")

    if not keys:
        st.info("No API keys yet.")
        return

    # Header
    hc = st.columns([3, 2, 1, 1, 1, 1, 1])
    for col, h in zip(hc, ["Key", "Owner", "Tier", "Usage/hr", "Limit/hr", "Status", "Action"]):
        with col:
            st.markdown(f"**{h}**")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    for k in keys:
        c1, c2, c3, c4, c5, c6, c7 = st.columns([3, 2, 1, 1, 1, 1, 1])
        with c1:
            st.code(k["key_preview"], language=None)
        with c2:
            st.write(k["owner_name"])
            st.caption(k["owner_email"])
        with c3:
            st.markdown(f'<span class="tier-badge tier-{k["tier"]}">{k["tier"]}</span>', unsafe_allow_html=True)
        with c4:
            pct = k["usage_last_hour"] / max(k["rate_limit"], 1)
            color = "#FF6B6B" if pct > 0.8 else "#FDCB6E" if pct > 0.5 else "#00B894"
            st.markdown(f'<span style="color:{color};font-weight:600">{k["usage_last_hour"]}</span>', unsafe_allow_html=True)
        with c5:
            st.caption(f"{k['rate_limit']:,}")
        with c6:
            if k["is_active"]:
                st.markdown('<span class="status-active">● Active</span>', unsafe_allow_html=True)
            else:
                st.markdown('<span class="status-inactive">● Revoked</span>', unsafe_allow_html=True)
        with c7:
            if k["is_active"]:
                if st.button("Revoke", key=f"admin_revoke_{k['id']}", type="secondary"):
                    r = api_delete(f"/api/admin/keys/{k['full_key']}", headers=auth_headers())
                    if r and r.status_code == 200:
                        st.rerun()
            else:
                st.caption("—")

    # Pagination
    total_pages = max(1, (total + 19) // 20)
    if total_pages > 1:
        st.markdown("---")
        pc1, pc2, pc3 = st.columns([1, 2, 1])
        with pc1:
            if page_num > 1:
                if st.button("← Previous", key="keys_prev"):
                    st.session_state.admin_keys_page = page_num - 1
                    st.rerun()
        with pc2:
            st.caption(f"Page {page_num} of {total_pages}")
        with pc3:
            if page_num < total_pages:
                if st.button("Next →", key="keys_next"):
                    st.session_state.admin_keys_page = page_num + 1
                    st.rerun()


# ===========================================================================
# ROUTER
# ===========================================================================
if st.session_state.token is None:
    show_login_page()
else:
    show_sidebar()
    page = st.session_state.page

    # User pages
    if page == "dashboard":
        show_dashboard()
    elif page == "predict":
        show_predict()
    elif page == "api_keys":
        show_api_keys()
    elif page == "docs":
        show_docs()
    elif page == "settings":
        show_settings()
    # Admin pages
    elif page == "admin_stats":
        show_admin_stats()
    elif page == "admin_users":
        show_admin_users()
    elif page == "admin_predictions":
        show_admin_predictions()
    elif page == "admin_keys":
        show_admin_keys()
    else:
        show_dashboard()
