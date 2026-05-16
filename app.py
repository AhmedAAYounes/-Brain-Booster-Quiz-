import streamlit as st
import time
import random

# 1. إعدادات الصفحة
st.set_page_config(page_title="Brain Booster Trainer", page_icon="🧠", layout="centered")

# --- كود التنسيق المطور (دعم كامل لليمن إلى اليسار + حل مشكلة المود الداكن + ألوان متناسقة) ---
st.markdown("""
    <style>
    /* جعل الموقع كاملاً يدعم القراءة من اليمين إلى اليسار */
    .stApp {
        direction: rtl;
        text-align: right;
    }
    
    /* ضبط اتجاه النصوص داخل العناصر والقوائم */
    p, li, label, span, div {
        text-align: right !important;
        direction: rtl !important;
    }
    
    /* العناوين الرئيسية */
    .main-title {
        color: #89CFF0 !important;
        text-align: center !important;
        font-size: 45px !important;
        font-weight: 900 !important;
        margin-bottom: 10px !important;
    }
    
    .sub-title {
        color: #5DADE2 !important;
        text-align: center !important;
        font-size: 20px !important;
        font-weight: 500 !important;
        margin-bottom: 30px !important;
    }

    /* حل مشكلة المود الداكن: النصوص بداخل الكروت تتكيف مع الخلفية */
    .info-card {
        background-color: rgba(137, 207, 240, 0.15);
        padding: 20px;
        border-radius: 15px;
        border-right: 8px solid #89CFF0;
        margin-bottom: 20px;
        text-align: right;
        color: inherit !important; /* تجعل الخط يتغير تلقائياً حسب ثيم المستخدم */
    }
    
    .info-card strong, .info-card b {
        color: #5DADE2 !important;
    }

    /* تنسيق الزرار: موسطن، مقاس مناسب، نص أسود يتغير في الهوفر فقط */
    div.stButton {
        text-align: center;
    }
    div.stButton > button:first-child {
        background-color: #89CFF0 !important;
        color: #000000 !important; /* نص أسود ثابت */
        border: none;
        padding: 0px 30px !important;
        width: auto !important;
        min-width: 200px;
        border-radius: 20px;
        height: 3.5em !important;
        font-size: 18px !important;
        font-weight: 900 !important;
        margin: 20px auto !important;
    }
    
    div.stButton > button:hover {
        background-color: #5DADE2 !important;
        color: white !important; /* يقلب أبيض عند الهوفر للحركة التفاعلية */
    }

    /* ضبط اتجاه التابات */
    div[data-testid="stMarkdownContainer"] {
        text-align: right;
    }
    
    /* محاذاة النقاط والعلامات (Bullet Points) لتكون على اليمين بشكل صحيح */
    ul {
        list-style-position: inside !important;
        padding-right: 0px !important;
        text-align: right !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. العناوين الرئيسية
st.markdown('<p class="main-title">🧠 مدرب الذاكرة الذكي 🌟</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">تحدى عقلك، ابنِ تركيزك، واهزم النسيان</p>', unsafe_allow_html=True)
st.markdown("---")

# 3. الأقسام التفاعلية (Tabs)
tab1, tab2, tab3 = st.tabs(["📚 موسوعة الذاكرة", "🎮 تدريب عملي", "🛠️ خطة عملية لتحسين الذاكرة"])

# --- القسم الأول: موسوعة الذاكرة (معلومات مكثفة وعميقة) ---
with tab1:
    st.markdown("### 📖 حقائق علمية ونقاط حيوية عن الدماغ")
    
    st.markdown("<div class='info-card'><b>1. مرونة الدماغ العصبية (Neuroplasticity):</b><br>أثبتت الأبحاث الحديثة أن الدماغ ليس هيكلاً ثابتاً، بل يمكنه إعادة تشكيل شبكاته العصبية وبناء خلايا جديدة عند الاستمرار في ممارسة التمارين الذهنية وحل المشكلات المعقدة.</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='info-card'><b>2. ظاهرة منحنى النسيان (Forgetting Curve):</b><br>يفقد العقل البشري حوالي 70% من المعلومات الجديدة خلال 24 ساعة فقط إذا لم يتم تكرارها. الحل العملي هو تطبيق خوارزمية 'التكرار المتباعد' لتثبيت المعلومة قبل لحظة تلاشيها.</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='info-card'><b>3. الذاكرة العاملة مقابل الذاكرة طويلة المدى:</b><br>الذاكرة العاملة (Working Memory) تشبه ذاكرة الرام في الكمبيوتر، مساحتها مؤقتة وتستوعب من 4 إلى 7 عناصر فقط في نفس الوقت. التدريب المستمر يساعد في تشفير هذه البيانات ونقلها بسلاسة إلى الهارد ديسك العاصبي (الذاكرة طويلة المدى).</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='info-card'><b>4. تأثير قصر الذاكرة (Memory Palace):</b><br>إستراتيجية يونانية قديمة تعتمد على ربط الكلمات أو الأفكار بأماكن مألوفة داخل منزلك. عند تخيل السير في المنزل، يسترجع العقل الصور والبيانات المرتبطة بكل زاوية بكفاءة مذهلة.</div>", unsafe_allow_html=True)

# --- القسم الثاني: التدريب العملي (3 مستويات + 3 ألعاب مختلفة) ---
with tab2:
    st.markdown("### 🎮 الألعاب الذهنية التفاعلية")
    
    # اختيار اللعبة
    game_choice = st.selectbox("اختر اللعبة الافتراضية:", ["لعبة تذكر الأرقام السريعة", "لعبة المتتاليات الحسابية السريعة", "لعبة الكلمات المفقودة"])
    
    # اختيار مستوى الصعوبة
    level = st.radio("اختر مستوى الصعوبة:", ["مبتدئ (سهل)", "متوسط (تحدي)", "محترف (عميق)"], horizontal=True)
    
    st.markdown("---")
    
    # 1. لعبة تذكر الأرقام
    if game_choice == "لعبة تذكر الأرقام السريعة":
        st.write("💡 **فكرة اللعبة:** ستظهر لك أرقام وتختفي سريعاً، حاول كتابتها بالترتيب المظبوط.")
        
        # تحديد الإعدادات حسب المستوى
        count = 3 if "مبتدئ" in level else (5 if "متوسط" in level else 7)
        duration = 3 if "مبتدئ" in level else (2 if "متوسط" in level else 1)
        
        if f'game1_nums' not in st.session_state:
            st.session_state.game1_nums = [random.randint(10, 99) for _ in range(count)]
            
        if st.button("ابدأ اللعبة واعرض الأرقام"):
            placeholder = st.empty()
            nums_str = " - ".join(map(str, st.session_state.game1_nums))
            placeholder.markdown(f"<h2 style='text-align:center; color:#89CFF0;'>{nums_str}</h2>", unsafe_allow_html=True)
            time.sleep(duration)
            placeholder.empty()
            st.write("⏱️ انتهى الوقت! اكتب الأرقام الآن بفراغات بينها:")
            
        user_ans1 = st.text_input("أدخل الأرقام بالترتيب:")
        if st.button("التحقق من النتيجة"):
            correct_str = " ".join(map(str, st.session_state.game1_nums))
            if user_ans1.strip() == correct_str:
                st.success("🎉 إجابة عبقرية! ذاكرتك البصرية ممتازة.")
                st.balloons()
            else:
                st.error(f"❌ حاول مرة أخرى، الأرقام كانت: {correct_str}")
            del st.session_state.game1_nums # لإعادة التوليد تلقائياً المرة القادمة

    # 2. لعبة المتتاليات الحسابية
    elif game_choice == "لعبة المتتاليات الحسابية السريعة":
        st.write("💡 **فكرة اللعبة:** حل المسألة الرياضية التالية لتنشيط الفص الجبهي المسؤول عن التركيز.")
        
        if 'game2_quest' not in st.session_state:
            if "مبتدئ" in level:
                a, b = random.randint(5, 20), random.randint(5, 20)
                st.session_state.game2_quest = (f"{a} + {b}", a + b)
            elif "متوسط" in level:
                a, b, c = random.randint(10, 30), random.randint(5, 15), random.randint(2, 5)
                st.session_state.game2_quest = (f"({a} - {b}) × {c}", (a - b) * c)
            else:
                a, b, c = random.randint(20, 50), random.randint(11, 19), random.randint(6, 9)
                st.session_state.game2_quest = (f"({a} × {c}) + {b}", (a * c) + b)
                
        st.markdown(f"### المسألة: <span style='color:#89CFF0;'>{st.session_state.game2_quest[0]}</span>", unsafe_allow_html=True)
        user_ans2 = st.number_input("اكتب الناتج الصحيح هنا:", value=0)
        
        if st.button("تحقق من الحل الرياضي"):
            if user_ans2 == st.session_state.game2_quest[1]:
                st.success("🎉 حل رياضي سليم ومثالي! دقة تركيزك عالية.")
            else:
                st.error(f"❌ الإجابة الصحيحة هي: {st.session_state.game2_quest[1]}")
            del st.session_state.game2_quest

    # 3. لعبة الكلمات المفقودة
    elif game_choice == "لعبة الكلمات المفقودة":
        st.write("💡 **فكرة اللعبة:** اقرأ الجملة وسنخفيها بعد ثوانٍ، وعليك كتابة الكلمة المفقودة.")
        
        words_pool = [
            ("تكنولوجيا التعليم سلاح ذكي لتطوير المهارات", "التعليم"),
            ("الأمن السيبراني يحمي البيانات الرقمية من الاختراق", "السيبراني"),
            ("الذكاء الاصطناعي يعتمد على البيانات الضخمة", "الاصطناعي")
        ]
        
        if 'game3_pick' not in st.session_state:
            st.session_state.game3_pick = random.choice(words_pool)
            
        duration3 = 4 if "مبتدئ" in level else (2 if "متوسط" in level else 1)
        
        if st.button("عرض الجملة السحرية"):
            placeholder = st.empty()
            placeholder.markdown(f"<h3 style='text-align:center; color:#5DADE2;'>{st.session_state.game3_pick[0]}</h3>", unsafe_allow_html=True)
            time.sleep(duration3)
            placeholder.empty()
            st.write("⏱️ اختفت الجملة!")
            
        user_ans3 = st.text_input("ما هي الكلمة التي كانت موجودة في الجملة؟")
        if st.button("تحقق من الكلمة"):
            if user_ans3.strip() == st.session_state.game3_pick[1]:
                st.success("🎉 مذهل! استدعاء الذاكرة النصية عندك رائع.")
            else:
                st.error(f"❌ الكلمة الصحيحة المطلوبة كانت: {st.session_state.game3_pick[1]}")
            del st.session_state.game3_pick

# --- القسم الثالث: خطة عملية متكاملة (خانات إضافية وموسعة) ---
with tab3:
    st.markdown("### 🛠️ البروتوكول التطبيقي الشامل لهزيمة النسيان")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='info-card'><b>🍎 التغذية الذكية (Brain Foods):</b><br>احرص على إدخال أوميجا 3 (الموجود في عين الجمل والأسماك)، ومضادات الأكسدة مثل التوت والبروكلي، والكركم لحماية الخلايا العصبية من الأكسدة.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>😴 هندسة وعمق النوم:</b><br>أثناء النوم العميق، يقوم المخ بتشغيل نظام تنظيف للتخلص من البروتينات السامة وتثبيت الروابط العصبية. النوم من 7-8 ساعات ليلاً أساسي جداً.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>💧 مستويات الهيدرة (شرب الماء):</b><br>يتكون الدماغ من حوالي 75% من الماء. نقص الجفاف الخفيف يسبب تشتت فوري وضبابية ذهنية وضغف في الذاكرة قصيرة المدى.</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='info-card'><b>🧩 التحديات الذهنية المستمرة:</b><br>احرص على بناء مسارات عصبية جديدة دائماً عن طريق تعلم لغة جديدة، أو حفظ نصوص، أو التدرب على البرمجة، أو العزف على آلة موسيقية.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>🧘 إدارة هرمونات التوتر:</b><br>ارتفاع هرمون الكورتيزول الناتج عن الضغط المستمر يتلف خلايا منطقة 'الهيبوكامبس' (المسؤول الأول عن الذاكرة). مارس التأمل أو المشي.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>🏋️ الرياضة وتحسين تدفق الدم:</b><br>التمارين الهوائية كالمشي السريع والجرى تزيد من حجم الهيبوكامبس وتعمل على ضخ الأكسجين مباشرة لخلايا التفكير.</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📅 جدول خوارزمية المراجعة المتباعدة:")
    st.table({
        "المراجعة المطلوبة": ["المراجعة الأولى", "المراجعة الثانية", "المراجعة الثالثة", "المراجعة الرابعة"],
        "التوقيت المثالي بعد الحفظ": ["بعد ساعة واحدة", "بعد يوم واحد (24 ساعة)", "بعد أسبوع واحد", "بعد شهر واحد"],
        "الهدف التقني من الخطوة": ["تثبيت أولي للمعلومة", "منع الانهيار السريع للمنحنى", "نقل البيانات للذاكرة الطويلة", "تثبيت وتعميق نهائي"]
    })

# 4. التذييل
st.markdown("---")
st.caption("تم تطوير 'مدرب الذاكرة الذكي' كنموذج تفاعلي احترافي - تكنولوجيا التعليم 2026")
