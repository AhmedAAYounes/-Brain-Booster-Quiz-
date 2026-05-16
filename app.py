import streamlit as st
import time
import random

# 1. إعدادات الصفحة
st.set_page_config(page_title="Brain Booster Trainer", page_icon="🧠", layout="centered")

# --- كود التنسيق (ألوان بيبي بلو + نصوص موسطنة تماماً + دعم المود الداكن) ---
st.markdown("""
    <style>
    /* جعل محتوى الموقع كله متناسق وفي المنتصف */
    .stApp {
        align-items: center;
        direction: rtl;
    }
    
    /* توسيط جميع النصوص والقوائم والكروت في نص الشاشة */
    p, li, label, span, div, h3 {
        text-align: center !important;
        direction: rtl !important;
    }
    
    /* العنوان الرئيسي */
    .main-title {
        color: #89CFF0 !important;
        text-align: center !important;
        font-size: 45px !important;
        font-weight: 900 !important;
        margin-bottom: 10px !important;
    }
    
    /* العنوان الفرعي */
    .sub-title {
        color: #5DADE2 !important;
        text-align: center !important;
        font-size: 20px !important;
        font-weight: 500 !important;
        margin-bottom: 30px !important;
    }

    /* كروت المعلومات التكيفية مع المود الداكن والموسطنة */
    .info-card {
        background-color: rgba(137, 207, 240, 0.15);
        padding: 20px;
        border-radius: 15px;
        border-right: 8px solid #89CFF0;
        border-left: 8px solid #89CFF0; /* قفل الكارت من الناحيتين لشكل أشيك في النص */
        margin-bottom: 20px;
        text-align: center !important;
        color: inherit !important;
    }
    
    .info-card strong, .info-card b {
        color: #5DADE2 !important;
    }

    /* تنسيق الزراير: موسطنة، نص أسود ثابت، وتقلب أبيض في الهوفر */
    div.stButton {
        text-align: center;
    }
    div.stButton > button:first-child {
        background-color: #89CFF0 !important;
        color: #000000 !important;
        border: none;
        padding: 0px 30px !important;
        width: auto !important;
        min-width: 220px;
        border-radius: 20px;
        height: 3.5em !important;
        font-size: 18px !important;
        font-weight: 900 !important;
        margin: 15px auto !important;
        display: inline-block;
    }
    
    div.stButton > button:hover {
        background-color: #5DADE2 !important;
        color: white !important;
    }

    /* ضبط القوائم المنسدلة لتكون موسطنة */
    div[data-baseweb="select"] {
        text-align: center !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. العناوين الرئيسية
st.markdown('<p class="main-title">🧠 مدرب الذاكرة الذكي 🌟</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">تحدى عقلك، ابنِ تركيزك، واهزم النسيان</p>', unsafe_allow_html=True)
st.markdown("---")

# 3. الأقسام التفاعلية (Tabs)
tab1, tab2, tab3 = st.tabs(["📚 موسوعة الذاكرة", "🎮 تدريب عملي", "🛠️ خطة عملية لتحسين الذاكرة"])

# --- القسم الأول: موسوعة الذاكرة (موسطنة بالكامل) ---
with tab1:
    st.markdown("<h3 style='color: #5DADE2;'>📖 حقائق علمية ونقاط حيوية عن الدماغ</h3>", unsafe_allow_html=True)
    
    st.markdown("<div class='info-card'><b>1. مرونة الدماغ العصبية (Neuroplasticity):</b><br>أثبتت الأبحاث الحديثة أن الدماغ ليس هيكلاً ثابتاً، بل يمكنه إعادة تشكيل شبكاته العصبية وبناء خلايا جديدة عند الاستمرار في ممارسة التمارين الذهنية وحل المشكلات المعقدة.</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='info-card'><b>2. ظاهرة منحنى النسيان (Forgetting Curve):</b><br>يفقد العقل البشري حوالي 70% من المعلومات الجديدة خلال 24 ساعة فقط إذا لم يتم تكرارها. الحل العملي هو تطبيق خوارزمية 'التكرار المتباعد' لتثبيت المعلومة قبل لحظة تلاشيها.</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='info-card'><b>3. الذاكرة العاملة مقابل الذاكرة طويلة المدى:</b><br>الذاكرة العاملة (Working Memory) تشبه ذاكرة الرام في الكمبيوتر، مساحتها مؤقتة وتستوعب من 4 إلى 7 عناصر فقط في نفس الوقت. التدريب المستمر يساعد في تشفير هذه البيانات ونقلها بسلاسة إلى الهارد ديسك العاصبي (الذاكرة طويلة المدى).</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='info-card'><b>4. تأثير قصر الذاكرة (Memory Palace):</b><br>إستراتيجية يونانية قديمة تعتمد على ربط الكلمات أو الأفكار بأماكن مألوفة داخل منزلك. عند تخيل السير في المنزل، يسترجع العقل الصور والبيانات المرتبطة بكل زاوية بكفاءة مذهلة.</div>", unsafe_allow_html=True)

# --- القسم الثاني: التدريب العملي القوي (ألعاب غير محدودة + تحكم بالوقت) ---
with tab2:
    st.markdown("<h3 style='color: #5DADE2;'>🎮 الألعاب التفاعلية القوية وتحديات الذاكرة</h3>", unsafe_allow_html=True)
    
    # اختيار اللعبة
    game_choice = st.selectbox("اختر نوع التحدي الذاكري:", ["تحدي تذكر الأرقام اللانهائي", "تحدي تذكر الجمل الكاملة"])
    
    # اختيار مستوى الصعوبة
    level = st.radio("اختر مستوى الصعوبة لضبط حجم التحدي:", ["مبتدئ (سهل)", "متوسط (تحدي)", "محترف (عميق)"], horizontal=True)
    
    # تحديد وقت ظهور التحدي بالثواني
    display_time = st.slider("حدد عدد ثواني ظهور التحدي قبل الاختفاء:", min_value=1, max_value=10, value=3)
    
    st.markdown("---")
    
    # بنك الجمل التحدي للعبة الثانية
    sentences_pool = [
        "تكنولوجيا التعليم سلاح ذكي لتطوير مهارات الطلاب البرمجية",
        "الأمن السيبراني يحمي البيانات الرقمية الحساسة من الاختراق الخارجي",
        "الذكاء الاصطناعي التوليدي يعتمد بالكامل على جودة البيانات الضخمة",
        "مطور واجهة المستخدم يدمج الإبداع الفني مع مهارات الأكواد البرمجية",
        "إدارة قواعد البيانات السحابية تتطلب حماية وتشفير عالي الكفاءة",
        "مهندس الذكاء الاصطناعي يقوم بصياغة أوامر دقيقة للنماذج الذكية",
        "تصميم تجربة المستخدم يهدف لتسهيل رحلة العميل داخل التطبيق الرقمي",
        "المرونة العصبية تسمح للعقل البشري ببناء مسارات تفكير جديدة يومياً",
        "التكرار المتباعد يحمي الذاكرة من السقوط في منحنى النسيان السريع",
        "قصر الذاكرة هو أسلوب يوناني قديم لربط المعلومات بالخرائط المكانية"
    ]

    # --- 1. لعبة الأرقام غير المحدودة ---
    if game_choice == "تحدي تذكر الأرقام اللانهائي":
        st.write("💡 **فكرة اللعبة:** ستظهر لك أرقام عشوائية متتالية واضحة وتختفي تماماً حسب الثواني التي حددتها، تذكرها واكتبها بالترتيب.")
        
        # تحديد عدد الأرقام حسب المستوى
        num_count = 3 if "مبتدئ" in level else (5 if "متوسط" in level else 8)
        
        # توليد سؤال جديد أو الحفاظ على الحالي
        if 'current_numbers' not in st.session_state:
            st.session_state.current_numbers = [random.randint(10, 99) for _ in range(num_count)]
            
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            show_btn = st.button("ابدأ عرض الأرقام ⏱️")
        with col_btn2:
            if st.button("سؤال آخر 🔄"):
                st.session_state.current_numbers = [random.randint(10, 99) for _ in range(num_count)]
                st.rerun()
                
        if show_btn:
            placeholder = st.empty()
            nums_str = " - ".join(map(str, st.session_state.current_numbers))
            placeholder.markdown(f"<h1 style='text-align:center; color:#89CFF0; font-size:60px;'>{nums_str}</h1>", unsafe_allow_html=True)
            time.sleep(display_time)
            placeholder.empty()
            st.info("⏱️ انتهى الوقت! اكتب الأرقام الآن بفراغ (مسافة) بين كل رقمين:")
            
        user_ans1 = st.text_input("اكتب سلسلة الأرقام هنا بالترتيب:")
        
        if st.button("التحقق من النتيجة ✅"):
            correct_str = " ".join(map(str, st.session_state.current_numbers))
            if user_ans1.strip() == correct_str:
                st.success("🎉 أداء جبار وإجابة صحيحة 100%! ذاكرتك البصرية حديدية.")
                st.balloons()
            else:
                st.error(f"❌ للأسف الإجابة غير دقيقة. السلسلة الصحيحة كانت: {correct_str}")

    # --- 2. لعبة الجمل الكاملة ---
    elif game_choice == "تحدي تذكر الجمل الكاملة":
        st.write("💡 **فكرة اللعبة:** ستظهر لك جملة كاملة واحترافية، ركز فيها جيداً واكتبها بالكامل دون أي خطأ بعد اختفائها.")
        
        if 'current_sentence' not in st.session_state:
            st.session_state.current_sentence = random.choice(sentences_pool)
            
        col_btn3, col_btn4 = st.columns(2)
        with col_btn3:
            show_sentence_btn = st.button("ابدأ عرض الجملة ⏱️")
        with col_btn4:
            if st.button("جملة أخرى 🔄"):
                st.session_state.current_sentence = random.choice(sentences_pool)
                st.rerun()
                
        if show_sentence_btn:
            placeholder = st.empty()
            placeholder.markdown(f"<div style='background-color:rgba(137, 207, 240, 0.1); padding:15px; border-radius:10px;'><h3 style='text-align:center; color:#5DADE2;'>{st.session_state.current_sentence}</h3></div>", unsafe_allow_html=True)
            time.sleep(display_time)
            placeholder.empty()
            st.info("⏱️ اختفت الجملة السحرية! اكتبها الآن بالكامل وبنفس الحروف:")
            
        user_ans2 = st.text_input("اكتب الجملة الكاملة هنا:")
        
        if st.button("التحقق من الجملة ✅"):
            if user_ans2.strip() == st.session_state.current_sentence:
                st.success("🎉 عبقري! استدعاء الذاكرة النصية والتركيز عندك في أعلى مستوياته.")
                st.balloons()
            else:
                st.error(f"❌ هناك اختلاف في الحروف أو الكلمات. الجملة الأصلية كانت:\n\n ({st.session_state.current_sentence})")

# --- القسم الثالث: خطة عملية متكاملة (موسطنة بالكامل) ---
with tab3:
    st.markdown("<h3 style='color: #5DADE2;'>🛠️ البروتوكول التطبيقي الشامل لهزيمة النسيان</h3>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='info-card'><b>🍎 التغذية الذكية (Brain Foods):</b><br>احرص على إدخال أوميجا 3 (الموجود في عين الجمل والأسماك)، ومضادات الأكسدة مثل التوت والبروكلي، والكركم لحماية الخلايا العصبية من الأكسدة.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>😴 هندسة وعمق النوم:</b><br>أثناء النوم العميق، يقوم المخ بتشغيل نظام تنظيف للتخلص من البروتينات السامة وتثبيت الروابط العصبية. النوم من 7-8 ساعات ليلاً أساسي جداً.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>💧 مستويات الهيدرة (شرب الماء):</b><br>يتكون الدماغ من حوالي 75% من الماء. نقص الجفاف الخفيف يسبب تشتت فوري وضبابية ذهنية وضعف في الذاكرة قصيرة المدى.</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='info-card'><b>🧩 التحديات الذهنية المستمرة:</b><br>احرص على بناء مسارات عصبية جديدة دائماً عن طريق تعلم لغة جديدة، أو حفظ نصوص، أو التدرب على البرمجة، أو العزف على آلة موسيقية.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>🧘 إدارة هرمونات التوتر:</b><br>ارتفاع هرمون الكورتيزول الناتج عن الضغط المستمر يتلف خلايا منطقة 'الهيبوكامبس' (المسؤول الأول عن الذاكرة). مارس التأمل أو المشي.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>🏋️ الرياضة وتحسين تدفق الدم:</b><br>التمارين الهوائية كالمشي السريع والجري تزيد من حجم الهيبوكامبس وتعمل على ضخ الأكسجين مباشرة لخلايا التفكير.</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<h3 style='color: #89CFF0; text-align: center;'>📅 جدول خوارزمية المراجعة المتباعدة:</h3>", unsafe_allow_html=True)
    st.table({
        "المراجعة المطلوبة": ["المراجعة الأولى", "المراجعة الثانية", "المراجعة الثالثة", "المراجعة الرابعة"],
        "التوقيت المثالي بعد الحفظ": ["بعد ساعة واحدة", "بعد يوم واحد (24 ساعة)", "بعد أسبوع واحد", "بعد شهر واحد"],
        "الهدف التقني من الخطوة": ["تثبيت أولي للمعلومة", "منع الانهيار السريع للمنحنى", "نقل البيانات للذاكرة الطويلة", "تثبيت وتعميق نهائي"]
    })

# 4. التذييل
st.markdown("---")
st.caption("تم تطوير 'مدرب الذاكرة الذكي' كنموذج تفاعلي متقدم لطلاب تكنولوجيا التعليم - 2026")
