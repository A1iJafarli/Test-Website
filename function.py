import random

facts_list = [
    "Dünyadaki en uzun nehir Nil Nehri'dir.",
    "Balinalar memeli olmasına rağmen su altında yaşarlar.",
    "İnsan vücudundaki en büyük organ deri dir.",
    "Dünyadaki en büyük çöl Antarktika'dır.",
    "Arılar, insanlara zarar vermeden kendilerini savunabilirler.",
    "Dünya'nın atmosferi çoğunlukla azottan oluşur.",
    "Bir karınca, kendi ağırlığının 50 katını kaldırabilir.",
    "Venüs gezegeni, Güneş Sistemi'ndeki en sıcak gezegendir.",
    "Bir yılda yaklaşık 365.25 gün vardır, bu yüzden artık yıl eklenir.",
    "Kitap okumak stresi azaltabilir ve beynin aktivitesini artırır.",
    "Gözler, insan vücudundaki en hızlı tepki veren organlardan biridir.",
    "Kutup ayıları beyaz görünebilir ama aslında tenleri siyahtır.",
    "Dünyadaki en yüksek dağ Everest'tir.",
    "Güneş'in enerjisi Dünya'ya 8 dakika 20 saniyede ulaşır.",
    "Bir insan beyninde yaklaşık 86 milyar sinir hücresi bulunur."
]


def yazitura():
    sonuc = random.randint(1,2)
    if sonuc == 1:
        return "YAZI"
    elif sonuc == 2:
        return "TURA"
    
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    
    color = f"#{r:02x}{g:02x}{b:02x}"
    return color

def random_fact():
    fact = random.choice(facts_list)
    return fact