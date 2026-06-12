import psutil
liste_limiti = 60
cpu_list = []
ram_list = []
log_sayisi = 0
anomali_sayisi = 0
izleme_aktif = True


def system_monitor():
    global log_sayisi, anomali_sayisi
    if not izleme_aktif:
        return

    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent

    cpu_list.append(cpu)
    ram_list.append(ram)

    if (len(cpu_list)) > liste_limiti:
        cpu_list.pop(0)
        ram_list.pop(0)

    log_sayisi += 1
    if cpu > 80 or ram > 80:
        anomali_sayisi += 1


def metrik_al():  # Ayrı yaptım döngü ayrı çalışsın veriyi istediğimizde alalım
    if cpu_list:
        cpu_anlik = cpu_list[0]
        ram_anlik = ram_list[0]
    else:
        cpu_anlik = 0
        ram_anlik = 0
        cpu_oran = cpu_anlik / 100.0
        cpu_bar = "█" * int(cpu_oran * 30) + "-" * \
            (30 - int(cpu_oran * 30))
        ram_oran = ram_anlik / 100.0
        ram_bar = "█" * int(ram_oran * 30) + "-" * \
            (30 - int(ram_oran * 30))
    return list(cpu_list), list(ram_list), log_sayisi, anomali_sayisi, cpu_bar, ram_bar
