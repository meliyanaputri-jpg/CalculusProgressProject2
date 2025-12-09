import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from sympy import symbols, diff, latex, solve

# ==================== KONFIGURASI HALAMAN ====================
st.set_page_config(
    page_title="Mathematical Function & Optimization WebApp",
    page_icon="📊",
    layout="wide"
)

# ==================== CUSTOM UI/UX (BABY BLUE + BABY YELLOW) ====================
st.markdown("""
    <style>
        /* Background gradient */
        .stApp {
            background: linear-gradient(135deg, #D6EAF8 40%, #FCF3CF 100%);
        }

        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #FCF3CF !important;
        }

        /* Card / Info Box */
        .stAlert {
            border-radius: 10px !important;
        }

        /* Headers */
        h1, h2, h3, h4 {
            color: #154360 !important;
            font-family: 'Segoe UI', sans-serif !important;
        }

        /* Text in general */
        p, span, label {
            font-family: 'Segoe UI', sans-serif !important;
        }

        .css-18e3th9 {
            font-family: 'Segoe UI', sans-serif !important;
        }

        /* Buttons */
        button[kind="primary"] {
            background-color: #85C1E9 !important;
            color: black !important;
            border-radius: 10px !important;
            border: none !important;
        }
        button:hover {
            background-color: #AED6F1 !important;
        }

        /* Input box */
        .stTextInput>div>div>input,
        .stNumberInput>div>div>input {
            background-color: #ffffff !important;
            border-radius: 8px;
        }

    </style>
""", unsafe_allow_html=True)

# ==================== FUNGSI BANTU ====================
def parse_function(func_str):
    """Mengubah string fungsi menjadi ekspresi sympy"""
    try:
        x = sp.symbols('x')
        # Preprocessing input
        func_str = func_str.strip()
        func_str = func_str.replace('^', '')  # Convert ^ to **
        func_str = func_str.replace(' ', '')    # Remove spaces
        
        # Handle common functions
        func_str = func_str.replace('sin', 'sp.sin')
        func_str = func_str.replace('cos', 'sp.cos') 
        func_str = func_str.replace('exp', 'sp.exp')
        func_str = func_str.replace('log', 'sp.log')
        func_str = func_str.replace('sqrt', 'sp.sqrt')
        func_str = func_str.replace('tan', 'sp.tan')
        
        # Parse menggunakan eval dengan namespace aman
        safe_dict = {
            'x': x,
            'sp': sp,
            'sin': sp.sin,
            'cos': sp.cos,
            'tan': sp.tan,
            'exp': sp.exp,
            'log': sp.log,
            'sqrt': sp.sqrt,
            'pi': sp.pi,
            'e': sp.E
        }
        
        func = eval(func_str, {"builtins": None}, safe_dict)
        return func, x
        
    except Exception as e:
        st.error(f"Error parsing: {e}")
        return None, None

def plot_function(func, x_sym, x_range=(-10, 10), title="Function Plot"):
    """Membuat plot fungsi matematika dengan error handling"""
    try:
        x_vals = np.linspace(x_range[0], x_range[1], 400)
        
        # Convert sympy function to numpy function
        func_numpy = sp.lambdify(x_sym, func, 'numpy')
        y_vals = func_numpy(x_vals)
        
        # Handle NaN or inf values
        y_vals = np.nan_to_num(y_vals, nan=0.0, posinf=10, neginf=-10)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(x_vals, y_vals, 'b-', linewidth=2, label=f'f(x)')
        ax.set_xlabel('x')
        ax.set_ylabel('f(x)')
        ax.set_title(title)
        ax.grid(True, alpha=0.3)
        ax.legend()
        ax.set_xlim(x_range)
        
        return fig
        
    except Exception as e:
        # Fallback plot jika error
        st.error(f"Error dalam plotting: {e}")
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.text(0.5, 0.5, f"Error: {e}", ha='center', va='center', transform=ax.transAxes)
        ax.set_title("Plot Error")
        return fig

# ==================== HALAMAN 1: ANGGOTA TIM ====================
def show_team_page():
    st.title("👥 Anggota Tim")
    st.markdown("---")
    
    st.success("🦸‍♂ Group Members")
    
    # Row 1: 2 anggota
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🧠 Meliyana Putri")
        st.image(
            "https://i.imgur.com/lnOeJRE.jpeg",
            width=150,
            caption="Project Manager"
        )
        st.write("ID: 004202505037")
        st.write("Peran: Project Leader")
        st.info("""
        Kontribusi:
        - Determine the main concept and workflow of Streamlit multi-page web app.
        - Design the main display (UI) to be more attractive
        - Organize the final report in an MS Word file and collect tasks.
        """)
    
    with col2:
        st.markdown("### 🎨 Atika Aulia Zahra")
        st.image(
            "https://i.imgur.com/juUmv7y.jpeg",
            width=150,
            caption="UI/UX Designer"
        )
        st.write("ID: 004202505059")
        st.write("Peran: UI/UX Designer")
        st.info("""
        Kontribusi:
        - Compiling derivative theory material (derivative) and optimization.
        - ⁠Give input to the web app UI display.
⁠        - Compile examples of optimization stories (area, circumference, volume, and profit).

        """)
    
    # Row 2: 2 anggota
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown("### 🔢 M. Dimas Rizky")
        st.image(
            "https://i.imgur.com/uwg6hgR.jpeg",
            width=150,
            caption="Backend Developer"
        )
        st.write("ID: 004202505050")
        st.write("Peran: Backend Developer")
        st.info("""
        Kontribusi:
        - Help the upload process to GitHub and integration with Streamlit Cloud.
        - Manage the deployment process to Streamlit Community Cloud.
        - ⁠Doing debugging and testing web apps.
        """)
    

# ==================== HALAMAN 2: VISUALISASI FUNGSI ====================
def show_function_page():
    st.title("📈 Visualisasi Fungsi & Turunan")
    st.markdown("---")
    
    st.info("💡 Contoh fungsi yang bisa dicoba: x*2, x3 - 3*x*2 + 2, sin(x), exp(x), log(x+1)")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Input Fungsi")
        func_input = st.text_input(
            "Masukkan fungsi f(x):",
            value="x**2",
            help="Gunakan x sebagai variabel. Contoh: x**2 + 2*x + 1"
        )
    
    with col2:
        st.subheader("Rentang Plot")
        x_min = st.number_input("x minimum", value=-5.0)
        x_max = st.number_input("x maksimum", value=5.0)
    
    if func_input:
        with st.spinner("Memproses fungsi..."):
            func, x = parse_function(func_input)
            
            if func is not None:
                # Display function
                st.subheader("🎯 Fungsi Matematika")
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write("Format Mudah Dibaca:")
                    st.code(f"f(x) = {sp.pretty(func)}")
                
                with col2:
                    st.write("Format LaTeX:")
                    st.latex(f"f(x) = {sp.latex(func)}")
                
                # Plot original function
                st.subheader("📊 Plot Fungsi Asli")
                try:
                    fig_original = plot_function(func, x, (x_min, x_max), f"Fungsi: {func_input}")
                    st.pyplot(fig_original)
                except Exception as e:
                    st.error(f"Error plotting fungsi: {e}")
                
                # Calculate derivative
                st.subheader("🧮 Kalkulasi Turunan")
                try:
                    derivative = sp.diff(func, x)
                    
                    st.write("Turunan Fungsi:")
                    st.code(f"f'(x) = {sp.pretty(derivative)}")
                    st.latex(f"f'(x) = {sp.latex(derivative)}")
                    
                    # Plot derivative
                    st.subheader("📈 Plot Fungsi Turunan")
                    fig_derivative = plot_function(derivative, x, (x_min, x_max), f"Turunan: {sp.pretty(derivative)}")
                    st.pyplot(fig_derivative)
                    
                except Exception as e:
                    st.error(f"Error menghitung turunan: {e}")
                
            else:
                st.error("❌ Tidak dapat memproses fungsi. Pastikan format benar!")
                st.info("""
                Contoh format yang benar:
                - x**2 + 2*x + 1
                - x*3 - 3*x*2 + 2*x
                - sin(x)
                - exp(x)
                - log(x+1)
                - sqrt(x)
                """)

# ==================== HALAMAN 3: SOAL CERITA OPTIMISASI ====================
def show_optimization_page():

    st.title("🎯 Penyelesaian Soal Cerita Optimisasi (Area, Perimeter, Volume, Profit)")
    st.markdown("---")
    st.write("Ketik soal cerita Anda (misalnya kotak tanpa tutup, luas maksimum, pagar, profit).")

    story = st.text_area("✏️ Ketik Soal Cerita di sini", height=180, 
                         placeholder="Contoh:\nSebuah kotak tanpa tutup dibuat dari karton berukuran 20 cm × 30 cm. Tentukan ukuran potongan sudut agar volume maksimum.")

    if st.button("🚀 Proses Soal Cerita"):

        if len(story.strip()) == 0:
            st.error("Masukkan soal ceritanya dulu.")
            return
        
        story_lower = story.lower()

        # ======================================================
        # 1. DETEKSI JENIS MASALAH DARI CERITA
        # ======================================================
        problem_type = None

        if "kotak" in story_lower and "tanpa tutup" in story_lower:
            problem_type = "volume-kotak"

        elif "keliling" in story_lower:
            problem_type = "luas-keliling"

        elif "pagar" in story_lower:
            problem_type = "area-pagar"

        elif "profit" in story_lower or "keuntungan" in story_lower or "harga" in story_lower:
            problem_type = "profit-linear"

        else:
            st.error("❌ Maaf, tipe cerita tidak dikenali. Gunakan kata kunci seperti: kotak tanpa tutup, keliling, pagar, profit.")
            return

        st.success(f"Tipe soal terdeteksi: **{problem_type}**")

        # ======================================================
        # 2. SUSUN FUNGSI TUJUAN BERDASARKAN TEMPLATE CERITA
        # ======================================================
        x = sp.symbols("x")

        if problem_type == "volume-kotak":
            # cari angka ukuran papan dari cerita
            import re
            dims = re.findall(r"(\d+)\s*cm", story_lower)
            if len(dims) >= 2:
                a = float(dims[0])
                b = float(dims[1])
            else:
                a, b = 20, 30  # default

            func = x * (a - 2*x) * (b - 2*x)
            domain_min, domain_max = 0, min(a, b) / 2

            explanation = f"Model: Volume = x({a}-2x)({b}-2x)"

        elif problem_type == "luas-keliling":
            # cari keliling
            import re
            num = re.findall(r"(\d+)\s*m", story_lower)
            if len(num) >= 1:
                kel = float(num[0])
            else:
                kel = 100

            # 2(p + l) = kel → l = kel/2 - x
            func = x * ((kel/2) - x)
            domain_min, domain_max = 0, kel/2
            explanation = f"Model: Area = x({kel/2}-x)"

        elif problem_type == "area-pagar":
            import re
            num = re.findall(r"(\d+)\s*m", story_lower)
            if len(num) >= 1:
                pagar = float(num[0])
            else:
                pagar = 200

            func = x * ((pagar/2) - x)
            domain_min, domain_max = 0, pagar/2
            explanation = f"Model: Area = x({pagar/2}-x)"

        elif problem_type == "profit-linear":
            # Model default: p(x) = 100 - 0.5x, cost = 100 + 10x
            func = x*(100 - 0.5*x) - (100 + 10*x)
            domain_min, domain_max = 0, 200
            explanation = "Model default profit: x(100 - 0.5x) - (100 + 10x)"

        # ======================================================
        # 3. TURUNAN + TITIK KRITIS
        # ======================================================
        derivative = sp.diff(func, x)
        crit_points = sp.solve(derivative, x)

        valid = []
        for cp in crit_points:
            try:
                cp_float = float(cp)
                if domain_min < cp_float < domain_max:
                    valid.append(cp_float)
            except:
                pass

        # boundary
        candidates = valid + [domain_min + 1e-6, domain_max - 1e-6]
        func_num = sp.lambdify(x, func, "numpy")
        vals = [(c, func_num(c)) for c in candidates]

        best = max(vals, key=lambda t: t[1])

        # ======================================================
        # 4. TAMPILKAN HASIL
        # ======================================================
        st.subheader("📘 Model Matematika dari Cerita")
        st.write(explanation)
        st.latex(f"f(x) = {sp.latex(func)}")

        st.subheader("📈 Turunan")
        st.latex(f"f'(x) = {sp.latex(derivative)}")

        st.subheader("📍 Titik Kritis")
        if valid:
            for v in valid:
                st.code(f"x = {v:.4f}")
        else:
            st.warning("Tidak ada titik kritis di dalam domain.")

        st.subheader("✨ Solusi Optimal")
        st.success(f"x* = {best[0]:.4f}")
        st.success(f"f(x*) = {best[1]:.4f}")

        # ======================================================
        # 5. PLOT
        # ======================================================
        st.subheader("📊 Grafik Fungsi")

        import numpy as np
        xs = np.linspace(domain_min, domain_max, 400)
        ys = func_num(xs)

        plt.figure(figsize=(8,4))
        plt.plot(xs, ys)
        plt.scatter(best[0], best[1], color="red")
        plt.grid()
        st.pyplot(plt)


# ==================== MAIN APP ROUTING ====================
st.sidebar.title("🧭 Navigasi")
page = st.sidebar.radio(
    "Pilih Halaman:",
    ["Anggota Tim", "Visualisasi Fungsi", "Penyelesaian Optimisasi"]
)

st.sidebar.markdown("---")
st.sidebar.info(
    """
    Aplikasi Web Matematika
    
    Fitur:
    • Visualisasi fungsi
    • Kalkulasi turunan  
    • Penyelesaian optimisasi
    • Plot interaktif
    
    Teknologi:
    Python + Streamlit + SymPy
    """
)

if page == "Anggota Tim":
    show_team_page()
elif page == "Visualisasi Fungsi":
    show_function_page()
else:
    show_optimization_page()