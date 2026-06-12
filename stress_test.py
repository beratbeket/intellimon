import multiprocessing
import time
import os

def cpu_yukle(bitis_zamani):
    """
    CPU çekirdeğini %85 civarında çalıştıracak şekilde 
    çalışma ve dinlenme periyotlarını ayarlar.
    """
    print(f"Çekirdek Aktif - Proses ID: {os.getpid()}")
    
    # %85 yük için zamanlama ayarı (0.0085 saniye çalış, 0.0015 saniye dinlen)
    calisma_suresi = 0.0085
    dinlenme_suresi = 0.0015
    
    while time.time() < bitis_zamani:
        ekran_zamani = time.time() + calisma_suresi
        # Belirlenen süre boyunca CPU'yu tamamen meşgul et
        while time.time() < ekran_zamani:
            _ = 12345 * 67890
        
        # CPU'nun nefes almasına izin ver (Böylece %100'e vurmaz)
        time.sleep(dinlenme_suresi)


if __name__ == "__main__":
    # --- AYARLAR ---
    TEST_SURESI = 45  # AIOps panelinde anomalileri rahatça görmek için 45 saniye idealdir
    # ----------------
    
    cekirdek_sayisi = multiprocessing.cpu_count()
    
    print("=" * 50)
    print(f"🚀 CPU YÜKÜ %80+ SEVİYESİNE ÇIKARILIYOR 🚀")
    print(f"💻 Çalıştırılan Çekirdek Sayısı: {cekirdek_sayisi}")
    print(f"⏱️ Test Süresi: {TEST_SURESI} saniye")
    print("=" * 50)
    print("Gradio panelinden 'Anomali Sayısı' artışını takip edebilirsin...\n")
    
    bitis = time.time() + TEST_SURESI
    
    prosesler = []
    for _ in range(cekirdek_sayisi):
        p = multiprocessing.Process(target=cpu_yukle, args=(bitis,))
        prosesler.append(p)
        p.start()
        
    for p in prosesler:
        p.join()
        
    print("\n" + "=" * 50)
    print("✅ TEST BİTTİ: CPU yükü serbest bırakıldı.")
    print("=" * 50)