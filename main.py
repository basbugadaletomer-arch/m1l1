# Projenizi gösterin!
# Önceki görevden gelen kod
dict = {}
key = "0"
r4r = "0"
plusu = False
import random
import time
PLUS = input("PLUS ŞİFREN VAR MI? kod gir")
if PLUS == "313131" or PLUS == "Ahmet_yıldız12345" or PLUS == "23n" or PLUS == "custompluse":
    plusu = True
else:
    print("Mük.şifre.yönet...free_education_0.1 sıkıcı mı? EVET O ZAMAN Mük.şifre.yönet...PRO_education_0.2'U DENE SADECE 190.000 DOLAR ŞİMDİ SENDE DENE")
    for Q in range(100):
        print(Q)
        print("100sn beklemek sıkıcımı? EVET  O ZAMAN Mük.şifre.yönet...PRO_education_0.2'U DENE SADECE 190.000 DOLAR ŞİMDİ SENDE DENE")
        time.sleep(1)
print("Sa. ben mük şifre.yönet...free_education_0.1")
print("Mük şifre.yönet...free_education_0.1 ne yapar?:")
print("Şifre listesini yazdıran bir fonksiyon")
print("Yeni bir şifre ekleyen bir fonksiyon")
print("Mevcut bir şifreyi kaldıran bir fonksiyon")
print("Rastgele bir şifre oluşturan ve ekrana yazdıran bir fonksiyon")
def strong_password(length):
    # ASCII aralıkları
    uppers  = [i for i in range(65, 91)]      # A-Z
    lowers  = [i for i in range(97, 123)]     # a-z
    digits  = [i for i in range(48, 58)]      # 0-9
    symbols = [i for r in [(33,48),(58,65),(91,97),(123,127)] for i in range(r[0], r[1])]

    # Havuzu birleştir
    pool = uppers + lowers + digits + symbols

    # Şifreyi oluştur
    password_codes = []

    # En az birer karakter her sınıftan olsun
    password_codes.append(random.choice(uppers))
    password_codes.append(random.choice(lowers))
    password_codes.append(random.choice(digits))
    password_codes.append(random.choice(symbols))

    # Kalan karakterleri rastgele seç
    for _ in range(length - 4):
        password_codes.append(random.choice(pool))

    # Karıştır (Fisher–Yates)
    for i in range(len(password_codes) - 1, 0, -1):
        j = random.randint(0, i)
        password_codes[i], password_codes[j] = password_codes[j], password_codes[i]

    # ASCII kodlarını harfe çevirip yazdır
    return ''.join(map(chr, password_codes))
def sec(p):
        global r4r, key, dict
        if p == 1:
            key = input('Eklemek istediğiniz anahtar hangisi?')
            value = input('Bu anahtara atamak istediğiniz değer nedir?')
            dict[key] = value
            print(dict)
        elif p == 2:
            # Bir giriş silme
            key = input('Hangi anahtar-değer çiftini silmek istiyorsunuz?')
            del dict[key]
            print(dict)
        elif p == 3:
            # Bir girişi düzenleme
            key = input('Değerini değiştirmek istediğiniz anahtar hangisi?')
            value = input('Yeni değer: ')
            dict[key] = value
            print(dict)
        elif p == 4:
            # Rastgele eleman oluşturma
            r4r = random.randint(100,1000000000)
            key = input('Rastgele anahtarın adı nedir?')
            dict[key] = r4r
            print(dict)
        else:
            print("yok lan yok")# Kullanıcıya böyle bir fonksiyonun olmadığını bildir
def secplus(p):
    global dict
    if plusu:
        if p == 1:
            key = input('Eklemek istediğiniz anahtar hangisi?')
            value = input('Bu anahtara atamak istediğiniz değer nedir?')
            dict[key] = value
            print(dict)
        elif p == 2:
            # Bir giriş silme
            key = input('Hangi anahtar-değer çiftini silmek istiyorsunuz?')
            del dict[key]
            print(dict)
        elif p == 3:
            # Bir girişi düzenleme
            key = input('Değerini değiştirmek istediğiniz anahtar hangisi?')
            value = input('Yeni değer: ')
            dict[key] = value
            print(dict)
        elif p == 4:
            # Rastgele eleman oluşturma
            r4r = random.randint(100,1000000000)
            key = input('Rastgele anahtarın adı nedir?')
            dict[key] = r4r
            print(dict)
        elif p == 6:
            # Rastgele eleman oluşturma
            key = input('Rastgele anahtarın adı nedir?')
            long_p = input('Rastgele anahtarın uzunluğu nedir? (en fazla 16)')
            if long_p > 16:
                long_p = 16
            s_password = strong_password(long_p)
            dict[key] = s_password 
            print(dict)
        elif p == 7:
            dict = {}
        else:
            print("yok lan yok")# Kullanıcıya böyle bir fonksiyonun olmadığını bildir
# Sözlüğü oluşturma
dict = {}
while True:
    print("mük.şifre.yönet...free_education_0.1 is loadining..")
    time.sleep(1+len(dict))
    # Sözlük elemanlarını ekrana yazdırma
    for key, value in dict.items():
        print(key, '-', value)
    # Yeni bir giriş ekleme
    # Koşullar 
    command = int(input("koşul seçin:1ekle 2çıkar 3değiştir 4rastgele 5 ise çıkar......... 6 ÖZEL ID OLUŞTUR(GET TO PLUS) 7 UYGULAMAYA RESET AT(GET TO PLUS) "))
    if command == 5:
            print("Program eğlence amaçlıdır ve veriler GitHub içinde kalacaktır. Lütfen bilmediğniz kişiler ile şifrelerinizi paylaşmayınız. Anayasanın 20. maddesinin 3. fıkrasında, kişisel verilerin ancak bireyin açık rızası veya kanunda öngörülen hallerde işlenebileceği, kişisel verilerin nasıl korunacağına ilişkin esas ve usullerin kanunla düzenleneceği ifade edilmiştir. Kimse sizin izniniz olmaksızın şifrelerinizi yahut verilerinizi talep etme hakkına sahip değildir, bu tip dolandırıcılıklara inanmayınız ve güvenilir bağlantıları (adres çubuğunda kilit işareti gösterir ve URL (https://) ile başlar veya (gov.tr, .edu.tr, .int, .org vb. etiketler) kullanılmalıdır. KAMUSPOTU...)")
            break
    if plusu:
        secplus(command)
    else:
        sec(command)# Şifre listesini gösteren fonksiyon buraya gelecek
