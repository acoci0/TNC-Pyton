
#A.COCI 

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

    # Görevleri dosyadan yükleme işlemi
    def load_tasks(self):
        if os.path.exists("tasks.json"):
            with open("tasks.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(task) for task in data.get("tasks", [])]
                self.next_id = data.get("next_id", 1)

    # Görevleri dosyaya kaydetme işlemi
    def save_tasks(self):
        with open("tasks.json", "w", encoding="utf-8") as f:
            data = {
                "tasks": [task.to_dict() for task in self.tasks],
                "next_id": self.next_id
            }
            json.dump(data, f, ensure_ascii=False, indent=4)


    # Yeni görev ekleme işlemi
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

                
        # Benzersiz ID oluşturma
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
                print(Fore.YELLOW + f"\nTOPLAM GÖREV SAYISI: {len(self.tasks)}")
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
        return Fore.GREEN + f" '{task_id}' ID NUMARALI GÖREV, '{datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}' TARİHİNDE BAŞARIYLA DÜZENLENDİ."
    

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
        
    
    # görevleri sıralama işlemi
        # görevleri sıralama işlemi
    def sort_tasks(self, criterion: str, order: str):
        if not self.tasks:
            return Fore.YELLOW + "BİLGİ: SIRALANACAK GÖREV YOK..."

        # Kullanıcı girdisini normalize et
        order = order.strip().lower()
        criterion = criterion.strip().lower()

        # Sıralama yönünü belirle
        if order in ["artan", "+"]:
            reverse = False
        elif order in ["azalan", "-", "azaliş", "azalış"]:  # yanlış yazım ihtimalleri de eklendi
            reverse = True
        else:
            return Fore.RED + 'HATA: SIRALAMA TARZI "ARTAN" VEYA "AZALAN" OLMALI (alternatif olarak + / - yazabilirsiniz).'

        # Tarih stringlerini datetime'a çevirme yardımcı fonksiyonu
        def parse_date(date_str):
            try:
                return datetime.datetime.strptime(date_str, "%d-%m-%Y")
            except Exception:
                return datetime.datetime.max  # geçersiz tarihleri sona at

        if criterion == "id numarası":
            self.tasks.sort(key=lambda x: x.task_id, reverse=reverse)
        elif criterion == "ad":
            self.tasks.sort(key=lambda x: x.name.lower(), reverse=reverse)
        elif criterion == "departman":
            self.tasks.sort(key=lambda x: x.department.lower(), reverse=reverse)
        elif criterion == "öncelik durumu":
            priority_map = {"DÜŞÜK": 1, "ORTA": 2, "YÜKSEK": 3}
            self.tasks.sort(key=lambda x: priority_map.get(x.priority.upper(), 99), reverse=reverse)
        elif criterion == "son tamamlama tarihi":
            self.tasks.sort(key=lambda x: parse_date(x.due_date), reverse=reverse)
        else:
            return Fore.RED + f"HATA: '{criterion}' KRİTERİ GEÇERSİZ!"

        self.save_tasks()
        return Fore.GREEN + f"GÖREVLER '{criterion.upper()}' KRİTERİNE GÖRE {'AZALAN' if reverse else 'ARTAN'} OLARAK SIRALANDI."

    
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
        return Fore.GREEN + f"GÖREVLER '{filename}' ADLI DOSYAYA BAŞARIYLA KAYDEDİLDİ..."
    

    #kaydedilmiş dosyaları listeleme işlemi
    def list_saved_files(self):
        files = [f for f in os.listdir() if os.path.isfile(f) and f.endswith(".json")]
        if not files:
            print(Fore.YELLOW + "BİLGİ: KAYDEDİLMİŞ DOSYA YOK...")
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
            return Fore.RED + "HATA: GEÇERSİZ DOSYA NUMARASI..."
        if not new_filename.strip():
            return Fore.RED + "HATA: DOSYA ADI BOŞ OLAMAZ..."
        if not re.match(r'^[\w\-]+$', new_filename):
            return Fore.RED + "HATA: DOSYA ADINA SADECE HARF, RAKAM, ALT ÇİZGİ (_) VE TİRE (-) KARAKTERLERİ İZİN VERİLİR..."
        if os.path.exists(new_filename):
            confirm = input(Fore.YELLOW + "Dosya zaten var, üzerine yazmak istiyor musunuz? (E/H): ").strip().lower()
            if confirm != 'e':
                return Fore.YELLOW + "BİLGİ: DOSYA ADI GÜNCELLEME İŞLEMİ İPTAL EDİLDİ..."
        
        old_filename = files[file_index - 1]
        os.rename(old_filename, new_filename)
        return Fore.GREEN + f" ADI '{old_filename}' OLAN DOSYANIN ADI '{new_filename}' OLARAK GÜNCELLENDİ..."
    

    #kaydedilmiş dosyaları silme işlemi
    def delete_saved_file(self, file_index: int) -> Optional[str]:
        files = [f for f in os.listdir() if os.path.isfile(f) and f.endswith(".json")]
        if file_index < 1 or file_index > len(files):
            return Fore.RED + "HATA: GEÇERSİZ DOSYA NUMARASI..."
        
        confirm = input(Fore.YELLOW + "Emin misiniz? (E/H): ").strip().lower()
        if confirm != 'e':
            return Fore.YELLOW + "BİLGİ: DOSYA SİLME İŞLEMİ İPTAL EDİLDİ..."
        
        filename = files[file_index - 1]
        os.remove(filename)
        return Fore.GREEN + f" '{filename}' ADLI DOSYA BAŞARIYLA SİLİNDİ..."  
    


# Menüde Kullanıcı Arayüzü İşlemleri

def main_menu():
    manager = TaskManager()
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.BLUE + Style.BRIGHT + "=== GÖREV LİSTELEME UYGULAMASI ===")
        print(Fore.MAGENTA + Style.BRIGHT + "\n1) YENİ GÖREV EKLEME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n2) GÖREVLERİ LİSTELEME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n3) GÖREV DÜZENLEME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n4) GÖREV ARAMA")
        print(Fore.MAGENTA + Style.BRIGHT + "\n5) GÖREV SİLME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n6) TÜM GÖREVLERİ SİLME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n7) SİLİNEN GÖREVİ GERİ YÜKLEME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n8) GÖREVLERİ SIRALAMA")
        print(Fore.MAGENTA + Style.BRIGHT + "\n9) GÖREV TAMAMLANMA DURUMUNU GÜNCELLEME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n10) GÖREVLERİ TAMAMLANMA DURUMUNA GÖRE FİLTRELEME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n11) GÖREVLERİ DOSYAYA KAYDETME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n12) KAYDEDİLMİŞ DOSYALARI LİSTELEME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n13) KAYDEDİLMİŞ DOSYALARI DÜZENLEME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n14) KAYDEDİLMİŞ DOSYALARI SİLME")
        print(Fore.MAGENTA + Style.BRIGHT + "\n15) ÇIKIŞ YAP")
        
        choice = input(Fore.CYAN + "\nBİR İŞLEM SEÇİN (1-15): ").strip()
        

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
                print(Fore.RED + "HATA: GEÇERSİZ ID TESPİT EDİLDİ...")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")


        elif choice == '6':
            manager.delete_all_tasks()
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")

        
        elif choice == '7':
            manager.list_deleted_tasks()
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")


        elif choice == '8':
            criterion = input("Sıralama Kriteri ( ID Numarası / Son Tamamlama Tarihi / Departman /Öncelik Durumu ): ").strip()
            order = input("Sıralama Yönü ( ARTAN (+) / AZALAN (-) ): ").strip()
            message = manager.sort_tasks(criterion, order)
            print(message)
            manager.list_tasks()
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
                status_option = int(input("Filtreleme Seçeneği (TAMAMLANAN GÖREVLER:(1) / TAMAMLANMAYAN GÖREVLER:(2) / TÜM GÖREVLER:(3)): ").strip())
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
                file_index = int(input("Düzenlemek İstediğiniz Dosya Numarası: ").strip())
                new_filename = input("Yeni Dosya Adı: ").strip()
                message = manager.edit_saved_file(file_index, new_filename)
                print(message)
            except ValueError:
                print(Fore.RED + "HATA: GEÇERSİZ GİRİŞ.")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        

        elif choice == '14':
            try:
                manager.list_saved_files()
                file_index = int(input("Silmek istediğiniz dosya numarası: ").strip())
                message = manager.delete_saved_file(file_index)
                print(message)
            except ValueError:
                print(Fore.RED + "HATA: GEÇERSİZ GİRİŞ.")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        

        elif choice == '15':
            confirm = input(Fore.YELLOW + "Çıkmak istediğinize emin misiniz? (E/H): ").strip().lower()
            if confirm == 'e':
                print(Fore.GREEN + "ÇIKIŞ YAPILIYOR...")
                sys.exit(0)
            else:
                print(Fore.YELLOW + "BİLGİ: ÇIKIŞ İŞLEMİ İPTAL EDİLDİ...")
                input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")
        
        else:
            print(Fore.RED + "HATA: GEÇERSİZ SEÇENEK. LÜTFEN 1-15 ARASINDA BİR SEÇENEK GİRİN...")
            input(Fore.CYAN + "\nMENÜYE DÖNMEK İÇİN ENTER'A BASIN...")


if __name__ == "__main__":
    main_menu()

