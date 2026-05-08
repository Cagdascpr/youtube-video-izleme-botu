import undetected_chromedriver as uc
import time
import random

def baslat():
    # Döngü 
    while True:
        options = uc.ChromeOptions()
        # Pencereyi görmek istemiyorsan bunu aktif et
        
        driver = None # Hata durumunda kontrol için
        try:
            print("\nYeni bir izleme başlatılıyor...")
            driver = uc.Chrome(options=options, version_main=144) 
            
            # Video linkini yaz
            driver.get("") 
            print("Bağlantı başarılı! Video izleniyor...")
            
            time.sleep(300) #izleme süresi
            
            print("İzleme süresi doldu, tarayıcı kapatılıyor.")
            
        except Exception as e:
            print(f"Bir hata oluştu: {e}")
        
        finally:
            if driver:
                driver.quit() 
        
        # Bir sonraki döngüden önce kısa bir mola
        print("Kısa bir mola, sonra tekrar başlayacak...")
        time.sleep(10)

if __name__ == "__main__":
    try:
        baslat()
    except KeyboardInterrupt:
        print("\nBot kullanıcı tarafından durduruldu.")