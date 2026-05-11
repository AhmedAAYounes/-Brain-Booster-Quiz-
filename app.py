import streamlit as st
import time
import random

# 1. إعدادات الصفحة
st.set_page_config(page_title="Brain Booster Trainer", page_icon="🧠", layout="centered")

# --- كود التنسيق (بيبي بلو + عناصر موسطنة + زرار كبير بنص أسود) ---
st.markdown("""
    <style>
    .stApp { align-items: center; }
    
    .main-title {
        color: #89CFF0 !important;
        text-align: center;
        font-size: 55px !important;
        font-weight: 900 !important;
        margin-bottom: 10px !important;
    }
    
    .sub-title {
        color: #5DADE2 !important;
        text-align: center;
        font-size: 24px !important;
        font-weight: 500 !important;
        margin-bottom: 30px !important;
    }

    /* تنسيق الزرار: ضخم + نص أسود + موسطن */
    div.stButton > button:first-child {
        background-color: #89CFF0 !important;
        color: #000000 !important;
        border: none;
        width: 70% !important;
        display: block;
        margin: 20px auto !important;
        border-radius: 20px;
        height: 4em !important;
        font-size: 20px !important;
        font-weight: 900 !important;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    }
    
    div.stButton > button:hover {
        background-color: #5DADE2 !important;
        color: white !important;
    }

    /* كروت المعلومات */
    .info-card {
        background-color: #F0F8FF;
        padding: 20px;
        border-radius: 15px;
        border-right: 8px solid #89CFF0;
        margin-bottom: 20px;
        text-align: right;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. العناوين الرئيسية
st.markdown('<p class="main-title">🧠 مدرب الذاكرة الذكي 🌟</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">تحدى عقلك، ابنِ تركيزك، واهزم النسيان</p>', unsafe_allow_html=True)
st.markdown("---")

# 3. الأقسام التفاعلية (Tabs)
tab1, tab2, tab3 = st.tabs(["📚 موسوعة الذاكرة", "🎮 تدريب عملي", "🛠️ حلول وتوصيات"])

# --- القسم الأول: معلومات عميقة ومنظمة ---
with tab1:
    st.markdown("### 📖 حقائق علمية عن دماغك")
    
    with st.expander("🔍 ما هو منحنى النسيان (Forgetting Curve)؟"):
        st.write("""
        العالم 'هيرمان إبنجهاوس' أثبت أن الإنسان ينسى **70%** مما يتعلمه خلال أول 24 ساعة إذا لم يقم بمراجعته. 
        الحل هو **التكرار المتباعد** الذي نستخدمه في هذا البرنامج.
        """)
        
    with st.expander("💡 تقنية قصر الذاكرة (Memory Palace)"):
        st.write("""
        هي استراتيجية استخدمها الإغريق قديماً، تعتمد على ربط المعلومات التي تريد حفظها بأماكن حقيقية تعرفها في منزلك. 
        عندما تتخيل غرفتك، ستتذكر المعلومة المرتبطة بكل ركن.
        """)

    st.markdown("<div class='info-card'><b>نصيحة ذهبية:</b> الذاكرة ليست مخزناً، بل هي 'عضلة'. كلما دربتها على الاسترجاع النشط (Active Recall)، كلما أصبحت أقوى وأسرع.</div>", unsafe_allow_html=True)

# --- القسم الثاني: التدريب العملي (Quiz تفاعلي) ---
with tab2:
    st.markdown("### 🎮 اختبار الذاكرة السريع")
    st.write("سنعرض عليك 5 أرقام لمدة ثانيتين، حاول تذكرهم بالترتيب!")

    if 'target_numbers' not in st.session_state:
        st.session_state.target_numbers = [random.randint(10, 99) for _ in range(5)]
    
    if st.button("إظهار الأرقام الآن"):
        placeholder = st.empty()
        nums_str = " - ".join(map(str, st.session_state.target_numbers))
        placeholder.markdown(f"<h1 style='text-align:center; color:#89CFF0;'>{nums_str}</h1>", unsafe_allow_html=True)
        time.sleep(2)
        placeholder.empty()
        st.write("⏱️ انتهى الوقت! اكتب الأرقام الآن:")

    user_input = st.text_input("أدخل الأرقام بالترتيب (مثال: 10 20 30...)")
    
    if st.button("تحقق من إجابتي"):
        correct_str = " ".join(map(str, st.session_state.target_numbers))
        if user_input.strip() == correct_str:
            st.balloons()
            st.success("🎉 مذهل! ذاكرتك البصرية قوية جداً.")
        else:
            st.error(f"❌ للأسف، الأرقام كانت: {correct_str}")
        # تغيير الأرقام للمرة القادمة
        st.session_state.target_numbers = [random.randint(10, 99) for _ in range(5)]

# --- القسم الثالث: حلول عميقة وعملية ---
with tab3:
    st.markdown("### 🛠️ خطة عملية لتحسين الذاكرة")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='info-card'><b>🍎 نظام التغذية:</b><br>اهتم بالأوميجا 3 (عين الجمل، الأسماك) والبروكلي والكركم. هذه الأطعمة تسمى 'Brain Foods'.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>😴 جودة النوم:</b><br>الدماغ ينظف نفسه من السموم أثناء النوم العميق فقط. 7 ساعات يومياً هي الحد الأدنى.</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='info-card'><b>🧩 التمارين الذهنية:</b><br>حل السودوكو، تعلم لغة جديدة، أو العزف على آلة. هذه الأنشطة تبني خلايا عصبية جديدة.</div>", unsafe_allow_html=True)
        st.markdown("<div class='info-card'><b>🧘 تقليل التوتر:</b><br>الكورتيزول (هرمون التوتر) يقتل خلايا الذاكرة في منطقة 'الهيبوكامبس'.</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📅 جدول مقترح للمراجعة:")
    st.table({
        "المراجعة": ["الأولى", "الثانية", "الثالثة", "الرابعة"],
        "التوقيت": ["بعد ساعة واحدة", "بعد يوم واحد", "بعد أسبوع", "بعد شهر واحد"],
        "الهدف": ["تثبيت المعلومة", "منع الانهيار", "نقل للذاكرة طويلة الأمد", "تثبيت نهائي"]
    })

# 4. التذييل
st.markdown("---")
st.caption("تم تطوير 'مدرب الذاكرة الذكي' كنموذج تفاعلي لطلاب تكنولوجيا التعليم - 2026")
