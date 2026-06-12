import numpy as np
import gradio as gr
import system_monitor
from system_monitor import metrik_al
from forecast import metrik_tahmin_et
from ai_report import rapor_uret


def monitor_baslat():
    system_monitor.izleme_aktif = True
    mesaj = "▶️ Sistem monitörü başlatıldı. Veri toplanıyor..."
    return mesaj
    

def monitor_durdur():
    system_monitor.izleme_aktif = False
    cpu_listesi, ram_listesi, log_sayisi, anomali_sayisi, cpu_bar, ram_bar = metrik_al()
    mesaj = "⏸️ Sistem monitörü durduruldu"
    ozet = f"Toplam log: {log_sayisi}, Toplam anomali: {anomali_sayisi}"

    if not cpu_listesi:
        return "Veri alınıyor...", "", ""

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
        return "Veri alınıyor...", ""
    
    if not system_monitor.izleme_aktif:
        return "Sistem durduruldu", ""

    tahmin, ok, egim = metrik_tahmin_et(cpu_listesi, ram_listesi)
    durum = f"Anlık CPU: %{cpu_listesi[-1]} {cpu_bar} | RAM: %{ram_listesi[-1]} {ram_bar}"
    durum_sonra = f"10 saniye sonrası için tahmini CPU: %{tahmin}{ok}"

    return durum, durum_sonra


with gr.Blocks() as demo:
    gr.Markdown("# 🖥️ AIOps Proaktif Sistem İzleme & AI Raporlama")
    kontrol_mesaji = gr.Markdown("**Sistem Durumu:** Otomatik Başlatıldı (Çalışıyor...)")
    
    with gr.Row():
        btn_baslat = gr.Button("▶️ İzlemeyi Başlat", variant="primary")
        btn_durdur = gr.Button("⏸️ İzlemeyi Durdur", variant="stop")
    
    with gr.Row():
        txt_durum = gr.Textbox(label="Anlık Donanım Durumu")
        txt_tahmin = gr.Textbox(label="Doğrusal Regresyon Tahmini")
        
    txt_ozet = gr.Textbox(label="Sistem Durdurma Özeti (Log & Anomali)", lines=4)
    out_markdown = gr.Markdown() 
    
    timer_monitor = gr.Timer(1, active=True)
    timer_monitor.tick(fn=system_monitor.system_monitor)
    
    timer_arayuz = gr.Timer(2, active=True)
    timer_arayuz.tick(fn=arayuz_guncelle, outputs=[txt_durum, txt_tahmin])
    
    btn_baslat.click(fn=monitor_baslat, inputs=None, outputs=kontrol_mesaji)
    btn_durdur.click(fn=monitor_durdur, inputs=None, outputs=[kontrol_mesaji, txt_ozet, out_markdown])

demo.queue().launch("admin", "Sifre123")