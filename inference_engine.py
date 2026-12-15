import json
from typing import Dict, List, Set, Any

class ForwardChainingEngine:
    def __init__(self, json_path: str = "rules.json"):
        self.json_path = json_path
        self.kb = self._load_kb()

    def _load_kb(self) -> Dict[str, Any]:
        with open(self.json_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_kb(self) -> None:
        with open(self.json_path, "w", encoding="utf-8") as f:
            json.dump(self.kb, f, indent=2, ensure_ascii=False)

    def _cek_premis(self, rule: Dict[str, Any], working_memory: Set[str]) -> bool:
        if_all = rule.get("if_all", [])
        if_any = rule.get("if_any", [])
        if_not = rule.get("if_not", [])

        # Semua syarat AND harus ada di working_memory
        if if_all and not all(item in working_memory for item in if_all):
            return False

        # Minimal satu syarat OR harus ada di working_memory (jika if_any tidak kosong)
        if if_any and not any(item in working_memory for item in if_any):
            return False

        # Syarat NOT tidak boleh ada di working_memory
        if if_not and any(item in working_memory for item in if_not):
            return False

        return True

    def _hitung_spesifisitas(self, rule: Dict[str, Any]) -> int:
        # Strategi Resolusi Konflik: Specificity (jumlah kondisi premis terbanyak diprioritaskan)
        return len(rule.get("if_all", [])) + len(rule.get("if_any", [])) + len(rule.get("if_not", []))

    def jalankan_inferensi(self, fakta_awal: List[str]) -> Dict[str, Any]:
        working_memory: Set[str] = set(fakta_awal)
        fired_rules: List[Dict[str, Any]] = []
        fired_codes: Set[str] = set()

        while True:
            # Cari semua aturan yang premisnya terpenuhi dan belum pernah dieksekusi
            kandidat_aturan = [
                rule for rule in self.kb["aturan"]
                if rule["kode"] not in fired_codes and self._cek_premis(rule, working_memory)
            ]

            if not kandidat_aturan:
                break

            # Resolusi Konflik: urutkan berdasarkan spesifisitas tertinggi, lalu urutan kode aturan
            kandidat_aturan.sort(key=lambda r: (-self._hitung_spesifisitas(r), r["kode"]))

            # Eksekusi aturan pemenang
            aturan_terpilih = kandidat_aturan[0]
            konklusi = aturan_terpilih["then"]

            working_memory.add(konklusi)
            fired_codes.add(aturan_terpilih["kode"])
            fired_rules.append({
                "kode": aturan_terpilih["kode"],
                "if_all": aturan_terpilih.get("if_all", []),
                "if_any": aturan_terpilih.get("if_any", []),
                "if_not": aturan_terpilih.get("if_not", []),
                "then": konklusi,
                "penjelasan": aturan_terpilih["penjelasan"],
                "sumber": aturan_terpilih["sumber"]
            })

        # Pisahkan kesimpulan antara dan kesimpulan akhir yang berhasil diturunkan
        kesimpulan_antara_aktif = [
            {"kode": k, "nama": v}
            for k, v in self.kb["kesimpulan_antara"].items()
            if k in working_memory
        ]

        kesimpulan_akhir_aktif = [
            {"kode": k, "nama": v["nama"], "saran": v["saran"]}
            for k, v in self.kb["kesimpulan_akhir"].items()
            if k in working_memory
        ]

        return {
            "working_memory": sorted(list(working_memory)),
            "kesimpulan_antara": kesimpulan_antara_aktif,
            "kesimpulan_akhir": kesimpulan_akhir_aktif,
            "jejak_how": fired_rules
        }

    def tambah_aturan(self, kode: str, if_all: List[str], if_any: List[str], if_not: List[str], then_code: str, penjelasan: str, sumber: str) -> None:
        aturan_baru = {
            "kode": kode.upper(),
            "if_all": [x.strip().upper() for x in if_all if x.strip()],
            "if_any": [x.strip().upper() for x in if_any if x.strip()],
            "if_not": [x.strip().upper() for x in if_not if x.strip()],
            "then": then_code.strip().upper(),
            "penjelasan": penjelasan.strip(),
            "sumber": sumber.strip()
        }
        self.kb["aturan"].append(aturan_baru)
        self.save_kb()
