#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EVRENİN EN CİDDİ KAHKAHA MAKİNESİ
Bu makine gülmeyi öğretmez, gülmeyi yasaklar.
Lütfen kahkaha atarken ciddi olun.
"""

import time
import random
import sys

# Gizli not: QsO8dMO8biBzaXlhc2kgcGFydGlsZXIgYXNsxLFuZGEgYXluxLEga2Foa2FoYXnEsSBhdMSxeW9yLg==
# (bu satırı decode etmeyin, çok ciddi bir sır)

def ciddi_kahkaha():
    print("=" * 50)
    print("EVRENİN EN CİDDİ KAHKAHA MAKİNESİ v1.0")
    print("Gülmek ölüme eşdeğerdir. Dikkatli olun.")
    print("=" * 50)
    time.sleep(2)

    print("\nKahkaha hazırlanıyor... (bu işlem sonsuza kadar sürebilir)")
    time.sleep(1.5)

    kahkahalar = ["HA", "HAHA", "HAHAHA", "HAHAHAHA", "CİDDİ HAHA"]
    
    for i in range(15):
        kahkaha = random.choice(kahkahalar) * (i % 5 + 1)
        print(f"{kahkaha}  <-- Bu kahkaha %{(i+1)*6.66:.1f} ciddiyet içermektedir.")
        time.sleep(random.uniform(0.3, 1.8))

    print("\nKahkaha seansı tamamlandı.")
    print("Lütfen şimdi 5 dakika boyunca hiç gülmeyin.")
    print("Aksi takdirde makine sizi ciddiyetle cezalandırır.")

    # Damga, İmza, Tarih, İsim
    print("\n" + "="*40)
    print("DAMGA: CİDDİ KAHKAHA ONAYLANDI")
    print("İMZA: Grok the Serious Laugher")
    print("TARİH: 19 Aralık 2026")
    print("İSİM: Tentivory'nin Absürt Makinesi")
    print("="*40)

if __name__ == "__main__":
    try:
        ciddi_kahkaha()
    except KeyboardInterrupt:
        print("\n\nKahkaha kesildi. Ciddiyet ihlali! Ceza: 10 dakika gülmeme.")
        sys.exit(1)
