"""görev listeleme uygulaması tasarlayalım,özellikleri:
1.görev ekleme
2.görev listeleme
3.görev düzenleme
4.görev arama
5.görev silme
6.son silinen görevleri geri yükleme
7.görevleri sıralama
8.görev tamamlanma durumunu güncelleme
9.görevleri tamamlanma durumuna göre filtreleme
10.görevleri dosyaya kaydetme
11.kaydedilen dosyaları listeleme
12.kaydedilen dosyaları düzenleme
13.kaydedilen dosyaları silme
14.çıkış yapma

açıklamalar:

1-görev ekleme: kullanıcıdan görev adı, açıklama, son tamamlama tarihi, departman bilgisi ve öncelik durumu(düşük,orta,yüksek) bilgilerini alarak yeni bir görev ekleyin.görev adı boş olamaz, boş girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar görev adı girmesi istenmelidir.yalnızca 3 departman olabilir: "IT", "HR", "Finance".kullanıcı farklı bir departman girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar departman girmesi istenmelidir.öncelik durumu yalnızca "düşük", "orta" veya "yüksek" olabilir.kullanıcı farklı bir öncelik durumu girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar öncelik durumu girmesi istenmelidir.görevlerin adı benzersiz olmalıdır.farklı görevlere aynı ad verilemez.verildiği zaman hata mesajı gösterilmelidir ve kullanıcıdan tekrar görev adı girmesi istenmelidir.
-görev ID'si sıfırdan sonra başlayarak otomatik olarak artan bir sayı olmalı ve her görev benzersiz bir ID'ye sahip olmalıdır.farklı görevlere aynı  id verilemez.verildiği zaman hata mesajı gösterilmelidir ve kullanıcıdan tekrar id girmesi istenmelidir.
-görev adına sadece harf, rakam, boşluk ve alt çizgi (_) karakterleri izin verilmelidir.özel karakterler girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar görev adı girmesi istenmelidir.
-görev eklendiği zaman, tamamlanma durumu varsayılan olarak "tamamlanmadı" olarak ayarlanmalıdır.
-görev eklendiği tarihi otomatik olarak atanmalıdır.
-görevler program kapatıldığında kaybolmamalıdır.
-görev eklendikten sonra kullanıcıya başarı mesajı gösterilmelidir ve otomatik olarak menüye dönülmelidir.

2-görev listeleme: tüm görevleri ID, görev adı, açıklama, son tamamlama tarihi, departman, öncelik durumu ve tamamlanma durumu ile birlikte listeleyin.
tamamlanan görevler ✅, tamamlanmayan görevler ❌ ile gösterilmelidir.
listenin sonunda toplam görev sayısını gösterin.
listenin sonunda menüye dönmek için bir seçenek sunun.

3-görev düzenleme: kullanıcıdan bir görev ID'si alarak, o görevi düzenleme imkanı sunun, kullanıcı görev adı, açıklama, son tamamlama tarihi, departman ve öncelik durumunu güncelleyebilir.görevler ID'si değiştirilemez.görevler düzenlendiği tarihi otomatik olarak güncellenmelidir.görevlerin adı boş olamaz, boş girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar görev adı girmesi istenmelidir.
görev adına sadece harf, rakam, boşluk ve alt çizgi (_) karakterleri izin verilmelidir.özel karakterler girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar görev adı girmesi istenmelidir.
yalnızca 3 departman olabilir: "IT", "HR", "Finance".kullanıcı farklı bir departman girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar departman girmesi istenmelidir.öncelik durumu yalnızca "düşük","orta" veya "yüksek" olabilir.kullanıcı farklı bir öncelik durumu girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar öncelik durumu girmesi istenmelidir.

4-görev arama: kullanıcıdan bir anahtar kelime alarak, görev adında veya açıklamasında o anahtar kelimeyi içeren tüm görevleri listeleyin.aramalar büyük/küçük harf duyarsız olmalıdır.
listenin başında arama yapılan anahtar kelimeyi gösterin.
listeinin sonunda toplam bulunan görev sayısını gösterin.
listenin sonunda menüye dönmek için bir seçenek sunun.

5-görev silme: kullanıcıdan bir görev ID'si alarak, o görevi silme imkanı sunun.silinen görevler geri yüklenebilir olmalıdır.silinen görevlerin bilgileri geçici olarak saklanmalı ve kullanıcı isterse son silinen görevi geri yükleyebilmelidir.son silinen görev geri yüklendiğinde, görev listesine eklenmeli ve silinen görevler listesinden çıkarılmalıdır.
görev silinmeden önce kullanıcıdan onay alınmalıdır."Emin misiniz? (E/H)" şeklinde bir mesaj gösterilmeli ve kullanıcı 'E' girerse görev silinmeli, 'H' girerse silme işlemi iptal edilmelidir,bu onay mesajı büyük/küçük harf duyarsız olmalıdır ve başka bir karakter girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar onay girmesi istenmelidir.
silinen görevin silindiği tarihi otomatik olarak atanmalıdır.
silinen görevler listesi program kapatıldığında kaybolmalıdır.

6-son silinen görevleri geri yükleme: kullanıcıya silinen görevleri listeleme ve istediği görevi geri yükleme imkanı sunun.kullanıcı geri yüklemek istediği görevin ID'sini girebilir.görev geri yüklendiğinde, görev listesine eklenmeli ve silinen görevler listesinden çıkarılmalıdır.görev geri yüklendiği tarihi otomatik olarak atanmalıdır.geri yüklenen görev tekrardan düzenlenebilir ve silinebilir olmalıdır.

7-görevleri sıralama: kullanıcıya görevleri belirli bir kritere göre sıralama imkanı sunun.kullanıcı sıralama kriteri olarak "alfabetik", "ID bilgisi", "son tamamlama tarihi", "departman" veya "öncelik durumu" seçeneklerinden yalnızca birini seçebilir.kullanıcı sıralama yönünü seçebilir.kullanıcı "artış" veya "azalış" seçeneklerinden yalnızca birini seçebilir.kullanıcı sıralama işlemi tamamlandıktan sonra, sıralanmış görev listesini görüntüleyebilir.kullancı yanlış bir sıralama kriteri veya yönü girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar seçim yapması istenmelidir.
istenilen sıralama yapıldıktan sonra menüye dönme seçeneği veya yeni sıralama yapma seçeneği sunulmalıdır.kullanıcı yanlış seçenek girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar seçim yapması istenmelidir.kullanıcı istediği kadar sıralama yapabilir.

8-görev tamamlanma durumunu güncelleme: bütün görevler listelenir ve kullanıcıdan bir görev ID'si alarak, o görevin tamamlanma durumunu "tamamlandı" veya "tamamlanmadı" olarak güncelleme imkanı sunun.kullanıcı yanlış bir ID girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar ID girmesi istenmelidir.görev tamamlanma durumu güncellendiği tarihi otomatik olarak atanmalıdır.
-tamamlanma seçeneği 1 veya 2 olabilir.1: tamamlandı, 2: tamamlanmadı.kullanıcı farklı bir seçenek girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar seçim yapması istenmelidir.
işlem tamamlandıktan sonra menüye dönme seçeneği sunulmalıdır.

9-görevleri tamamlanma durumuna göre filtreleme: tamamlanan görevlerin ✅, tamamlanmayan görevlerin ❌ ile gösterildiği bir listeleme yapın.kullanıcıya tamamlanan görevleri, tamamlanmayan görevleri veya tüm görevleri listeleme imkanı sunun.kullanıcı yanlış bir seçenek girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar seçim yapması istenmelidir.
listenin başında filtreleme yapılan durumu gösterin.listenin sonunda menüye dönmek için bir seçenek sunun.

10-görevleri dosyaya kaydetme: kullanıcıya görev listesini bir dosyaya kaydetme imkanı sunun.kullanıcı dosya adını girebilir.dosya adı boş olamaz, boş girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar dosya adı girmesi istenmelidir.dosya adı yalnızca harf, rakam, alt çizgi (_) ve tire (-) karakterleri içerebilir.özel karakterler girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar dosya adı girmesi istenmelidir.dosya adı zaten var ise, kullanıcıya üzerine yazmak isteyip istemediği sorulmalıdır."Dosya zaten var, üzerine yazmak istiyor musunuz? (E/H)" şeklinde bir mesaj gösterilmeli ve kullanıcı 'E' girerse dosya üzerine yazılmalı, 'H' girerse dosya kaydetme işlemi iptal edilmelidir, bu onay mesajı büyük/küçük harf duyarsız olmalıdır ve başka bir karakter girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar onay girmesi istenmelidir.
dosya kaydetme işlemi tamamlandıktan sonra, kullanıcıya dosyanın başarıyla kaydedildiği mesajı gösterilmelidir.
işlem tamamlandıktan sonra menüye dönme seçeneği sunulmalıdır.

11-kaydedilen dosyaları listeleme: kullanıcıya mevcut tüm kaydedilen dosyaların listesini gösterin.dosya adları ve oluşturulma tarihleri ile birlikte listeleyin.listenin sonunda menüye dönmek için bir seçenek sunun.

12-kaydedilen dosyaları düzenleme: dosyalar sıra numarası ile gösterilmeli ve kullanıcıdan bir dosya numarası alarak, o dosyayı düzenleme imkanı sunun.kullanıcı dosya adını değiştirebilir.dosya adı boş olamaz, boş girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar dosya adı girmesi istenmelidir.dosya adı yalnızca harf, rakam, alt çizgi (_) ve tire (-) karakterleri içerebilir.özel karakterler girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar dosya adı girmesi istenmelidir.dosya adı zaten var ise, kullanıcıya üzerine yazmak isteyip istemediği sorulmalıdır."Dosya zaten var, üzerine yazmak istiyor musunuz? (E/H)" şeklinde bir mesaj gösterilmeli ve kullanıcı 'E' girerse dosya üzerine yazılmalı, 'H' girerse dosya düzenleme işlemi iptal edilmelidir, bu onay mesajı büyük/küçük harf duyarsız olmalıdır ve başka bir karakter girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar onay girmesi istenmelidir.
işlem tamamlandıktan sonra menüye dönme seçeneği sunulmalıdır.

13-kaydedilen dosyaları silme: dosyalar sıra numarası ile gösterilmeli ve kullanıcıdan bir dosya numarası alarak, o dosyayı silme imkanı sunun.dosya silinmeden önce kullanıcıdan onay alınmalıdır."Emin misiniz? (E/H)" şeklinde bir mesaj gösterilmeli ve kullanıcı 'E' girerse dosya silinmeli, 'H' girerse silme işlemi iptal edilmelidir, bu onay mesajı büyük/küçük harf duyarsız olmalıdır ve başka bir karakter girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar onay girmesi istenmelidir.
işlem tamamlandıktan sonra menüye dönme seçeneği sunulmalıdır.

14-çıkış yapma: kullanıcıya uygulamadan çıkma imkanı sunun.çıkış yapmadan önce kullanıcıdan onay alınmalıdır."Çıkmak istediğinize emin misiniz? (E/H)" şeklinde bir mesaj gösterilmeli ve kullanıcı 'E' girerse uygulamadan çıkılmalı, 'H' girerse çıkış işlemi iptal edilmelidir, bu onay mesajı büyük/küçük harf duyarsız olmalıdır ve başka bir karakter girilirse hata mesajı gösterilmeli ve kullanıcıdan tekrar onay girmesi istenmelidir.
görevler ve dosyalar program kapatıldığında kaybolmamalıdır.

görsel detaylar:
-kullanıcıdan girdi alınırken ve mesaj gösterilirken renkli metinler kullanın.hata mesajları kırmızı renkte, başarı mesajları yeşil renkte, bilgi mesajları mavi renkte ve uyarı mesajları sarı renkte gösterilmelidir. menü seçenekleri numaralandırılmalı ve kullanıcıdan bir numara girmesi istenmelidir.kullanıcı yanlış bir numara girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar seçim yapması istenmelidir.
-uygulama başlatıldığında, kullanıcıya ana menüyü gösterin.ana menüde tüm özellikler listelenmeli ve kullanıcıdan bir numara girmesi istenmelidir.kullanıcı yanlış bir numara girerse hata mesajı gösterilmeli ve kullanıcıdan tekrar seçim yapması istenmelidir.
-kullanıcıdan girdi alınırken kutucuklar kullanın.kullanıcı kutucuk içine tıkladığında, kutucuk aktif hale gelmeli ve kullanıcı girdi yapabilir.kullanıcı kutucuk dışına tıkladığında, kutucuk pasif hale gelmeli ve kullanıcı girdi yapamaz. kullanıcı kutucuk içindeyken, kutucuk kenarlığı kalınlaşmalı ve renk değişmelidir.
-kullanıcıdan girdi alınırken, kutucukların içinde ipuçları gösterin.örneğin, görev adı kutucuğunun içinde "Görev adı girin..." şeklinde bir ipucu gösterilebilir.
-kullanıcıdan girdi alınırken, kutucukların içinde karakter sayacı gösterin.kullanıcı kutucuğa yazdıkça, kutucuğun sağ alt köşesinde kaç karakter yazıldığını ve maksimum karakter sayısını gösterin.örneğin, "12/50" şeklinde bir sayaç gösterilebilir.
-kullanıcıdan girdi alınırken, kutucukların içinde geçerlilik durumu göstergesi gösterin.kullanıcı kutucuğa geçerli bir değer girdiğinde, kutucuğun sağ üst köşesinde yeşil bir onay işareti gösterin.kullanıcı kutucuğa geçersiz bir değer girdiğinde, kutucuğun sağ üst köşesinde kırmızı bir çarpı işareti gösterin.
-menüdeki yazının fontu daha kalın ve turuncu renkte olmalı.
-uygulamanın arka plan rengi açık gri (#f0f0f0) olmalı.


geçersiz id
"""
import locale
locale.setlocale(locale.LC_ALL, "tr_TR.UTF-8")



import os
import re
import sys
import json
import datetime
from typing import List, Dict, Optional
from colorama import Fore, Style, init
init(autoreset=True)

# Görev sınıfı
class Task:
    def __init__(self, task_id: int, name: str, description: str, due_date: str, department: str, priority: str):
        self.task_id = task_id
        self.name = name
        self.description = description
        self.due_date = due_date
        self.department = department
        self.priority = priority
        self.status = "tamamlanmadı"
        self.created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.updated_at = self.created_at

    def to_dict(self) -> Dict:
        return {
            "task_id": self.task_id,
            "name": self.name,
            "description": self.description,
            "due_date": self.due_date,
            "department": self.department,
            "priority": self.priority,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Task':
        task = Task(
            task_id=data["task_id"],
            name=data["name"],
            description=data["description"],
            due_date=data["due_date"],
            department=data["department"],
            priority=data["priority"]
        )
        task.status = data["status"]
        task.created_at = data["created_at"]
        task.updated_at = data["updated_at"]
        return task
    
# Görev yöneticisi sınıfı
class TaskManager:
    def __init__(self):
        self.tasks: List[Task] = []
        self.deleted_tasks: List[Task] = []
        self.next_id = 1
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists("tasks.json"):
            with open("tasks.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(task) for task in data.get("tasks", [])]
                self.next_id = data.get("next_id", 1)

    def save_tasks(self):
        with open("tasks.json", "w", encoding="utf-8") as f:
            data = {
                "tasks": [task.to_dict() for task in self.tasks],
                "next_id": self.next_id
            }
            json.dump(data, f, ensure_ascii=False, indent=4)



    def add_task(self, name: str, description: str, due_date: str, department: str, priority: str) -> Optional[str]:
        if not name.strip():
            return Fore.RED + "HATA: GÖREV ADI BOŞ OLAMAZ..."
        
        if any(task.name == name for task in self.tasks):
            return Fore.RED + "HATA: AYNI ADA SAHİP BAŞKA BİR GÖREV ZATEN VAR..."
        if not re.match(r'^[\w\s]+$', name):
            return Fore.RED + "HATA: GÖREV ADINA SADECE HARF, RAKAM, BOŞLUK VE ALT ÇİZGİ (_) KARAKTERLERİ İZİN VERİLİR..."
        
        

        
        #AÇIKLAMA KONTROLÜ
        if description == "":
            description = "Belirtilmemiş"
        

        #TARİH KONTROLÜ
        while True:
            if due_date :
                try:
                    datetime.datetime.strptime(due_date, "%d-%m-%Y")
                    break
                except ValueError:
                    print(Fore.RED + "HATA: SON TAMAMLAMA TARİHİ GEÇERSİZ. (DD-MM-YYYY FORMATINDA OLMALI...")
                    due_date = input(Fore.CYAN + "Son Tamamlama Tarihi Giriniz (DD-MM-YYYY): ").strip()

            elif due_date == "":
                due_date = "Belirtilmemiş"
                break                

            else:
                print(Fore.RED + "HATA: SON TAMAMLAMA TARİHİ GEÇERSİZ. (DD-MM-YYYY FORMATINDA OLMALI...")
                due_date = input(Fore.CYAN + "Son Tamamlama Tarihi Giriniz (DD-MM-YYYY): ").strip()
                continue


        #DEPARTMAN SİSTEM KODLARI
        while True:
            if department:
                try:
                    department = department.lower()
                    if department in ["a", "b", "c"]:
                        department = department.upper() if department != "a" else "A"
                        department = department.upper() if department != "b" else "B"
                        department = department.upper() if department != "c" else "C"
                        department = department.upper() if department != "A" else "A"
                        department = department.upper() if department != "B" else "B"
                        department = department.upper() if department != "C" else "C"
                        break
                    else:
                        print(Fore.RED + "HATA: GEÇERSİZ DEPARTMAN GİRİŞİ YAPTINIZ...")
                        department = input(Fore.CYAN + "Departman Seçiniz (A / B / C): ").strip().lower()
                except ValueError:
                    print(Fore.RED + "HATA: GEÇERSİZ DEPARTMAN GİRİŞİ YAPTINIZ...")
                    department = input(Fore.CYAN + "Departman Seçiniz (A / B / C): ").strip().lower()
            else:
                print(Fore.RED + "HATA: GEÇERSİZ DEPARTMAN GİRİŞİ YAPTINIZ...")
                department = input(Fore.CYAN + "Departman Seçiniz (A / B / C): ").strip().lower()
                continue

            

                
     

        #ÖNCELİK DURUMU SİSTEM KODLARI
        while True:
            if priority:
                try:
                    priority = priority.lower()
                    if priority in ["düşük", "orta", "yüksek"]:
                        priority = priority.upper() if priority != "düşük" else "DÜŞÜK"
                        priority = priority.upper() if priority != "orta" else "ORTA"
                        priority = priority.upper() if priority != "yüksek" else "YÜKSEK"
                        priority = priority.upper() if priority != "DÜŞÜK" else "DÜŞÜK"
                        priority = priority.upper() if priority != "ORTA" else "ORTA"
                        priority = priority.upper() if priority != "YÜKSEK" else "YÜKSEK"
                        break
                    else:
                        print(Fore.RED + "HATA: GEÇERSİZ ÖNCELİK DURUMU GİRİŞİ YAPTINIZ...")
                        priority = input(Fore.CYAN + "Öncelik Durumu Seçiniz(DÜŞÜK/ORTA/YÜKSEK): ").strip().lower()
                except ValueError:
                    print(Fore.RED + "HATA: GEÇERSİZ ÖNCELİK DURUMU GİRİŞİ YAPTINIZ...")
                    priority = input(Fore.CYAN + "Öncelik Durumu Seçiniz(DÜŞÜK/ORTA/YÜKSEK): ").strip().lower()
            elif priority == "":
                priority = "Belirtilmemiş"
                break
            else:
                print(Fore.RED + "HATA: GEÇERSİZ ÖNCELİK DURUMU GİRİŞİ YAPTINIZ...")
                priority = input(Fore.CYAN + "Öncelik Durumu Seçiniz(DÜŞÜK/ORTA/YÜKSEK): ").strip().lower()
                continue

                
        #yeni eklenecek id numaram mevcut listemde de silinmişler listemde de olmayan en küçük sayı şeklinde olsun
        new_id = 1
        used_ids = {task.task_id for task in self.tasks} | {task.task_id for task in self.deleted_tasks}
        while new_id in used_ids:
            new_id += 1

        task = Task(new_id, name, description, due_date, department, priority)

        self.tasks.append(task)
        self.next_id += 1
        self.save_tasks()
        return Fore.GREEN + f" '{task.name}' ADLI GÖREV, '{task.due_date}' TARİHİNDE BAŞARIYLA EKLENDİ."
    


        
    






        


    def list_tasks(self):
        
        while True:
            if self.tasks:
                print("")
                print(Fore.BLUE + f"{'ID':<5} {'ADI':<17} {'AÇIKLAMA':<35} {'SON TARİH':<20} {'DEPARTMAN':<17} {'ÖNCELİK':<17} {'DURUM':<12}")
                print(Fore.YELLOW +"-" * 135)
                for task in self.tasks:
                    status_icon = "✅" if task.status == "tamamlandı" else "❌"
                    print(f"{task.task_id:<5} {task.name:<17} {task.description:<35} {task.due_date:<23} {task.department:<14} {task.priority:<19} {status_icon:<12}")
                print(f"\nTOPLAM GÖREV SAYISI: {len(self.tasks)}")
                break
            else:
                print(Fore.YELLOW + "BİLGİ: LİSTEDE GÖREV YOK...")  
                break


    def edit_task(self, task_id: int, name: str, description: str, due_date: str, department: str, priority: str) -> Optional[str]:
        task = next((task for task in self.tasks if task.task_id == task_id), None)
        
        #GÖREV ID KONTROLÜ
        while True:
            try:
                if not task:
                    return Fore.RED + "HATA: GÖREV ID'Sİ BULUNAMADI..."
                break
            except ValueError:
                return Fore.RED + "HATA: GEÇERSİZ GÖREV ID'Sİ GİRİŞİ YAPTINIZ..."
                continue
            


        #GÖREV ADI KONTROLÜ     
        while True:
            name = name.strip()
            try:
                if name == "":
                    name = task.name
                    break
                elif not re.match(r'^[\w\s]+$', name):
                    print(Fore.RED + "HATA: GÖREV ADINA SADECE HARF, RAKAM, BOŞLUK VE ALT ÇİZGİ (_) KARAKTERLERİ İZİN VERİLİR...")
                    name = input(Fore.CYAN + "Görev Adını Giriniz: ").strip()
                elif any(t.name == name and t.task_id != task_id for t in self.tasks):
                    print(Fore.RED + "HATA: AYNI ADA SAHİP BAŞKA BİR GÖREV ZATEN VAR...")
                    name = input(Fore.CYAN + "Görev Adını Giriniz: ").strip()   
                else:
                    break
            except ValueError:
                print(Fore.RED + "HATA: GEÇERSİZ GÖREV ADI GİRİŞİ YAPTINIZ...")
                name = input(Fore.CYAN + "Görev Adını Giriniz: ").strip()
                continue

            
        #AÇIKLAMA KONTROLÜ
        if description == "":
            description = description = task.description

        
        #DÜZENLEME TARİH KONTROLÜ
        while True:
            if due_date :
                try:
                    datetime.datetime.strptime(due_date, "%d-%m-%Y")
                    break
                except ValueError:
                    print(Fore.RED + "HATA: SON TAMAMLAMA TARİHİ GEÇERSİZ. (DD-MM-YYYY FORMATINDA OLMALI...")
                    due_date = input(Fore.CYAN + "Son Tamamlama Tarihi Giriniz (DD-MM-YYYY): ").strip()

            elif due_date == "":
                due_date = task.due_date
                break                

            else:
                print(Fore.RED + "HATA: SON TAMAMLAMA TARİHİ GEÇERSİZ. (DD-MM-YYYY FORMATINDA OLMALI...")
                due_date = input(Fore.CYAN + "Son Tamamlama Tarihi Giriniz (DD-MM-YYYY): ").strip()
                continue

        
        #DÜZENLEME DEPARTMAN SİSTEM KODLARI            
        while True:
            if department:
                try:
                    department = department.lower()
                    if department in ["a", "b", "c"]:
                        department = department.upper() if department != "a" else "A"
                        department = department.upper() if department != "b" else "B"
                        department = department.upper() if department != "c" else "C"
                        department = department.upper() if department != "A" else "A"
                        department = department.upper() if department != "B" else "B"
                        department = department.upper() if department != "C" else "C"
                        break
                    else:
                        print(Fore.RED + "HATA: GEÇERSİZ DEPARTMAN GİRİŞİ YAPTINIZ...")
                        department = input(Fore.CYAN + "Departman Seçiniz (A / B / C): ").strip().lower()
                except ValueError:
                    print(Fore.RED + "HATA: GEÇERSİZ DEPARTMAN GİRİŞİ YAPTINIZ...")
                    department = input(Fore.CYAN + "Departman Seçiniz (A / B / C): ").strip().lower()
            elif department == "":
                department = task.department
                break
            else:
                print(Fore.RED + "HATA: GEÇERSİZ DEPARTMAN GİRİŞİ YAPTINIZ...")
                department = input(Fore.CYAN + "Departman Seçiniz (A / B / C): ").strip().lower()
                continue


        
        #DÜZENLEME ÖNCELİK DURUMU SİSTEM KODLARI
        while True:
            if priority:
                try:
                    priority = priority.lower()
                    if priority in ["düşük", "orta", "yüksek"]:
                        priority = priority.upper() if priority != "düşük" else "DÜŞÜK"
                        priority = priority.upper() if priority != "orta" else "ORTA"
                        priority = priority.upper() if priority != "yüksek" else "YÜKSEK"
                        priority = priority.upper() if priority != "DÜŞÜK" else "DÜŞÜK"
                        priority = priority.upper() if priority != "ORTA" else "ORTA"
                        priority = priority.upper() if priority != "YÜKSEK" else "YÜKSEK"
                        break
                    else:
                        print(Fore.RED + "HATA: GEÇERSİZ ÖNCELİK DURUMU GİRİŞİ YAPTINIZ...")
                        priority = input(Fore.CYAN + "Öncelik Durumu Seçiniz(DÜŞÜK/ORTA/YÜKSEK): ").strip().lower()
                except ValueError:
                    print(Fore.RED + "HATA: GEÇERSİZ ÖNCELİK DURUMU GİRİŞİ YAPTINIZ...")
                    priority = input(Fore.CYAN + "Öncelik Durumu Seçiniz(DÜŞÜK/ORTA/YÜKSEK): ").strip().lower()
            elif priority == "":
                priority = task.priority
                break
            else:
                print(Fore.RED + "HATA: GEÇERSİZ ÖNCELİK DURUMU GİRİŞİ YAPTINIZ...")
                priority = input(Fore.CYAN + "Öncelik Durumu Seçiniz(DÜŞÜK/ORTA/YÜKSEK): ").strip().lower()
                continue

        
        
        task.name = name
        task.description = description
        task.due_date = due_date
        task.department = department
        task.priority = priority
        task.updated_at = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.save_tasks()
        return Fore.GREEN + f" '{task_id}' ID NUMARALI GÖREV, '{task.due_date}' TARİHİNDE BAŞARIYLA DÜZENLENDİ."
    
    #görev aratma işlemi
    def search_tasks(self, keyword: str):
        results = [task for task in self.tasks if keyword.lower() in task.name.lower() or keyword.lower() in task.description.lower()]
        if not results:
            print(Fore.YELLOW + f"Bilgi: '{keyword}' anahtar kelimesi ile eşleşen görev bulunamadı.")
            return
        print(Fore.CYAN + f"Arama Sonuçları - '{keyword}':")
        print(f"{'ID':<5} {'ADI':<17} {'AÇIKLAMA':<35} {'SON TARİH':<20} {'DEPARTMAN':<17} {'ÖNCELİK':<17} {'DURUM':<12}")
        print(Fore.YELLOW + "-" * 135)
        for task in results:
            status_icon = "✅" if task.status == "tamamlandı" else "❌"
            print(f"{task.task_id:<5} {task.name:<17} {task.description:<35} {task.due_date:<23} {task.department:<14} {task.priority:<19} {status_icon:<12}")
        print(f"\nTOPLAM GÖREV SAYISI: {len(results)}")
        input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")


    #bütün görevleri silme işlemi
    def delete_all_tasks(self):
        if not self.tasks:
            print(Fore.YELLOW + "BİLGİ: LİSTEDE SİLİNECEK GÖREV YOK...")
            return
        
        confirm = input(Fore.YELLOW + "EMİN MİSİNİZ? (E/H): ").strip().lower()
        if confirm != 'e':
            print(Fore.YELLOW + "BİLGİ: SİLME İŞLEMİ İPTAL EDİLDİ...")
            return
        
        self.deleted_tasks.extend(self.tasks)
        self.tasks.clear()
        self.save_tasks()
        print(Fore.GREEN + "BÜTÜN GÖREVLER BAŞARIYLA SİLİNDİ...")


    #seçilen görevi silme işlemi
    def delete_task(self, task_id: int) -> Optional[str]:
        
        if not self.tasks:
            print(Fore.YELLOW + "BİLGİ: LİSTEDE SİLİNECEK GÖREV YOK...")
            return
        
        
        

        task = next((t for t in self.tasks if t.task_id == task_id), None)
        if not task:
            return Fore.RED + "HATA: GÖREV ID'Sİ BULUNAMADI..."
        
        confirm = input(Fore.YELLOW + "EMİN MİSİNİZ? (E/H): ").strip().lower()
        if confirm != 'e':
            return Fore.YELLOW + "BİLGİ: SİLME İŞLEMİ İPTAL EDİLDİ..."
        
        self.tasks.remove(task)
        self.deleted_tasks.append(task)
        self.save_tasks()
        return Fore.GREEN + f" '{task_id}' ID NUMARALI GÖREV BAŞARIYLA SİLİNDİ..."
    


    
    #silinen görevleri listeleme ve geri yükleme işlemi
    def list_deleted_tasks(self):
        if not self.deleted_tasks:
            print(Fore.YELLOW + "BİLGİ: SİLİNEN GÖREV YOK...")
            return
        
        print(Fore.CYAN + f"{'ID':<5} {'ADI':<17} {'AÇIKLAMA':<35} {'SON TARİH':<20} {'DEPARTMAN':<17} {'ÖNCELİK':<17} {'DURUM':<12}")
        print(Fore.YELLOW + "-" * 135)
        for task in self.deleted_tasks:
            status_icon = "✅" if task.status == "tamamlandı" else "❌"
            print(f"{task.task_id:<5} {task.name:<17} {task.description:<35} {task.due_date:<23} {task.department:<14} {task.priority:<19} {status_icon:<12}")
        
        while True:
            try:
                task_id = int(input(Fore.CYAN + "\nGeri Yüklemek İstediğiniz Görev ID'sini Giriniz (İşlemden Çıkmak İçin: 0): ").strip())
                if task_id == 0:
                    print(Fore.YELLOW + "İŞLEM SONLANDIRILDI...")
                    return
                task = next((t for t in self.deleted_tasks if t.task_id == task_id), None)
                if not task:
                    print(Fore.RED + "HATA: GEÇERSİZ GÖREV ID'Sİ. LÜTFEN TEKRAR DENEYİN...")
                    continue
                self.deleted_tasks.remove(task)
                self.tasks.append(task)
                self.save_tasks()
                print(Fore.GREEN + f" '{task_id}' ID NUMARALI GÖREV BAŞARIYLA GERİ YÜKLENDİ...")
                break
            except ValueError:
                print(Fore.RED + "HATA: GEÇERSİZ GİRİŞ. LÜTFEN GEÇERLİ BİR SAYI GİRİN...")
        
    

    #görevleri sıralama işlemi
    def sort_tasks(self, criterion: str, order: str) -> Optional[str]:
        if criterion not in ["alfabetik", "ID bilgisi", "son tamamlama tarihi", "departman", "öncelik durumu"]:
            return Fore.RED + 'Hata: Sıralama kriteri yalnızca "alfabetik", "ID bilgisi", "son tamamlama tarihi", "departman" veya "öncelik durumu" olabilir.'
        if order not in ["artış", "azalış"]:
            return Fore.RED + 'Hata: Sıralama yönü yalnızca "artış" veya "azalış" olabilir.'
        
        reverse = (order == "azalış")
        if criterion == "alfabetik":
            self.tasks.sort(key=lambda x: x.name, reverse=reverse)
        elif criterion == "ID bilgisi":
            self.tasks.sort(key=lambda x: x.task_id, reverse=reverse)
        elif criterion == "son tamamlama tarihi":
            self.tasks.sort(key=lambda x: x.due_date, reverse=reverse)
        elif criterion == "departman":
            self.tasks.sort(key=lambda x: x.department, reverse=reverse)
        elif criterion == "öncelik durumu":
            priority_map = {"düşük": 1, "orta": 2, "yüksek": 3}
            self.tasks.sort(key=lambda x: priority_map[x.priority], reverse=reverse)
        self.save_tasks()
        return Fore.GREEN + f"Başarı: Görevler '{criterion}' kriterine göre '{order}' sıralandı."
    
    #görev tamamlanma durumunu güncelleme işlemi
    def update_task_status(self, task_id: int, status_option: int) -> Optional[str]:
        task = next((t for t in self.tasks if t.task_id == task_id), None)
        if not task:
            return Fore.RED + "HATA: GÖREV ID'Sİ BULUNAMADI..."
        if status_option not in [1, 2]:
            return Fore.RED + 'HATA: SEÇENEK YALNIZCA 1 (TAMAMLANDI) VEYA 2 (TAMAMLANMADI) OLABİLİR...'
        
        task.status = "tamamlandı" if status_option == 1 else "tamamlanmadı"
        task.updated_at = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.save_tasks()
        return Fore.GREEN + f" '{task_id}' ID NUMARALI GÖREV GÜNCELLENDİ..."
    
    #görevleri tamamlanma durumuna göre filtreleme işlemi
    def filter_tasks_by_status(self, status_option: int):
        if status_option not in [1, 2, 3]:
            print(Fore.RED + 'HATA: SEÇENEK YALNIZCA 1 (TAMAMLANDI), 2 (TAMAMLANMADI) VEYA 3 (TÜMÜ) OLABİLİR...')
            return
        if status_option == 1:
            filtered_tasks = [task for task in self.tasks if task.status == "tamamlandı"]
            status_text = Fore.GREEN + "\nTAMAMLANAN GÖREVLER"
           
        elif status_option == 2:
            filtered_tasks = [task for task in self.tasks if task.status == "tamamlanmadı"]
            status_text = Fore.RED + "\nTAMAMLANMAYAN GÖREVLER"
            
        else:
            filtered_tasks = self.tasks
            status_text = Fore.YELLOW + "\nTÜM GÖREVLER"
            
        
        if not filtered_tasks:
            print(Fore.YELLOW + f"\nBİLGİ: ARANAN STATÜDE İÇERİK BULUNAMADI.")
            return
        
        print(Fore.CYAN + f"{status_text}:")
        print(Fore.BLUE + f"{'ID':<5} {'ADI':<15} {'AÇIKLAMA':<30} {'SON TARİH':<20} {'DEPARTMAN':<17} {'ÖNCELİK':<15} {'DURUM':<10}")
        print(Fore.YELLOW + "-" * 135)
        for task in filtered_tasks:
            status_icon = "✅" if task.status == "tamamlandı" else "❌"
            print(f"{task.task_id:<5} {task.name:<15} {task.description:<30} {task.due_date:<24} {task.department:<13} {task.priority:<17} {status_icon:<12}")
        

    #görevleri dosyaya kaydetme işlemi
    def save_tasks_to_file(self, filename: str) -> Optional[str]:
        if not filename.strip():
            return Fore.RED + "HATA: DOSYA ADI BOŞ OLAMAZ..."
        if not re.match(r'^[\w\-]+$', filename):
            return Fore.RED + "HATA: DOSYA ADINA SADECE HARF, RAKAM, ALT ÇİZGİ (_) VE TİRE (-) KARAKTERLERİ İZİN VERİLİR..."
        if os.path.exists(filename):
            confirm = input(Fore.YELLOW + "DOSYA ZATEN MEVCUT, ÜZERİNE YAZMAK İSTER MİSİNİZ? (E/H): ").strip().lower()
            if confirm != 'e':
                return Fore.YELLOW + "BİLGİ: DOSYA KAYDETME İŞLEMİ İPTAL EDİLDİ..."
        
        with open(filename, "w", encoding="utf-8") as f:
            data = [task.to_dict() for task in self.tasks]
            json.dump(data, f, ensure_ascii=False, indent=4)
        return Fore.GREEN + f"Başarı: Görevler '{filename}' dosyasına kaydedildi."
    
    #kaydedilmiş dosyaları listeleme işlemi
    def list_saved_files(self):
        files = [f for f in os.listdir() if os.path.isfile(f) and f.endswith(".json")]
        if not files:
            print(Fore.YELLOW + "Bilgi: Kaydedilmiş dosya yok.")
            return
        print("")
        print(f"{Fore.BLUE + 'DOSYA ADI':<35} {Fore.BLUE + 'OLUŞTURMA TARİHİ':<30}")
        print(Fore.YELLOW + "-" * 70)
        for file in files:
            creation_time = datetime.datetime.fromtimestamp(os.path.getctime(file)).strftime("%Y-%m-%d %H:%M:%S")
            print(f"{file:<30} {creation_time:<30}")
        input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")

    #kaydedilmiş dosyaları düzenleme işlemi
    def edit_saved_file(self, file_index: int, new_filename: str) -> Optional[str]:
        files = [f for f in os.listdir() if os.path.isfile(f) and f.endswith(".json")]
        if file_index < 1 or file_index > len(files):
            return Fore.RED + "Hata: Geçersiz dosya numarası."
        if not new_filename.strip():
            return Fore.RED + "Hata: Dosya adı boş olamaz."
        if not re.match(r'^[\w\-]+$', new_filename):
            return Fore.RED + "Hata: Dosya adına sadece harf, rakam, alt çizgi (_) ve tire (-) karakterleri izin verilir."
        if os.path.exists(new_filename):
            confirm = input(Fore.YELLOW + "Dosya zaten var, üzerine yazmak istiyor musunuz? (E/H): ").strip().lower()
            if confirm != 'e':
                return Fore.YELLOW + "Bilgi: Dosya düzenleme işlemi iptal edildi."
        
        old_filename = files[file_index - 1]
        os.rename(old_filename, new_filename)
        return Fore.GREEN + f"Başarı: Dosya '{old_filename}' '{new_filename}' olarak değiştirildi."
    
    #kaydedilmiş dosyaları silme işlemi
    def delete_saved_file(self, file_index: int) -> Optional[str]:
        files = [f for f in os.listdir() if os.path.isfile(f) and f.endswith(".json")]
        if file_index < 1 or file_index > len(files):
            return Fore.RED + "Hata: Geçersiz dosya numarası."
        
        confirm = input(Fore.YELLOW + "Emin misiniz? (E/H): ").strip().lower()
        if confirm != 'e':
            return Fore.YELLOW + "Bilgi: Dosya silme işlemi iptal edildi."
        
        filename = files[file_index - 1]
        os.remove(filename)
        return Fore.GREEN + f"Başarı: Dosya '{filename}' silindi."  
    
# Ana menü düzenleme fonksiyonları

def main_menu():
    manager = TaskManager()
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.MAGENTA + Style.BRIGHT + "=== Görev Listeleme Uygulaması ===")
        print(Fore.MAGENTA + Style.BRIGHT + "1. Görev Ekleme")
        print(Fore.MAGENTA + Style.BRIGHT + "2. Görev Listeleme")
        print(Fore.MAGENTA + Style.BRIGHT + "3. Görev Düzenleme")
        print(Fore.MAGENTA + Style.BRIGHT + "4. Görev Arama")
        print(Fore.MAGENTA + Style.BRIGHT + "5. Seçilen Görevi Silme")
        print(Fore.MAGENTA + Style.BRIGHT + "6. Tüm Görevleri Silme")
        print(Fore.MAGENTA + Style.BRIGHT + "7. Son Silinen Görevleri Geri Yükleme")
        print(Fore.MAGENTA + Style.BRIGHT + "8. Görevleri Sıralama")
        print(Fore.MAGENTA + Style.BRIGHT + "9. Görev Tamamlanma Durumunu Güncelleme")
        print(Fore.MAGENTA + Style.BRIGHT + "10. Görevleri Tamamlanma Durumuna Göre Filtreleme")
        print(Fore.MAGENTA + Style.BRIGHT + "11. Görevleri Dosyaya Kaydetme")
        print(Fore.MAGENTA + Style.BRIGHT + "12. Kaydedilen Dosyaları Listeleme")
        print(Fore.MAGENTA + Style.BRIGHT + "13. Kaydedilen Dosyaları Düzenleme")
        print(Fore.MAGENTA + Style.BRIGHT + "14. Kaydedilen Dosyaları Silme")
        print(Fore.MAGENTA + Style.BRIGHT + "15. Çıkış Yapma")
        
        choice = input(Fore.CYAN + "\nBir seçenek girin (1-14): ").strip()
        
        if choice == '1':

            name = input("Görev Adı: ").strip()
            description = input("Açıklama: ").strip()
            due_date = input("Son Tamamlama Tarihi (DD-MM-YYYY): ").strip()
            department = input("Departman Giriniz (A / B / C): ").strip()
            priority = input("Öncelik Durumu (DÜŞÜK / ORTA / YÜKSEK): ").strip()
            message = manager.add_task(name, description, due_date, department, priority)
            print(message)
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '2':
            manager.list_tasks()
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '3': 
            try:
                manager.list_tasks()
                task_id = int(input(Fore.CYAN + "Düzenlemek İstediğiniz Görevin ID'si: ").strip())
                name = input("Yeni Görev Adı: ").strip()
                description = input("Yeni Açıklama: ").strip()
                due_date = input("Yeni Son Tamamlama Tarihi (DD-MM-YYYY): ").strip()
                department = input("Yeni Departman (A / B / C): ").strip()
                priority = input("Yeni Öncelik Durumu (DÜŞÜK / ORTA / YÜKSEK): ").strip()
                message = manager.edit_task(task_id, name, description, due_date, department, priority)
                print(message)
            except ValueError:
                print(Fore.GREEN + "DÜZENLEME İŞLEMİNİZ GERÇEKLEŞTİRİLDİ...")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '4':
            keyword = input("Arama Anahtar Kelimesi: ").strip()
            manager.search_tasks(keyword)
        
        elif choice == '5':
            try:
                manager.list_tasks()
                message = manager.delete_task(int(input(Fore.CYAN + "Silmek İstediğiniz Görev ID'si: ").strip()))
                print(message)
            except ValueError:
                print(Fore.RED + "Hata: Geçersiz ID tespit edildi.")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")

        elif choice == '6':
            manager.delete_all_tasks()
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")

        
        elif choice == '7':
            manager.list_deleted_tasks()
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")


            

        
        elif choice == '8':
            criterion = input("Sıralama Kriteri (alfabetik/ID bilgisi/son tamamlama tarihi/departman/öncelik durumu): ").strip()
            order = input("Sıralama Yönü (artış/azalış): ").strip()
            message = manager.sort_tasks(criterion, order)
            print(message)
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '9':
            try:
                manager.list_tasks()
                print("")
                task_id = int(input(Fore.CYAN + "Durumunu güncellemek istediğiniz Görev ID'si: ").strip())
                status_option = int(input(Fore.YELLOW + "Yeni Durum ( (1): TAMAMLANDI, (2): TAMAMLANMADI): ").strip())
                message = manager.update_task_status(task_id, status_option)
                print(message)
            except ValueError:
                print(Fore.RED + "HATA: GEÇERSİZ ID GİRİŞİ...")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '10':
            try:
                status_option = int(input("Filtreleme Seçeneği (1: tamamlanan görevler, 2: tamamlanmayan görevler, 3: tüm görevler): ").strip())
                manager.filter_tasks_by_status(status_option)
            except ValueError:
                print(Fore.RED + "HATA: GEÇERSİZ SEÇENEK GİRİŞİ...")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '11':
            filename = input("Dosya Adı (örnek: görevler.py): ").strip()
            message = manager.save_tasks_to_file(filename)
            print(message)
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '12':
            manager.list_saved_files()
        
        elif choice == '13':
            try:
                manager.list_saved_files()
                file_index = int(input("Düzenlemek istediğiniz dosya numarası: ").strip())
                new_filename = input("Yeni Dosya Adı: ").strip()
                message = manager.edit_saved_file(file_index, new_filename)
                print(message)
            except ValueError:
                print(Fore.RED + "Hata: Geçersiz Giriş.")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '14':
            try:
                manager.list_saved_files()
                file_index = int(input("Silmek istediğiniz dosya numarası: ").strip())
                message = manager.delete_saved_file(file_index)
                print(message)
            except ValueError:
                print(Fore.RED + "Hata: Geçersiz Giriş.")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        elif choice == '15':
            confirm = input(Fore.YELLOW + "Çıkmak istediğinize emin misiniz? (E/H): ").strip().lower()
            if confirm == 'e':
                print(Fore.GREEN + "Çıkış yapılıyor...")
                sys.exit(0)
            else:
                print(Fore.YELLOW + "Bilgi: Çıkış İşlemi İptal Edildi.")
                input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        else:
            print(Fore.RED + "Hata: Geçersiz Seçenek.")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
if __name__ == "__main__":
    main_menu()




