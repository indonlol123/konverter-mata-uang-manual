"""CLI Python konverter mata uang sederhana dengan kurs yang dimasukkan sendiri."""
import argparse
def konversi(jumlah,kurs,balik=False):
    return jumlah*kurs if balik else jumlah/kurs
def main():
    p=argparse.ArgumentParser(description="Konverter mata uang"); p.add_argument("jumlah",type=float); p.add_argument("kurs",type=float); p.add_argument("--ke-rupiah",action="store_true"); a=p.parse_args()
    hasil=konversi(a.jumlah,a.kurs,a.ke_rupiah); print(f"Hasil: {hasil:,.2f}")
if __name__=="__main__": main()
