import re
ALFABE = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

def dosya_okuma(dosya_yolu):
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        metin = dosya.read()
        metin = metin.upper()
        kelimeler = re.findall(r"[A-ZÇĞİÖÜŞ]+", metin)
        return kelimeler

class Heap:
    def __init__(self):
        self.heap_liste = []
        self.heap_dict = {}

    def listele(self, kelime):
        self.heap_liste.append([kelime, 1])
        indeks = len(self.heap_liste) - 1
        self.heap_dict[kelime] = indeks
        self.yukari_tasi(indeks)

    def varmi(self, kelime):
        if kelime in self.heap_dict:
            indeks = self.heap_dict[kelime]
            self.heap_liste[indeks][1] += 1
            self.yukari_tasi(indeks)
        else:
            self.listele(kelime)

    def onceliklimi(self, ind1, ind2):
        if ALFABE.index(self.heap_liste[ind1][0][0]) < ALFABE.index(self.heap_liste[ind2][0][0]):
            return True
        elif ALFABE.index(self.heap_liste[ind1][0][0]) == ALFABE.index(self.heap_liste[ind2][0][0]):
            if self.heap_liste[ind1][1] > self.heap_liste[ind2][1]:
                return True
        return False

    def yukari_tasi(self, indeks):
        while indeks > 0:
            ebeveyn_indeks = (indeks - 1 ) // 2
            if self.onceliklimi(indeks, ebeveyn_indeks):
                self.heap_liste[indeks], self.heap_liste[ebeveyn_indeks] = self.heap_liste[ebeveyn_indeks], self.heap_liste[indeks]
                self.heap_dict[self.heap_liste[indeks][0]] = indeks
                self.heap_dict[self.heap_liste[ebeveyn_indeks][0]] = ebeveyn_indeks
                indeks = ebeveyn_indeks
            else:
                break

    def asagi_tasi(self, indeks):
        uzunluk = len(self.heap_liste)
        while True:
            sol = 2 * indeks + 1
            sag = 2 * indeks + 2
            hedef = indeks

            if sol < uzunluk and self.onceliklimi(sol, hedef):
                hedef = sol
            if sag < uzunluk and self.onceliklimi(sag, hedef):
                hedef = sag
            if hedef != indeks:
                self.heap_liste[indeks], self.heap_liste[hedef] = self.heap_liste[hedef], self.heap_liste[indeks]
                self.heap_dict[self.heap_liste[indeks][0]] = indeks
                self.heap_dict[self.heap_liste[hedef][0]] = hedef
                indeks = hedef
            else:
                break

    def koku_cek(self):
        if len(self.heap_liste) == 0:
            return None
        if len(self.heap_liste) == 1:
            silinen = self.heap_liste.pop()
            del self.heap_dict[silinen[0]]
            return silinen

        en_oncelikli = self.heap_liste[0]
        son_eleman = self.heap_liste.pop()
        self.heap_liste[0] = son_eleman
        self.heap_dict[son_eleman[0]] = 0

        del self.heap_dict[en_oncelikli[0]]
        self.asagi_tasi(0)
        return en_oncelikli

if __name__ == "__main__":
    kelimeler = dosya_okuma("Yeni Metin Belgesi.txt")
    heap = Heap()
    for kelime in kelimeler:
        heap.varmi(kelime)
    while len(heap.heap_liste) > 0:
        cekilen_eleman = heap.koku_cek()
        print(cekilen_eleman)