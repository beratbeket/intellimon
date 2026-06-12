import time
import psutil
liste_limiti = 60
cpu_list = []
ram_list = []
log_sayisi = 0
anomali_sayisi = 0


def system_monitor():
    while True:
        global log_sayisi
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        cpu_oran = cpu / 100.0
        cpu_bar = "█" * int(cpu_oran * 30) + "-" * \
            (30 - int(cpu_oran * 30))
        ram_oran = ram / 100.0
        ram_bar = "█" * int(ram_oran * 30) + "-" * \
            (30 - int(ram_oran * 30))

        cpu_list.append(cpu)
        ram_list.append(ram)

        if (len(cpu_list)) > liste_limiti:
            cpu_list.pop(0)
            ram_list.pop(0)

        log_sayisi += 1
        if cpu > 80 or ram > 80:
            anomali_sayisi += 1
        time.sleep(1)

        def metrik_al():  # Ayrı yaptım döngü ayrı çalışsın veriyi istediğimizde alalım
            return list(cpu_list), list(ram_list), log_sayisi, anomali_sayisi, cpu_bar, ram_bar

        print(f"\r CPU Kullanımı:|{cpu_bar}| %{cpu:.2f}  ", end="")
        print(f"RAM Kullanımı:|{ram_bar}| %{ram:.2f}  ", end="\r")
