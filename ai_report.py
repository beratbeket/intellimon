import os
from google import genai
API_KEY = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)
def rapor_uret(log_sayisi,cpu_ort,cpu_max,ram_ort,ram_max,anomali_sayisi):

    print("✅ Yapay zekaya bağlanıldı ✅")
    prompt = f"""
    Sen gelişmiş bir AIOps uzmanısın. 
    Sana aşağıda canlı bir sistemden toplanan metrik verilerini veriyorum. Bu verileri analiz ederek sistemin sağlık durumunu özetleyen doğal dilde, kısa ve aksiyon odaklı bir "Sistem Durum Raporu" oluştur.

    ### SİSTEM METRİKLERİ:
    - Toplam İncelenen Log/Veri Sayısı: {log_sayisi}
    - Ortalama CPU Kullanımı: %{cpu_ort:.2f}
    - Maksimum (Peak) CPU Kullanımı: %{cpu_max:.2f}
    - Ortalama RAM Kullanımı: %{ram_ort:.2f}
    - Maksimum (Peak) RAM Kullanımı: %{ram_max:.2f}
    - Anomali Sayısı: {anomali_sayisi}

    ### RAPOR FORMATI VE KURALLARI:
    1. **Genel Sağlık Durumu (Durum Raporu):** Sistemin genel durumunu tek bir cümleyle (Örn: Stabil, Risk Altında, Kritik) belirt.
    2. **Bulgular ve Anomali Analizi:** CPU ve RAM davranışlarını yorumla. (Örn: RAM stabil mi gidiyor yoksa bir Bellek Sızıntısı - Memory Leak riski var mı? CPU anlık mı fırlamış yoksa sürekli mi yüksek?)
    3. **Aksiyon Önerileri:** Eğer anomaliler varsa, sistem mühendisinin operasyonel olarak ne yapması gerektiğini (Örn: Cache mekanizmasını kontrol et, venv/proses optimizasyonu yap, thread havuzunu incele vb.) maddeler halinde yaz.

    Cevabını gereksiz uzatmadan, doğrudan teknik bir dashboard özeti gibi Markdown formatında ver. Başlık olarak "📊 AI Sistem Sağlık Raporu" ifadesini kullan.
    """
    response = client.models.generate_content(model='gemini-2.5-flash',contents=prompt,)

    return response.text.strip().lower()


def gemini_raporu_uret(log_sayisi, cpu_ort, cpu_max, ram_ort, ram_max, anomali_sayisi):
    prompt = f"""
    Sen gelişmiş bir AIOps (Yapay Zeka Destekli Sistem Operasyonları) ve SRE (Site Güvenilirliği Mühendisi) uzmanışın. 
    Sana aşağıda canlı bir sistemden toplanan son metrik verilerini veriyorum. Bu verileri analiz ederek sistemin sağlık durumunu özetleyen profesyonel, kısa ve aksiyon odaklı bir "Sistem Durum Raporu" oluştur.

    ### SİSTEM METRİKLERİ:
    - Toplam İncelenen Log/Veri Sayısı: {log_sayisi}
    - Ortalama CPU Kullanımı: %{cpu_ort:.2f}
    - Maksimum (Peak) CPU Kullanımı: %{cpu_max:.2f}
    - Ortalama RAM Kullanımı: %{ram_ort:.2f}
    - Maksimum (Peak) RAM Kullanımı: %{ram_max:.2f}
    - Anomali Sayısı: {anomali_sayisi}

    Cevabını gereksiz uzatmadan Markdown formatında ver. Başlık olarak "📊 AI Sistem Sağlık Raporu" ifadesini kullan.
    """
    response = client.models.generate_content(model='gemini-2.5-flash',contents=prompt,)
    return response.text
