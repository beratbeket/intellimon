import numpy as np
import gradio as gr
import system_monitor
from system_monitor import metrik_al
from forecast import metrik_tahmin_et
from ai_report import rapor_uret


def monitor_baslat():
    mesaj = "⏸️ Sistem monitörü durduruldu"


def monitor_durdur():
    cpu_listesi, ram_listesi, log_sayisi, anomali_sayisi, cpu_bar, ram_bar = metrik_al()
    mesaj = "⏸️ Sistem monitörü durduruldu"
    ozet = f"Toplam log: {log_sayisi}, Toplam anomali: {anomali_sayisi}"

    if not cpu_listesi:
        return "Veri alınıyor..."

    cpu_ort = np.mean(cpu_listesi)
    cpu_max = np.max(cpu_listesi)
    ram_ort = np.mean(ram_listesi)
    ram_max = np.max(ram_listesi)
    rapor = rapor_uret(log_sayisi, cpu_ort, cpu_max,
                       ram_ort, ram_max, anomali_sayisi)
    return mesaj, ozet, rapor


def arayuz_guncelle():
    cpu_listesi, ram_listesi, log_sayisi, anomali_sayisi, cpu_bar, ram_bar = metrik_al()
    if not cpu_listesi:
        return "Veri alınıyor..."
    tahmin, ok, egim = metrik_tahmin_et()
    durum = f"Anlık CPU: %{cpu_listesi[-1]} {cpu_bar} | RAM: %{ram_listesi[-1]} {ram_bar}"
    durum_sonra = f"10 saniye sonrası için tahmini CPU: %{tahmin}{ok}"

    return durum, durum_sonra


def rapor_olustur():
    cpu_listesi, ram_listesi, log_sayisi, anomali_sayisi = metrik_al()
    if not cpu_listesi:
        return "Veri alınıyor..."
    cpu_ort = np.mean(cpu_listesi)
    cpu_max = np.max(cpu_listesi)
    ram_ort = np.mean(ram_listesi)
    ram_max = np.max(ram_listesi)
    return rapor_uret(log_sayisi, cpu_ort, cpu_max, ram_ort, ram_max, anomali_sayisi)


with gr.Blocks() as demo:
    gr.Markdown("# 🖥️ AIOps Proaktif Sistem İzleme & AI Raporlama")

    kontrol_mesaji = gr.Markdown(
        "**Sistem Durumu:** Otomatik Başlatıldı (Çalışıyor...)")

    with gr.Row():
        btn_baslat = gr.Button("▶️ İzlemeyi Başlat", variant="primary")
        btn_durdur = gr.Button("⏸️ İzlemeyi Durdur", variant="stop")

    gr.Markdown("### 📊 Canlı Analitik Verileri")
    with gr.Row():
        txt_durum = gr.Textbox(label="Anlık Donanım Durumu")
        txt_tahmin = gr.Textbox(
            label="Doğrusal Regresyon Tahmini (10sn Sonrası)")
        txt_ozet = gr.Textbox(label="Genel Sistem Özeti")

    btn_rapor = gr.Button("🤖 AI Sağlık Raporu Oluştur", variant="secondary")
    out_markdown = gr.Markdown()

    demo.load(fn=metrik_al, inputs=None, outputs=None, every=1)

    demo.load(fn=arayuz_guncelle, inputs=None, outputs=[
              txt_durum, txt_tahmin, txt_ozet], every=2)

    btn_baslat.click(fn=monitor_baslat(), inputs=None, outputs=kontrol_mesaji)
    btn_durdur.click(fn=monitor_durdur(), inputs=None, outputs=kontrol_mesaji)

    demo.launch()
