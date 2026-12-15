import streamlit as st


# Render the landing page and route visitors to auth or demo mode.
def show_landing_page(go_to_dashboard, go_to_login, go_to_demo, is_authenticated):
    def start_practising():
        if is_authenticated:
            go_to_dashboard()
        else:
            go_to_login()

    st.html("""
    <style>
      :root { --lp-blue:#2563EB; --lp-navy:#102A56; --lp-blue-2:#3B82F6;
              --lp-light:#EFF6FF; --lp-text:#172B4D; --lp-muted:#64748B;
              --lp-border:#E2E8F0; }
      html { scroll-behavior:smooth; }
      body, .stApp { background:#FFFFFF !important; }
      [data-testid="stHeader"] { background:rgba(255,255,255,.92) !important; }
      [data-testid="stSidebar"] { display:none; }
      .block-container { padding-top:1rem; max-width:1180px; }
      .stButton button[kind="primary"], .stButton button[kind="primaryFormSubmit"] {
        background:#2563EB !important; border-color:#2563EB !important; color:#FFFFFF !important;
        border-radius:8px; min-height:46px; font-weight:700;
      }
      .stButton button[kind="secondary"] {
        background:#FFFFFF !important; border:1px solid #2563EB !important;
        color:#2563EB !important; border-radius:8px; min-height:46px; font-weight:700;
      }
      .lp-nav {
        min-height:54px; display:flex; align-items:center; justify-content:flex-start;
        gap:34px; white-space:nowrap;
      }
      .lp-brand { display:flex; align-items:center; gap:10px; color:#102A56;
                   font-size:18px; font-weight:800; text-decoration:none; }
      .lp-logo { width:34px; height:34px; border-radius:8px; background:#2563EB;
                 display:grid; place-items:center; color:white; font-size:12px;
                 letter-spacing:.5px; box-shadow:0 8px 18px rgba(37,99,235,.18); }
      .lp-links { display:flex; align-items:center; gap:24px; }
      .lp-links a { color:#64748B; text-decoration:none; font-size:14px; font-weight:600; }
      .lp-links a:hover { color:#2563EB; }
      .lp-mobile-links { display:none; }
      .lp-section { scroll-margin-top:80px; }
      .lp-hero { display:grid; grid-template-columns:1.04fr .96fr; align-items:center;
                 gap:48px; min-height:570px; padding:54px 0 68px; }
      .lp-badge { display:inline-flex; align-items:center; gap:8px; border:1px solid #DCEAFF;
                  border-radius:999px; background:#F8FBFF; color:#2563EB;
                  padding:8px 12px; font-size:12px; font-weight:800; letter-spacing:.08em; }
      .lp-badge-dot { width:7px; height:7px; border-radius:50%; background:#2563EB; }
      .lp-hero h1 { margin:22px 0 18px; max-width:620px; color:#102A56;
                    font-size:58px; line-height:1.06; letter-spacing:-.04em; }
      .lp-hero h1 span { color:#2563EB; }
      .lp-copy { max-width:590px; color:#64748B; font-size:18px; line-height:1.7; }
      .lp-trust { display:flex; gap:22px; flex-wrap:wrap; margin-top:24px;
                  color:#64748B; font-size:13px; font-weight:700; }
      .lp-trust span { display:flex; align-items:center; gap:7px; }
      .lp-check { width:18px; height:18px; border-radius:50%; background:#EAF2FF;
                  color:#2563EB; display:grid; place-items:center; font-size:11px; }
      .lp-dashboard-wrap { position:relative; }
      .lp-dashboard { background:#FFFFFF; border:1px solid #DCE5F2; border-radius:16px;
                      box-shadow:0 22px 50px rgba(16,42,86,.12); overflow:hidden; }
      .lp-dashboard-bar { height:48px; border-bottom:1px solid #E8EEF6; display:flex;
                          align-items:center; justify-content:space-between; padding:0 16px; }
      .lp-dots { display:flex; gap:5px; }
      .lp-dots i { width:7px; height:7px; border-radius:50%; background:#CBD5E1; }
      .lp-status { color:#2563EB; background:#EFF6FF; border-radius:999px;
                   padding:6px 9px; font-size:10px; font-weight:800; }
      .lp-interview { display:grid; grid-template-columns:1.25fr .75fr; min-height:330px; }
      .lp-avatar-panel { background:#F5F8FC; border-right:1px solid #E8EEF6;
                         display:flex; flex-direction:column; align-items:center;
                         justify-content:center; min-height:330px; position:relative; }
      .lp-ai-tag { position:absolute; top:14px; left:14px; background:#FFFFFF;
                   border:1px solid #E2E8F0; border-radius:999px; color:#172B4D;
                   font-size:11px; font-weight:800; padding:6px 9px; }
      .lp-avatar { width:118px; height:118px; border-radius:50%; background:#DCE8F8;
                   border:8px solid #FFFFFF; box-shadow:0 12px 30px rgba(16,42,86,.12);
                   display:grid; place-items:center; position:relative; }
      .lp-avatar-head { width:54px; height:64px; border-radius:50% 50% 44% 44%;
                        background:#9DB2CF; position:relative; }
      .lp-avatar-head:before { content:""; position:absolute; width:66px; height:28px;
                               border-radius:30px 30px 12px 12px; background:#1E3A5F;
                               left:-6px; top:-9px; }
      .lp-avatar-head:after { content:""; position:absolute; width:20px; height:7px;
                              border-radius:10px; background:#FFFFFF; left:17px; bottom:13px; }
      .lp-mic { position:absolute; bottom:-3px; right:-2px; width:34px; height:34px;
                border-radius:50%; background:#2563EB; color:white; display:grid;
                place-items:center; border:4px solid #FFFFFF; font-size:13px; }
      .lp-interview-copy { padding:28px 22px; display:flex; flex-direction:column;
                           justify-content:space-between; }
      .lp-progress-label { color:#64748B; font-size:11px; font-weight:800; }
      .lp-progress { height:5px; background:#E8EEF6; border-radius:99px; margin:8px 0 18px; }
      .lp-progress i { display:block; width:34%; height:100%; background:#2563EB; border-radius:99px; }
      .lp-question { color:#172B4D; font-size:17px; line-height:1.45; font-weight:800; }
      .lp-listening { color:#64748B; font-size:11px; margin-top:12px; }
      .lp-score-float { position:absolute; right:-20px; bottom:-34px; width:190px;
                        background:#FFFFFF; border:1px solid #DCE5F2; border-radius:12px;
                        padding:14px 16px; box-shadow:0 16px 36px rgba(16,42,86,.14); }
      .lp-score-float small { color:#64748B; font-size:10px; font-weight:800; display:block; }
      .lp-score-float strong { color:#102A56; font-size:30px; display:block; margin-top:3px; }
      .lp-score-float strong span { color:#64748B; font-size:13px; }
      .lp-score-bar { height:5px; background:#E8EEF6; border-radius:99px; margin-top:8px; }
      .lp-score-bar i { display:block; width:82%; height:100%; background:#2563EB; border-radius:99px; }
      .lp-value { background:#EFF6FF; margin:0 calc(50% - 50vw); padding:78px calc(50vw - 50%);
                  text-align:center; }
      .lp-value h2, .lp-section-title { color:#102A56; font-size:40px; line-height:1.15;
                                        letter-spacing:-.03em; margin:0 0 14px; }
      .lp-value-copy { max-width:720px; margin:0 auto 42px; color:#64748B;
                       font-size:17px; line-height:1.7; }
      .lp-benefits { display:grid; grid-template-columns:repeat(3,1fr); gap:44px; }
      .lp-benefit { text-align:left; }
      .lp-benefit-icon { width:42px; height:42px; border-radius:9px; background:#FFFFFF;
                         border:1px solid #DCEAFF; color:#2563EB; display:grid;
                         place-items:center; margin:0 0 16px; font-weight:800; }
      .lp-benefit h3 { color:#172B4D; font-size:12px; letter-spacing:.08em; margin:0 0 8px; }
      .lp-benefit p { color:#64748B; font-size:14px; line-height:1.65; margin:0; }
      .lp-content { padding:84px 0; }
      .lp-heading-center { text-align:center; max-width:760px; margin:0 auto 42px; }
      .lp-heading-center p { color:#64748B; font-size:17px; line-height:1.65; margin:0; }
      .lp-feature-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
      .lp-feature-card { background:#FFFFFF; border:1px solid #E2E8F0; border-radius:10px;
                         padding:24px; min-height:190px; transition:transform .18s ease, box-shadow .18s ease; }
      .lp-feature-card:hover { transform:translateY(-3px); box-shadow:0 14px 30px rgba(16,42,86,.08); }
      .lp-feature-icon { width:38px; height:38px; border-radius:8px; background:#EFF6FF;
                         color:#2563EB; display:grid; place-items:center; margin-bottom:18px;
                         font-size:16px; font-weight:800; }
      .lp-feature-card h3 { color:#172B4D; font-size:17px; margin:0 0 8px; }
      .lp-feature-card p { color:#64748B; font-size:14px; line-height:1.65; margin:0; }
      .lp-steps { display:grid; grid-template-columns:repeat(4,1fr); gap:18px; position:relative; }
      .lp-step { position:relative; text-align:center; }
      .lp-step:not(:last-child):after { content:""; position:absolute; top:25px; left:calc(50% + 34px);
                                        width:calc(100% - 68px); height:1px; background:#DCEAFF; }
      .lp-step-number { width:50px; height:50px; border-radius:50%; border:2px solid #2563EB;
                        background:#FFFFFF; color:#2563EB; display:grid; place-items:center;
                        margin:0 auto 16px; font-size:13px; font-weight:800; position:relative; z-index:2; }
      .lp-step h3 { color:#172B4D; font-size:12px; letter-spacing:.07em; margin:0 0 8px; }
      .lp-step p { color:#64748B; font-size:14px; line-height:1.55; margin:0 auto; max-width:220px; }
      .lp-mode-grid { display:grid; grid-template-columns:1fr 1fr; gap:20px; }
      .lp-mode-card { border:1px solid #E2E8F0; border-radius:12px; background:#FFFFFF;
                      overflow:hidden; }
      .lp-mode-visual { height:220px; background:#EFF6FF; border-bottom:1px solid #E2E8F0;
                        display:flex; align-items:center; justify-content:center; }
      .lp-mini-avatar { width:104px; height:104px; border-radius:50%; background:#D9E7F7;
                        border:7px solid white; display:grid; place-items:center; position:relative;
                        box-shadow:0 12px 28px rgba(16,42,86,.12); }
      .lp-mini-avatar:before { content:""; width:48px; height:58px; border-radius:50%;
                               background:#91A8C7; box-shadow:0 -14px 0 -4px #243C5A; }
      .lp-mode-mic { position:absolute; right:-4px; bottom:0; width:32px; height:32px;
                     border-radius:50%; background:#2563EB; color:white; display:grid;
                     place-items:center; border:4px solid white; }
      .lp-chat-preview { width:78%; background:white; border:1px solid #DEE7F3; border-radius:10px;
                         padding:16px; box-shadow:0 14px 28px rgba(16,42,86,.09); }
      .lp-chat-line { height:10px; border-radius:99px; background:#DDE7F5; margin:10px 0; }
      .lp-chat-line.blue { width:72%; background:#2563EB; margin-left:auto; }
      .lp-chat-line.gray { width:88%; }
      .lp-mode-body { padding:24px; }
      .lp-mode-body h3 { color:#102A56; font-size:21px; margin:0 0 8px; }
      .lp-mode-body p { color:#64748B; font-size:14px; line-height:1.65; min-height:70px; }
      .lp-highlights { display:flex; flex-wrap:wrap; gap:8px; }
      .lp-highlights span { background:#F3F7FC; color:#475569; border-radius:999px;
                            padding:7px 9px; font-size:11px; font-weight:700; }
      .lp-score-section { background:#EFF6FF; margin:0 calc(50% - 50vw); padding:84px calc(50vw - 50%); }
      .lp-score-layout { display:grid; grid-template-columns:.86fr 1.14fr; gap:48px; align-items:center; }
      .lp-score-layout .lp-heading-left p { color:#64748B; line-height:1.7; font-size:16px; }
      .lp-analytics { background:#FFFFFF; border:1px solid #DCE5F2; border-radius:14px;
                      padding:22px; box-shadow:0 18px 44px rgba(16,42,86,.10); }
      .lp-analytics-top { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-bottom:16px; }
      .lp-metric { border:1px solid #E2E8F0; border-radius:9px; padding:14px; }
      .lp-metric small { color:#64748B; font-size:11px; font-weight:800; }
      .lp-metric strong { display:block; color:#102A56; font-size:32px; margin-top:4px; }
      .lp-eval { border-top:1px solid #E8EEF6; padding:12px 2px; display:grid;
                 grid-template-columns:70px 1fr 44px; gap:10px; align-items:center; }
      .lp-eval b { color:#2563EB; font-size:12px; }
      .lp-eval span { color:#64748B; font-size:12px; line-height:1.45; }
      .lp-eval i { color:#172B4D; font-size:12px; font-style:normal; font-weight:800; text-align:right; }
      .lp-skill-row { display:flex; flex-wrap:wrap; gap:8px; padding-top:10px; }
      .lp-skill-row span { color:#475569; background:#F3F7FC; border:1px solid #E2E8F0;
                           border-radius:999px; padding:7px 9px; font-size:11px; }
      .lp-audience { display:grid; grid-template-columns:repeat(4,1fr); gap:16px; }
      .lp-audience-card { border:1px solid #E2E8F0; border-radius:10px; padding:22px 18px;
                          text-align:center; min-height:170px; }
      .lp-audience-icon { width:42px; height:42px; border-radius:50%; background:#EFF6FF;
                          color:#2563EB; display:grid; place-items:center; margin:0 auto 14px;
                          font-size:16px; font-weight:800; }
      .lp-audience-card h3 { color:#172B4D; font-size:16px; margin:0 0 8px; }
      .lp-audience-card p { color:#64748B; font-size:13px; line-height:1.55; margin:0; }
      .lp-cta { margin:18px calc(50% - 50vw) 0; padding:78px calc(50vw - 50%);
                background:#102A56; text-align:center; }
      .lp-cta h2 { color:#FFFFFF; font-size:42px; letter-spacing:-.03em; margin:0 0 14px; }
      .lp-cta p { color:#C8D7EC; max-width:680px; margin:0 auto 24px;
                  font-size:17px; line-height:1.65; }
      .lp-cta-note { color:#B9CAE2; margin-top:14px; font-size:12px; }
      .lp-footer { margin:0 calc(50% - 50vw); padding:48px calc(50vw - 50%) 28px;
                   border-top:1px solid #E2E8F0; }
      .lp-footer-grid { display:grid; grid-template-columns:1.5fr .5fr; gap:40px; }
      .lp-footer-desc { color:#64748B; max-width:430px; font-size:14px; line-height:1.65; margin:10px 0 0; }
      .lp-footer-links { display:flex; gap:18px; justify-content:flex-end; padding-top:8px; }
      .lp-footer-links a { color:#64748B; text-decoration:none; font-size:13px; font-weight:700; }
      .lp-footer-links a:hover { color:#2563EB; }
      .lp-copyright-wrap { margin:0 calc(50% - 50vw); padding:0 calc(50vw - 50%) 28px; }
      .lp-copyright { color:#94A3B8; border-top:1px solid #EDF2F7; padding-top:18px; font-size:12px; }
      .lp-button-anchor { display:inline-flex; align-items:center; justify-content:center;
                          min-height:46px; padding:0 18px; border-radius:8px;
                          text-decoration:none; font-weight:800; font-size:14px; }
      .lp-button-primary { background:#2563EB; color:#FFFFFF; }
      .lp-button-secondary { background:#FFFFFF; color:#2563EB; border:1px solid #2563EB; }
      @media (max-width: 1100px) {
        .lp-nav { gap:12px; }
        .lp-links { display:none; }
        .lp-mobile-links { display:flex; gap:18px; overflow-x:auto; padding:10px 0 4px;
                           white-space:nowrap; scrollbar-width:thin; }
        .lp-mobile-links a { color:#64748B; text-decoration:none; font-size:13px;
                             font-weight:700; flex:0 0 auto; }
        .lp-brand { font-size:15px; }
        .lp-logo { width:32px; height:32px; }
      }
      @media (max-width: 900px) {
        .lp-hero { grid-template-columns:1fr; padding-top:36px; }
        .lp-hero h1 { font-size:44px; }
        .lp-feature-grid, .lp-audience { grid-template-columns:repeat(2,1fr); }
        .lp-steps { grid-template-columns:repeat(2,1fr); row-gap:32px; }
        .lp-step:not(:last-child):after { display:none; }
        .lp-score-layout { grid-template-columns:1fr; }
      }
      @media (max-width: 640px) {
        .block-container { padding-left:14px; padding-right:14px; }
        .lp-nav { min-height:46px; gap:8px; }
        .lp-hero { min-height:auto; gap:30px; padding:28px 0 54px; }
        .lp-hero h1 { font-size:38px; }
        .lp-copy { font-size:16px; }
        .lp-trust { gap:12px; }
        .lp-interview { grid-template-columns:1fr; }
        .lp-avatar-panel { min-height:230px; }
        .lp-interview-copy { min-height:170px; }
        .lp-score-float { right:8px; bottom:-34px; width:165px; }
        .lp-benefits, .lp-feature-grid, .lp-mode-grid, .lp-audience,
        .lp-steps, .lp-footer-grid { grid-template-columns:1fr; }
        .lp-value, .lp-score-section { padding-top:58px; padding-bottom:58px; }
        .lp-value h2, .lp-section-title { font-size:32px; }
        .lp-content { padding:58px 0; }
        .lp-mode-body p { min-height:auto; }
        .lp-eval { grid-template-columns:58px 1fr 40px; }
        .lp-footer-links { justify-content:flex-start; flex-wrap:wrap; }
        .lp-cta h2 { font-size:34px; }
      }
    </style>
    """)

    header_left, header_login, header_demo = st.columns(
        [3, 1.5, 1.5], vertical_alignment="center"
    )
    with header_left:
        st.html("""
        <nav class="lp-nav" aria-label="Main navigation">
          <a class="lp-brand" href="#home"><span class="lp-logo">AI</span><span>AI Interviewer</span></a>
          <div class="lp-links">
            <a href="#home">Home</a>
            <a href="#features">Features</a>
            <a href="#how-it-works">How It Works</a>
            <a href="#about">About</a>
          </div>
        </nav>
        <nav class="lp-mobile-links" aria-label="Mobile navigation">
          <a href="#home">Home</a>
          <a href="#features">Features</a>
          <a href="#how-it-works">How It Works</a>
          <a href="#about">About</a>
        </nav>
        """)
    with header_login:
        login_label = "Dashboard" if is_authenticated else "Log in"
        login_icon = ":material/dashboard:" if is_authenticated else ":material/login:"
        if st.button(
            login_label,
            type="primary",
            icon=login_icon,
            key="lp_header_login",
            width="stretch"
        ):
            start_practising()
    with header_demo:
        if st.button(
            "Try Demo",
            icon=":material/play_arrow:",
            key="lp_header_demo",
            width="stretch"
        ):
            go_to_demo()

    st.html("""
    <section id="home" class="lp-section lp-hero">
      <div>
        <div class="lp-badge"><span class="lp-badge-dot"></span>AI-POWERED INTERVIEW PRACTICE</div>
        <h1>Your Next Interview.<br><span>Best Performance.</span></h1>
        <p class="lp-copy">Prepare for your dream job with personalised AI-powered interview practice.
        Upload your resume, answer real interview questions and discover exactly where you can improve.</p>
        <div class="lp-trust">
          <span><i class="lp-check">✓</i>Personalised Questions</span>
          <span><i class="lp-check">✓</i>Video &amp; Text Practice</span>
          <span><i class="lp-check">✓</i>Instant AI Feedback</span>
        </div>
      </div>
      <div class="lp-dashboard-wrap">
        <div class="lp-dashboard">
          <div class="lp-dashboard-bar">
            <div class="lp-dots"><i></i><i></i><i></i></div>
            <span class="lp-status">● Interview in progress</span>
          </div>
          <div class="lp-interview">
            <div class="lp-avatar-panel">
              <span class="lp-ai-tag">AI Interviewer</span>
              <div class="lp-avatar"><div class="lp-avatar-head"></div><span class="lp-mic">●</span></div>
            </div>
            <div class="lp-interview-copy">
              <div>
                <div class="lp-progress-label">Question 1 of 3</div>
                <div class="lp-progress"><i></i></div>
              </div>
              <div>
                <div class="lp-question">Can you explain a project you are most proud of?</div>
                <div class="lp-listening">Listening for your answer...</div>
              </div>
            </div>
          </div>
        </div>
        <div class="lp-score-float">
          <small>Interview Performance</small>
          <strong>82 <span>/ 100</span></strong>
          <div class="lp-score-bar"><i></i></div>
        </div>
      </div>
    </section>
    """)

    hero_left, hero_right = st.columns([1, 1])
    with hero_left:
        if st.button("Start Practising ->", type="primary", key="lp_hero_start", width="stretch"):
            start_practising()
    with hero_right:
        st.html('<a class="lp-button-anchor lp-button-secondary" href="#features" style="width:100%">Explore Features</a>')

    st.html("""
    <section class="lp-section lp-value">
      <h2>More Than Just Interview Practice.</h2>
      <p class="lp-value-copy">Knowing your resume is one thing. Explaining your skills confidently in an interview is another.
      AI Interviewer helps bridge that gap through personalised practice and actionable feedback.</p>
      <div class="lp-benefits">
        <div class="lp-benefit">
          <div class="lp-benefit-icon">01</div><h3>PRACTISE WITH PURPOSE</h3>
          <p>Get interview questions generated around your target role and the experience mentioned in your resume.</p>
        </div>
        <div class="lp-benefit">
          <div class="lp-benefit-icon">02</div><h3>DISCOVER YOUR GAPS</h3>
          <p>Understand what is missing from your answers and which skills could strengthen your professional profile.</p>
        </div>
        <div class="lp-benefit">
          <div class="lp-benefit-icon">03</div><h3>IMPROVE WITH DIRECTION</h3>
          <p>Receive personalised feedback and a practical project recommendation to help you prepare for your next opportunity.</p>
        </div>
      </div>
    </section>

    <section id="features" class="lp-section lp-content">
      <div class="lp-heading-center">
        <h2 class="lp-section-title">Everything You Need to Prepare Better.</h2>
        <p>An intelligent interview preparation experience built around your resume, your goals and your performance.</p>
      </div>
      <div class="lp-feature-grid">
        <article class="lp-feature-card"><div class="lp-feature-icon">R</div><h3>Resume-Based Personalisation</h3>
          <p>Upload your PDF resume and receive interview questions tailored to your experience, projects and target job role.</p></article>
        <article class="lp-feature-card"><div class="lp-feature-icon">V</div><h3>AI Video Interviewer</h3>
          <p>Practise speaking with an AI-powered video interviewer that asks questions and listens to your responses.</p></article>
        <article class="lp-feature-card"><div class="lp-feature-icon">T</div><h3>Text Interview Mode</h3>
          <p>Prefer typing? Practise the same personalised questions through an interactive text-based interview.</p></article>
        <article class="lp-feature-card"><div class="lp-feature-icon">E</div><h3>Intelligent Answer Evaluation</h3>
          <p>Get individual scores and detailed feedback based on the relevance, correctness and completeness of your answers.</p></article>
        <article class="lp-feature-card"><div class="lp-feature-icon">F</div><h3>Resume-Role Fit Analysis</h3>
          <p>Understand how well your existing skills and experience align with your selected job role.</p></article>
        <article class="lp-feature-card"><div class="lp-feature-icon">I</div><h3>Personalised Improvement Roadmap</h3>
          <p>Discover missing skills and receive a practical project recommendation to strengthen your resume.</p></article>
      </div>
    </section>

    <section id="how-it-works" class="lp-section lp-content">
      <div class="lp-heading-center">
        <h2 class="lp-section-title">Your Interview Preparation in Four Simple Steps.</h2>
        <p>Go from resume upload to actionable feedback through a simple guided experience.</p>
      </div>
      <div class="lp-steps">
        <div class="lp-step"><div class="lp-step-number">01</div><h3>ENTER YOUR DETAILS</h3>
          <p>Tell us your name and the job role you are preparing for.</p></div>
        <div class="lp-step"><div class="lp-step-number">02</div><h3>UPLOAD YOUR RESUME</h3>
          <p>Upload your PDF resume so the AI can understand your background and experience.</p></div>
        <div class="lp-step"><div class="lp-step-number">03</div><h3>TAKE YOUR INTERVIEW</h3>
          <p>Answer three personalised questions through video or text mode.</p></div>
        <div class="lp-step"><div class="lp-step-number">04</div><h3>GET YOUR SCORECARD</h3>
          <p>Review your performance, understand your gaps and receive recommendations for improvement.</p></div>
      </div>
    </section>

    <section class="lp-section lp-content">
      <div class="lp-heading-center">
        <h2 class="lp-section-title">Choose How You Want to Practise.</h2>
        <p>Prepare in the way that feels most comfortable to you.</p>
      </div>
      <div class="lp-mode-grid">
        <article class="lp-mode-card">
          <div class="lp-mode-visual"><div class="lp-mini-avatar"><span class="lp-mode-mic">●</span></div></div>
          <div class="lp-mode-body"><h3>Practise Face-to-Face with AI</h3>
            <p>Experience a realistic interview simulation with an AI video interviewer. Listen to questions and practise explaining your answers aloud.</p>
            <div class="lp-highlights"><span>AI-powered video interviewer</span><span>Spoken responses</span><span>Realistic interview practice</span></div>
          </div>
        </article>
        <article class="lp-mode-card">
          <div class="lp-mode-visual">
            <div class="lp-chat-preview">
              <div class="lp-chat-line gray"></div><div class="lp-chat-line blue"></div>
              <div class="lp-chat-line gray"></div><div class="lp-chat-line blue"></div>
            </div>
          </div>
          <div class="lp-mode-body"><h3>Practise at Your Own Pace</h3>
            <p>Prefer writing your responses? Answer personalised interview questions through a simple text interface.</p>
            <div class="lp-highlights"><span>Text-based responses</span><span>Same personalised questions</span><span>AI-powered answer evaluation</span></div>
          </div>
        </article>
      </div>
    </section>

    <section class="lp-section lp-score-section">
      <div class="lp-score-layout">
        <div class="lp-heading-left">
          <h2 class="lp-section-title">Know Your Strengths. Understand Your Gaps.</h2>
          <p>Your interview doesn't end when you finish answering. It ends with a clear understanding of how you performed and what you should improve next.</p>
        </div>
        <div class="lp-analytics">
          <div class="lp-analytics-top">
            <div class="lp-metric"><small>Overall Interview Score</small><strong>82 <span style="font-size:14px;color:#64748B">/ 100</span></strong></div>
            <div class="lp-metric"><small>Resume Fit</small><strong>85%</strong></div>
          </div>
          <div class="lp-eval"><b>Question 1</b><span>Good understanding of the fundamental concepts.</span><i>8/10</i></div>
          <div class="lp-eval"><b>Question 2</b><span>A relevant answer, but more practical examples would improve it.</span><i>7/10</i></div>
          <div class="lp-eval"><b>Question 3</b><span>Strong explanation with clear project-related details.</span><i>9/10</i></div>
          <div class="lp-skill-row"><span>SQL</span><span>Data Structures</span><span>API Integration</span></div>
        </div>
      </div>
    </section>

    <section id="about" class="lp-section lp-content">
      <div class="lp-heading-center">
        <h2 class="lp-section-title">Built for Every Career Journey.</h2>
      </div>
      <div class="lp-audience">
        <article class="lp-audience-card"><div class="lp-audience-icon">C</div><h3>College Students</h3>
          <p>Get comfortable with interviews before campus placements.</p></article>
        <article class="lp-audience-card"><div class="lp-audience-icon">G</div><h3>Fresh Graduates</h3>
          <p>Practise explaining your skills, projects and academic experience.</p></article>
        <article class="lp-audience-card"><div class="lp-audience-icon">I</div><h3>Internship Seekers</h3>
          <p>Prepare for internship interviews with role-specific questions.</p></article>
        <article class="lp-audience-card"><div class="lp-audience-icon">J</div><h3>Job Seekers</h3>
          <p>Identify skill gaps and improve your interview performance.</p></article>
      </div>
    </section>

    <section class="lp-section lp-cta">
      <h2>Your Next Opportunity Starts with Preparation.</h2>
      <p>Don't wait until interview day to discover what you need to improve. Start practising today and take control of your preparation.</p>
      <div class="lp-cta-note">Personalised practice. Meaningful feedback. Better preparation.</div>
    </section>
    """)

    cta_left, cta_right, cta_left2 = st.columns([1, 1, 1])
    with cta_right:
        if st.button("Start Your Interview ->", type="primary", key="lp_final_cta", width="stretch"):
            start_practising()

    st.html("""
    <footer class="lp-section lp-footer">
      <div class="lp-footer-grid">
        <div>
          <a class="lp-brand" href="#home"><span class="lp-logo">AI</span><span>AI Interviewer</span></a>
          <p class="lp-footer-desc">An AI-powered platform designed to help students and job seekers practise interviews and improve with confidence.</p>
        </div>
        <nav class="lp-footer-links" aria-label="Footer navigation">
          <a href="#home">Home</a><a href="#features">Features</a>
          <a href="#how-it-works">How It Works</a>
        </nav>
      </div>
    </footer>
    """)

    footer_action_left, footer_action_right = st.columns([5, 1])
    with footer_action_right:
        if st.button("Start Interview", key="lp_footer_start", type="primary", width="stretch"):
            start_practising()

    st.html("""
    <div class="lp-copyright-wrap">
      <div class="lp-copyright">© 2026 AI Interviewer. All rights reserved.</div>
    </div>
    """)

