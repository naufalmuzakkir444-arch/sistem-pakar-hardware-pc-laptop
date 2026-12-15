import streamlit as st
from inference_engine import ForwardChainingEngine

st.set_page_config(page_title="Sistem Pakar Hardware & Booting PC", page_icon="💻", layout="wide")

engine = ForwardChainingEngine("rules.json")

st.title("💻 Sistem Pakar Diagnosis Kerusakan Hardware & Booting Laptop/PC")
st.caption(f"Metode Inferensi: **{engine.kb['metadata']['metode']}** | Resolusi Konflik: **{engine.kb['metadata']['strategi_resolusi_konflik']}**")

tab1, tab2, tab3 = st.tabs(["🔍 Konsultasi Diagnosis", "📚 Basis Pengetahuan (Rules)", "➕ Tambah Aturan"])

# --- TAB 1: KONSULTASI ---
with tab1:
    st.subheader("Pilih Gejala yang Dialami Perangkat")
    st.info("Centang gejala yang sesuai. Klik tombol **❓ Alasan Pertanyaan (WHY)** jika ingin mengetahui mengapa gejala tersebut ditanyakan.")

    fakta_terpilih = []
    cols = st.columns(2)
    fakta_items = list(engine.kb["fakta"].items())

    for idx, (kode, detail) in enumerate(fakta_items):
        with cols[idx % 2]:
            if st.checkbox(f"**[{kode}]** {detail['pertanyaan']}", key=f"chk_{kode}"):
                fakta_terpilih.append(kode)
            with st.expander(f"❓ WHY ({kode})"):
                st.write(detail["why"])

    st.divider()
    if st.button("🚀 Proses Diagnosis", type="primary", use_container_width=True):
        if not fakta_terpilih:
            st.warning("Silakan pilih minimal satu gejala terlebih dahulu.")
        else:
            hasil = engine.jalankan_inferensi(fakta_terpilih)

            st.subheader("📋 Hasil Analisis Sistem Pakar")

            # Tampilkan Kesimpulan Akhir
            if hasil["kesimpulan_akhir"]:
                for diag in hasil["kesimpulan_akhir"]:
                    st.success(f"### 🎯 Diagnosis: [{diag['kode']}] {diag['nama']}\n**Saran Penanganan:** {diag['saran']}")
            else:
                st.warning("Belum ditemukan kesimpulan akhir yang pasti dari kombinasi gejala tersebut. Coba periksa gejala tambahan lainnya.")

            # Tampilkan Kesimpulan Antara (Multi-step bukti)
            if hasil["kesimpulan_antara"]:
                st.markdown("#### 🔗 Kesimpulan Antara (Intermediate Conclusions)")
                for ka in hasil["kesimpulan_antara"]:
                    st.info(f"**[{ka['kode']}]** {ka['nama']}")

            # Fasilitas Penjelasan HOW
            st.markdown("#### 🧠 Fasilitas Penjelasan (HOW — Penelusuran Aturan)")
            if hasil["jejak_how"]:
                for step_idx, rule in enumerate(hasil["jejak_how"], start=1):
                    premis_parts = []
                    if rule["if_all"]:
                        premis_parts.append(" AND ".join(rule["if_all"]))
                    if rule["if_any"]:
                        premis_parts.append("(" + " OR ".join(rule["if_any"]) + ")")
                    if rule["if_not"]:
                        premis_parts.append("NOT " + " AND NOT ".join(rule["if_not"]))
                    premis_str = " AND ".join(premis_parts)

                    with st.expander(f"Langkah {step_idx}: Aturan {rule['kode']} aktif ➔ Menghasilkan {rule['then']}", expanded=True):
                        st.markdown(f"- **Logika Aturan:** `IF {premis_str} THEN {rule['then']}`")
                        st.markdown(f"- **Penjelasan Pakar:** {rule['penjelasan']}")
                        st.markdown(f"- **Sumber Referensi:** *{rule['sumber']}*")
            else:
                st.write("Tidak ada aturan yang terpicu dari fakta yang dimasukkan.")

# --- TAB 2: BASIS PENGETAHUAN ---
with tab2:
    st.subheader("Daftar Aturan IF–THEN Tersimpan (`rules.json`)")
    st.write(f"Total Aturan: **{len(engine.kb['aturan'])} aturan**")
    for r in engine.kb["aturan"]:
        st.markdown(f"**{r['kode']}**: IF `all={r['if_all']}, any={r['if_any']}, not={r['if_not']}` ➔ THEN **`{r['then']}`**")
        st.caption(f"Penjelasan: {r['penjelasan']} | Sumber: {r['sumber']}")

# --- TAB 3: TAMBAH ATURAN (NILAI TAMBAH) ---
with tab3:
    st.subheader("Tambah Aturan Baru Tanpa Mengubah Kode")
    with st.form("form_tambah_aturan"):
        kode_baru = st.text_input("Kode Aturan (contoh: R16)")
        if_all_str = st.text_input("Premis AND (pisahkan koma, contoh: F01, F08)")
        if_any_str = st.text_input("Premis OR (opsional, pisahkan koma)")
        if_not_str = st.text_input("Premis NOT (opsional, pisahkan koma)")
        then_str = st.text_input("Konklusi THEN (contoh: KA01 atau H04)")
        penjelasan_str = st.text_area("Penjelasan Logis (Bahasa Sehari-hari)")
        sumber_str = st.text_input("Sumber Referensi")

        submitted = st.form_submit_button("Simpan Aturan ke rules.json")
        if submitted:
            if kode_baru and then_str and penjelasan_str and sumber_str:
                engine.tambah_aturan(
                    kode_baru,
                    if_all_str.split(","),
                    if_any_str.split(","),
                    if_not_str.split(","),
                    then_str,
                    penjelasan_str,
                    sumber_str
                )
                st.success(f"Aturan {kode_baru.upper()} berhasil disimpan ke rules.json!")
            else:
                st.error("Kode aturan, konklusi THEN, penjelasan, dan sumber wajib diisi.")
