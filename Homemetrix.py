import streamlit as st
import pandas as pd

# 1. إعدادات الصفحة
st.set_page_config(page_title="Home Matrix", layout="wide")

# 2. تنسيق الخطوط الكبيرة (CSS)
st.markdown("""
    <style>
    html, body, [class*="css"], .stMarkdown, p, div, label, input {
        font-size: 22px !important;
        font-family: 'Arial', sans-serif;
    }
    th, td { font-size: 20px !important; }
    .money-detail { font-size: 28px !important; color: #555; text-align: right; margin-bottom: 5px; }
    .total-style { font-size: 45px !important; font-weight: bold; color: #2E86C1; text-align: right; margin-top: 15px; }
    </style>
    """, unsafe_allow_html=True)

# 3. العناوين
st.markdown("<h1 style='text-align: center; color: #4CAF50; font-size: 60px;'>✨ صلي على الحبيب ✨</h1>", unsafe_allow_html=True)
st.markdown("<h2 style='text-align: center; font-size: 35px;'>🏗️ Home Matrix - الإصدار الاحترافي</h2>", unsafe_allow_html=True)
st.markdown("---")

# 4. القائمة الجانبية
st.sidebar.markdown("<h2 style='font-size: 25px;'>⚙️ إعدادات الأسعار</h2>", unsafe_allow_html=True)
price_meter = st.sidebar.number_input("سعر المتر المربع (جنيه)", value=0.0)
price_wood = st.sidebar.number_input("سعر قطعة الخشب (جنيه)", value=0.0)
wood_count = st.sidebar.number_input("عدد قطع الخشب", value=0.0)
gaps = st.sidebar.number_input("إجمالي الفراغات المخصومة (م²)", value=0.0)

# 5. مدخلات المقاسات (4 أعمدة)
col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.expander("🛏️ غرف النوم", expanded=True):
        b_w = st.number_input("طول حوائط النوم", value=0.0, key="bw")
        b_h = st.number_input("ارتفاع النوم", value=0.0, key="bh")
        b_cl = st.number_input("طول سقف النوم", value=0.0, key="bcl")
        b_cw = st.number_input("عرض سقف النوم", value=0.0, key="bcw")
        st.markdown("---")
        ki_w = st.number_input("طول حوائط الأطفال", value=0.0, key="kiw")
        ki_h = st.number_input("ارتفاع الأطفال", value=0.0, key="kih")
        ki_cl = st.number_input("طول سقف الأطفال", value=0.0, key="kicl")
        ki_cw = st.number_input("عرض سقف الأطفال", value=0.0, key="kicw")

with col2:
    with st.expander("🚪 غرف إضافية", expanded=True):
        extra_w = st.number_input("طول حوائط غرفة 3", value=0.0, key="exw")
        extra_h = st.number_input("ارتفاع غرفة 3", value=0.0, key="exh")
        extra_cl = st.number_input("طول سقف غرفة 3", value=0.0, key="excl")
        extra_cw = st.number_input("عرض سقف غرفة 3", value=0.0, key="excw")
        st.markdown("---")
        l_w = st.number_input("طول حوائط الصالة", value=0.0, key="lw")
        l_h = st.number_input("ارتفاع الصالة", value=0.0, key="lh")
        l_cl = st.number_input("طول سقف الصالة", value=0.0, key="lcl")
        l_cw = st.number_input("عرض سقف الصالة", value=0.0, key="lcw")

with col3:
    with st.expander("🚿 الخدمات (مطبخ وحمام)", expanded=True):
        k_w = st.number_input("طول حوائط المطبخ", value=0.0, key="kw")
        k_h = st.number_input("ارتفاع المطبخ", value=0.0, key="kh")
        k_cl = st.number_input("طول سقف المطبخ", value=0.0, key="kcl")
        k_cw = st.number_input("عرض سقف المطبخ", value=0.0, key="kcw")
        st.markdown("---")
        ba_w = st.number_input("طول حوائط الحمام", value=0.0, key="baw")
        ba_h = st.number_input("ارتفاع الحمام", value=0.0, key="bah")
        ba_cl = st.number_input("طول سقف الحمام", value=0.0, key="bacl")
        ba_cw = st.number_input("عرض سقف الحمام", value=0.0, key="bacw")

with col4:
    with st.expander("🪜 السلم والدربزين", expanded=True):
        s_w = st.number_input("طول حوائط السلم", value=0.0, key="sw")
        s_h = st.number_input("ارتفاع حوائط السلم", value=0.0, key="sh")
        st.markdown("---")
        s_cl_l = st.number_input("طول سقف السلم", value=0.0, key="scll")
        s_cl_w = st.number_input("عرض سقف السلم", value=0.0, key="sclw")
        st.markdown("---")
        h_cl = st.number_input("طول سقف الطرقة", value=0.0, key="hcl")
        h_cw = st.number_input("عرض سقف الطرقة", value=0.0, key="hcw")
        st.markdown("---")
        darb_l = st.number_input("طول الدربزين", value=0.0, key="darbl")
        darb_h = st.number_input("ارتفاع الدربزين", value=0.0, key="darbh")

# 6. الحسابات والنتائج
if st.button("عرض كشف الحساب النهائي 📄", use_container_width=True):
    res = []
    def add(label, val1, val2):
        if val1 > 0 and val2 > 0:
            area = val1 * val2
            res.append({"البند": label, "التفاصيل": f"{val1} × {val2}", "المساحة (م²)": round(area, 2)})

    add("حوائط النوم", b_w, b_h)
    add("سقف النوم", b_cl, b_cw)
    add("حوائط الأطفال", ki_w, ki_h)
    add("سقف الأطفال", ki_cl, ki_cw)
    add("حوائط غرفة 3", extra_w, extra_h)
    add("سقف غرفة 3", extra_cl, extra_cw)
    add("حوائط الصالة", l_w, l_h)
    add("سقف الصالة", l_cl, l_cw)
    add("حوائط المطبخ", k_w, k_h)
    add("سقف المطبخ", k_cl, k_cw)
    add("حوائط الحمام", ba_w, ba_h)
    add("سقف الحمام", ba_cl, ba_cw)
    add("حوائط السلم", s_w, s_h)
    add("سقف السلم", s_cl_l, s_cl_w)
    add("سقف الطرقة", h_cl, h_cw)
    add("الدربزين", darb_l, darb_h)

    # إضافة بند الفراغات في الجدول
    if gaps > 0:
        res.append({"البند": "⚠️ إجمالي الفراغات (خصم)", "التفاصيل": "مخصومات أبواب وشبابيك", "المساحة (م²)": -round(gaps, 2)})

    if res:
        st.markdown("<h2 style='text-align: right;'>📊 كشف المساحات التفصيلي</h2>", unsafe_allow_html=True)
        st.table(pd.DataFrame(res))

        total_a = sum(i["المساحة (م²)"] for i in res)
        net_m = total_a * price_meter
        wood_m = wood_count * price_wood
        
        st.divider()
        st.markdown("<h2 style='text-align: right;'>💰 تفاصيل الحساب المالي</h2>", unsafe_allow_html=True)
        
        # عرض الحسبة بالتفصيل (الأمتار في سعر المتر)
        st.markdown(f"<p class='money-detail'>✅ صافي المساحة: {total_a:,.2f} م²</p>", unsafe_allow_html=True)
        st.markdown(f"<p class='money-detail'>💵 حساب المصنعية: {total_a:,.2f} م² × {price_meter:,.2f} ج = {net_m:,.2f} ج.م</p>", unsafe_allow_html=True)
        
        # عرض حسبة الخشب (القطع في سعر القطعة)
        st.markdown(f"<p class='money-detail'>🪵 حساب الخشب: {wood_count:,.0f} قطعة × {price_wood:,.2f} ج = {wood_m:,.2f} ج.م</p>", unsafe_allow_html=True)
        
        st.markdown(f"<p class='total-style'>💰 الإجمالي الكلي: {net_m + wood_m:,.2f} ج.م</p>", unsafe_allow_html=True)
    else:
        st.warning("يرجى إدخال البيانات لعرض النتائج.")

# 7. التوقيع
st.markdown("<br><br><br><br><br><hr>", unsafe_allow_html=True)
st.markdown("<h2 style='text-align: left; color: #555555; font-style: italic; font-size: 35px;'>Eng: Youssef Nasser</h2>", unsafe_allow_html=True)