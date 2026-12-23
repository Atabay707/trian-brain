import tkinter as tk
from tkinter import messagebox, ttk
import random
import time
import os
from functools import partial
from tkinter import messagebox, simpledialog

class AgentTrainer:
    def __init__(self, root):
        self.root = root
        self.root.title("Kämilleşdiriji simulýator")
        self.root.geometry("650x850")
        self.records_file = "records.txt"
        self.shapes = ["●", "■", "▲", "◆", "★", "✖", "✚", "⬢", "▲"]
        self.colors = ["gyzyl", "gök", "ýaşyl", "mämişi", "gyrmyzy", "gara"]
        self.color_names_ru = {
            "gyzyl": "GYZYL",
            "gök": "GÖK",
            "ýaşyl": "ÝAŞYL",
            "mämişi": "MÄMMIŞI REŇK",
            "gyrmyzy": "MELEWŞE",
            "gara": "GARA",
        }
        
        
        self.audio_words = ["Uçar", "Degirmen", "Dost", "Apelsin", "Guş", "Ruçka", "Çyra", "Kagyz", "Stol", "Banka"]
        self.visual_words = ["Pişik", "Kartoşka", "Ýaprak", "Maşyn", "Çaýnik", "Gül", "Kalkulýator", "Aýak", "Hat", "Penjire"]
        self.memory_timer = None
        self.show_start_screen()

    def clear_window(self):
        
        if self.memory_timer:
            self.root.after_cancel(self.memory_timer)
            self.memory_timer = None
        for widget in self.root.winfo_children():
            widget.destroy()

    def add_exit_button(self):
        """MENÝU"""
        tk.Button(self.root, text="⬅ MENÝU ", font=("Arial", 10), 
                  bg="#ecf0f1", command=self.show_start_screen).pack(side="bottom", pady=20)

    def show_start_screen(self):
        self.clear_window()
        
        
        self.root.geometry("950x850") 
        
        
        frame = tk.Frame(self.root)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="KÄMMILEŞDIRIJI SİMULÝATOR", font=("Arial", 24, "bold"), fg="#2c3e50").pack(pady=20)

        grid_frame = tk.Frame(frame)
        grid_frame.pack(fill="both", expand=True)

        
        grid_frame.columnconfigure(0, weight=1, minsize=420)
        grid_frame.columnconfigure(1, weight=1, minsize=420)

        categories = {
            "ÜNS WE GÖZEGÇILIK": [
                ("Ünsüň jemlenmesi", "#E74C3C", self.explain_u4),
                ("Şulte tablisalary", "#4CAF50", self.explain_u5),
                ("Strup‑test", "#34495E", self.explain_u18),
                ("Suratlar (5 sek)", "#D35400", self.explain_u30),
            ],
            " OPERATIW TÜRGENLEŞIK": [
                ("Yzarlaýany tana (Sležka)", "#D35400", self.explain_surveillance),
                ("Sosial inženeriýa", "#E67E22", self.explain_social_eng),
                ("Morze elipbiýi", "#3498DB", self.explain_morse),
                ("Synçylyk", "#9C27B0", self.explain_u17),
            ],
            " PSIHOLOGIÝA WE ÝAT": [
                ("TEST: EŞIDIŞMI ÝA‑DA GÖRÜŞMI?", "#7F8C8D", self.explain_test),
                ("Dört tegelek", "#1ABC9C", self.explain_u13),
                ("Ýatlama", "#FF9800", self.explain_u9),
                ("Uýgunlaşma", "#2196F3", self.explain_u15),
            ],
            " REAKSIÝA WE RAHATLANMAK": [
                ("Reaksiýa çaltlygy", "#16A085", self.explain_u29),
                ("Ýüz mimikasy", "#8E44AD", self.explain_book_u1),
                ("Dartgyngynlylyk we Rahatlanmak", "#2E86C1", self.explain_book_u3),
                ("Ýaşyl reňki tut!", "#27AE60", self.explain_reaction_speed),  
            ]
        }

        row, col = 0, 0
        for cat_name, exercises in categories.items():
            cat_box = tk.LabelFrame(grid_frame, text=cat_name, font=("Arial", 11, "bold"), padx=10, pady=10, fg="#34495e")
            cat_box.grid(row=row, column=col, padx=15, pady=10, sticky="nsew")
            
            for text, color, cmd in exercises:
                
                tk.Button(cat_box, text=text, font=("Arial", 10, "bold"), bg=color, fg="white", 
                          width=40, height=2, relief="flat", command=cmd).pack(pady=4, fill="x")
            
            col += 1
            if col > 1:
                col = 0
                row += 1

        # tk.Button(frame, text=" ", font=("Arial", 0, "bold"), width=0, height=0, command=self.show_records).pack(pady=0)

        
        # exercises = [
        #     ("TEST: EŞIDIŞMI ÝA‑DA GÖRÜŞMI?", "#7F8C8D", self.explain_test),
        #     ("M.N. №13: Dört tegelek (Stanislawski)", "#1ABC9C", self.explain_u13),
        #     ("M.N. №20: Yzyňda barla (Sležka)", "#D35400", self.explain_surveillance),
        #     ("M.N. №21: Sosial inženeriýa", "#E67E22", self.explain_social_eng),
        #     ("M.N. №22: Morze elipbiýi", "#3498DB", self.explain_morse),
        #     ("M.N. №4: Ünsüň jemlenmesi", "#E74C3C", self.explain_u4),
        #     ("M.N. №5: Şulte tablitsalary", "#4CAF50", self.explain_u5),
        #     ("M.N. №9: Ýatlama", "#FF9800", self.explain_u9),
        #     ("M.N. №15: Akkomodasiýa", "#2196F3", self.explain_u15),
        #     ("M.N. №17: Synçgyrlyk", "#9C27B0", self.explain_u17),
        #     ("M.N. №18: Strup‑test (gapma‑garşylyk)", "#34495E", self.explain_u18),
        #     ("M.N. №29: Reaksiýa çaltlygy (dialog)", "#16A085", self.explain_u29),
        #     ("M.N. №1: Grimasa (dartgynlygy aýyrmak)", "#8E44AD", self.explain_book_u1),
        #     ("M.N. №3: Dartyngynlylyk we rahatlanmak", "#2E86C1", self.explain_book_u3),
        #     ("M.N. №30: Suratlar (5 sek)", "#D35400", self.explain_u30),
        # ]

        # for text, color, cmd in exercises:
        #     f = tk.Frame(frame, pady=2)
        #     f.pack(fill="x")
        #     tk.Button(f, text=text, font=("Arial", 11, "bold"), bg=color, fg="white", 
        #               width=38, height=2, command=cmd).pack()

        # tk.Button(frame, text="REKORDLAR", width=20, command=self.show_records, pady=10).pack(pady=15)

    # Dusundirisler
    def explain_test(self):
        info = "PEÝDASY: Ýadyň görnüşini kesgitleýär. Haýsy kabul ediş usulyňyz has güýçlüdigini görkezýär."
        if messagebox.askokcancel("Ýat testi", info + "\n\nBAŞLAÝYNMY?"): self.start_memory_test()

    def explain_u13(self):
        info = ("PEÝDASY: Stanislawskiniň usuly «ünsi» dolandyrmagy öwredýär.\n\n"
                "Daşky dünýä bilen içki ýagdaýyň arasynda bada‑bat geçmegi ösdürýär.")
        if messagebox.askokcancel("M.N. №13", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_circles_setup()

    def explain_surveillance(self):
        info = ("PEÝDASY: Kontrrazwedka ukyby.\n\n"
                "Wezipe: Köçede ýöräniňizde adamlaryň ID-sini ýatda saklaň. "
                "Eger bir ID 3 gezekden köp gaýtalansa — 'S' düwmesine basyň!")
        if messagebox.askokcancel("M.N. №20", info + "\n\nBAŞLAÝYNMY?"):
            self.start_surveillance_setup()

    def explain_u4(self):
        info = "PEÝDASY: Uzak wagtlaýyn üns jemlemek (4–10 min). Erki we obýektden uzak wagt ünsüňi sowmazlygy ösdürýär."
        if messagebox.askokcancel("M.N. №4", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_u4_setup()

    def explain_u5(self):
        info = "PEÝDASY: Periferiýa görüşi we maglumat gözleg tizligini ösdürýär."
        if messagebox.askokcancel("M.N. №5", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_shulte_setup()

    def explain_u9(self):
        info = "PEÝDASY: Şeýle suratlary diňe tanamak däl-de, ýatdan işjeň «çekmegi» (täsiri dikeltmegi) ösdürýär."
        if messagebox.askokcancel("M.N. №9", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_u9_setup()

    def explain_u15(self):
        info = "PEÝDASY: Göz üçin gimnastika. Syn ediş aralygy çalt üýtgände görüşiň aýdyňlygyny gowulandyrýar."
        if messagebox.askokcancel("M.N. №15", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_u15_setup()

    def explain_u17(self):
        info = "PEÝDASY: Bada‑bat synçylygy ösdürýär. Predmetiň möhüm detalyny sekuntlaryň içinde ýatda saklamagy öwredýär."
        if messagebox.askokcancel("M.N. №17", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_u17_setup()

    def explain_u18(self):
        info = ("PEÝDASY: Ünsüň jemlenmesini we awtomatiki reaksiýany basyp saklamagy türgenleşdirýär.\n\n"
                "Wezipe: ýazylan sözi däl-de, HARPYŇ REŇKINI basyň.")
        if messagebox.askokcancel("M.N. №18", info + "\n\nBAŞLAÝYNMY?"):
            self.start_stroop_setup()

    def explain_u29(self):
        info = (
            "PEÝDASY: Gürrüňdeşlikde reaksiýanyň çaltlygyny türgenleşdirýär.\n\n"
            "Mazmuny: şol wagt jogap tapyp bolmadyk garşydaş sözüni peýda bolar.\n"
            "Soňra çalt (arakesmesiz, seljermesiz) mümkin boldugyça köp jogap görnüşini ýazyň,\n"
            "ahyrda — «özüňize degişli dälini» çyzyň we 2–5 iň gowy taýýarlygy galdyryň."
        )
        if messagebox.askokcancel("M.N. №29", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_u29_setup()

    def explain_book_u1(self):
        info = (
            "KITAP (aktýorlyk türgenleşigi). M.N. 1 «Grimasa».\n\n"
            "PEÝDASY: ýüz dartgynlygyny aýyrýar, janly mimikany gaýtaryp berýär.\n"
            "Format: taýmerli birnäçe gysga ädim."
        )
        if messagebox.askokcancel("M.N. №1 (kitapdan)", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_book_u1_setup()

    def explain_book_u3(self):
        info = (
            "KITAP (aktýorlyk türgenleşigi).  «Dartgynlanmak we rahatlanmak».\n\n"
            "PEÝDASY: bedeniň dartgynly ýerlerini tapmaga we bedendäki dartgynlygy düşürmäge kömek edýär.\n"
            "Format: wagtly gaýtalamalar (dart → boşat)."
        )
        if messagebox.askokcancel("M.N. №3 ", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_book_u3_setup()

    def explain_u30(self):
        info = (
            "PEÝDASY: görüş ýadyny we tanamak tizligini türgenleşdirýär.\n\n"
            "Düzgün: surat birnäçe sekunt görkezilýär, soň ýitýär.\n"
            "Görkezilen suraty saýlamaly."
        )
        if messagebox.askokcancel("M.N. №30", info + "\n\nŞertleri sazlap BAŞLAÝYNMY?"):
            self.start_u30_setup()
    
    def explain_reaction_speed(self):
        info = (
            "PEÝDASY: Reaksiýanyň ýokary çaltlygyny we ünsüň taýýarlygyny türgenleşdirýär.\n\n"
            "ŞERTI:\n"
            "1. Ekran GYZYL reňkde wagty garaşyň.\n"
            "2. Ekran ÝAŞYL reňke öwürlen badyna BASYŇ düwmesine basyň!\n"
            "3. Ýaşyl reňk ýanmanka bassaňyz — jerime berler."
        )
        if messagebox.askokcancel("Ýaşyl reňki tut!", info + "\n\nBAŞLAÝYNMY?"):
            self.start_reaction_game()

     # --- Sosial inze ---
    def explain_social_eng(self):
        info = ("PEÝDASY: Açyk çeşmelerden maglumat ýygnamak we kiber-logika.\n\n"
                "WEZIPE: Nyşanyň şahsy maglumatlary we haker maslahaty esasynda\n"
                "kriptografik taýdan üýtgedilen paroly çaklaň.\n\n"
                "ŞERTLER:\n"
                "1. Operatiw wagt: 30 sekunt.\n"
                "2. Parollarda baş harplar, sanlar we simwollar (@, #, !, $) bolup biler.\n"
                "3. Ýalňyşsaňyz, sistema anti-bruteforce sebäpli 4 sekunt doňar.")
        if messagebox.askokcancel("Ýumuş №2", info + "\n\nBAŞLAÝYNMY?"):
            self.start_social_eng()

    def start_social_eng(self):
        self.clear_window()
        
        
        first_names = ["Arslan", "Batyr", "Döwlet", "Kerim", "Mergen"]
        last_names = ["Saparow", "Alyýew", "Garaýew", "Myradow", "Orazow"]
        dog_names = ["Wepaly", "Galkan", "Garagöz", "Arslan"]
        teams = ["Ahal", "Merw", "Kopetdag", "Nebitci"]
        years = [str(y) for y in range(1985, 2010)]
        code_words = ["Admin", "Cyber", "Secret", "Secure", "Shadow"]
        
        
        target = {
            "name": random.choice(first_names),
            "surname": random.choice(last_names),
            "dog": random.choice(dog_names),
            "team": random.choice(teams),
            "year": random.choice(years),
            "code": random.choice(code_words)
        }
        
        
        short_year = target["year"][-2:]
        
        
        def to_leet(text):
            trans = str.maketrans({"A": "4", "a": "4", "E": "3", "e": "3", "S": "5", "s": "5", "O": "0", "o": "0", "I": "1", "i": "1"})
            return text.translate(trans)

        
        logic_pool = [
            (f"{target['name']}{short_year}!", "Ady + Gysga Ýyl + !", False),
            (f"{to_leet(target['code'])}@{target['year']}", "Leet-Code + @ + Doly Ýyl", True),
            (f"{target['surname'].lower()}_{target['team']}", "Familiýa (kiçi harp) + _ + Topar", False),
            (f"{to_leet(target['dog'])}#{short_year}", "Leet-Iti + # + Gysga Ýyl", True),
            (f"{target['team']}${to_leet(target['name'])}", "Topar + $ + Leet-Ady", True),
            (f"{target['year']}_{target['code'].lower()}!", "Doly Ýyl + Code (kiçi harp) + !", False)
        ]
        
        self.correct_password, self.hint_text, is_leet_used = random.choice(logic_pool)
        
       
        leet_status = "\n MASLAHAT: Käbir harplar sanyň ýerine ýazylan (A->4, E->3, S->5, O->0, I->1)!" if is_leet_used else ""
        
        self.attempts = 3
        self.time_left = 30 
        self.social_timer_id = None 

        
        self.root.config(bg="#1a1a1a")
        
        tk.Label(self.root, text="OSINT & SOCIAL ENGINEERING", font=("Courier", 18, "bold"), fg="#2ecc71", bg="#1a1a1a").pack(pady=10)
        
        self.timer_label = tk.Label(self.root, text=f"SISTEMA BLOKLANMAGA: {self.time_left} s.", font=("Courier", 12, "bold"), fg="#e74c3c", bg="#1a1a1a")
        self.timer_label.pack()

        box = tk.Frame(self.root, bg="#2c3e50", padx=15, pady=15, bd=1, relief="solid")
        box.pack(pady=10, fill="x", padx=30)
        
        tk.Label(box, text="NYŞANYŇ DOSÝESY (INTELLIGENCE REPORT):", font=("Courier", 11, "bold"), bg="#2c3e50", fg="#2ecc71").pack(anchor="w")
        
        intel_text = (
            f"• Ady / Familiýasy: {target['name']} {target['surname']}\n"
            f"• Otag iti (Kiti):   {target['dog']}\n"
            f"• Söýgütli topary:   {target['team']}\n"
            f"• Doglan ýyly:       {target['year']}\n"
            f"• Korporatiw kod:    {target['code']}"
        )
        tk.Label(box, text=intel_text, bg="#2c3e50", fg="#ecf0f1", font=("Courier", 11), justify="left").pack(pady=5, anchor="w")

        
        tk.Label(self.root, text=f"Haker görkezmesi: {self.hint_text}{leet_status}", 
                 font=("Arial", 10, "bold italic"), fg="#f1c40f", bg="#1a1a1a", wraplength=450, justify="center").pack(pady=5)
        
        self.pass_entry = tk.Entry(self.root, font=("Courier", 20, "bold"), width=20, justify="center", bg="#262626", fg="#2ecc71", insertbackground="#2ecc71", bd=1, relief="solid")
        self.pass_entry.pack(pady=10)
        self.pass_entry.focus_set()

        self.btn_hack = tk.Button(self.root, text="PAROLY DÖW [BRUTE]", bg="#c0392b", fg="white", 
                                  font=("Courier", 12, "bold"), width=24, height=2, bd=0, cursor="hand2", command=self.check_password)
        self.btn_hack.pack(pady=5)
        
        self.root.bind('<Return>', lambda e: self.check_password())
        
        self.update_social_timer()
        self.add_exit_button()

    def update_social_timer(self):
        if hasattr(self, 'timer_label') and self.timer_label.winfo_exists():
            if self.time_left > 0:
                self.time_left -= 1
                self.timer_label.config(text=f"SISTEMA BLOKLANMAGA: {self.time_left} s.")
                self.social_timer_id = self.root.after(1000, self.update_social_timer)
            else:
                self.end_social_game("MÖHLET RESURSY GUTARDY!\nUlgam haker hüjümini bloklady.")

    def check_password(self):
        if not self.pass_entry.winfo_exists(): return
        
        guess = self.pass_entry.get().strip()
        if guess == self.correct_password:
            if self.social_timer_id: 
                self.root.after_cancel(self.social_timer_id)
            messagebox.showinfo("HACK SUCCESS", "ÜSTÜNLIK!\nSiz federal ulgamyň parolyny döwüp, maglumatlary aldyňyz!")
            self.root.unbind('<Return>')
            self.explain_social_eng()
        else:
            self.attempts -= 1
            if self.attempts > 0:
                if self.social_timer_id:
                    self.root.after_cancel(self.social_timer_id)
                    self.social_timer_id = None
                
                self.pass_entry.config(state="disabled")
                self.btn_hack.config(state="disabled", text="ANTI-BRUTE LOCK...")
                
                messagebox.showwarning("ÝALNYŞ PAROL", f"Ulgama girip bolmady!\nIP-Salgyňyz anti-brute tarapyndan 4 sekunt doňduryldy.\nGalan synanyşyk: {self.attempts}")
                
                self.root.after(4000, self.unlock_entry)
            else:
                self.end_social_game(f"ŞOWSUZLYK!\nIP-salgyňyz hemişelik bloklandy.\nDogry kombinasiýa şundady: {self.correct_password}")

    def unlock_entry(self):
        if hasattr(self, 'pass_entry') and self.pass_entry.winfo_exists():
            self.pass_entry.config(state="normal")
            self.btn_hack.config(state="normal", text="PAROLY DÖW [BRUTE]")
            self.pass_entry.delete(0, 'end')
            self.pass_entry.focus_set()
            self.update_social_timer()

    def end_social_game(self, msg):
        if hasattr(self, 'social_timer_id') and self.social_timer_id: 
            self.root.after_cancel(self.social_timer_id)
            self.social_timer_id = None
            
        messagebox.showerror("ACCESS DENIED", msg)
        self.root.unbind('<Return>')
        self.explain_social_eng()


    # yasl renk tut
    def start_reaction_game(self):
        self.clear_window()
        self.root.geometry("600x600")
        
        tk.Label(self.root, text="Reaksiýa çaltlygy testi", font=("Arial", 16, "bold"), fg="#2c3e50").pack(pady=10)
        
        self.color_box = tk.Label(self.root, text="GARAŞYŇ...", font=("Arial", 24, "bold"), 
                                  bg="#e74c3c", fg="white", width=25, height=6)
        self.color_box.pack(pady=30)
        
        self.click_btn = tk.Button(self.root, text="BASYŇ!", font=("Arial", 16, "bold"), 
                                   bg="#7f8c8d", fg="white", width=15, height=2, state="normal",
                                   command=self.on_reaction_click)
        self.click_btn.pack(pady=10)
        
        self.add_exit_button()
        
        self.is_green = False
        self.start_time = 0
        
        delay = random.randint(2000, 5000)
        self.reaction_timer = self.root.after(delay, self.turn_screen_green)

    def turn_screen_green(self):
        if self.color_box.winfo_exists():
            self.color_box.config(bg="#2ecc71", text="ŞU WAGT BASYŇ!!!")
            self.click_btn.config(bg="#2c3e50")
            self.is_green = True
            self.start_time = time.time()  

    def on_reaction_click(self):
        if not self.is_green:
            if self.reaction_timer is not None:
                self.root.after_cancel(self.reaction_timer)
                self.reaction_timer = None
            messagebox.showwarning("ÝALŇYŞLYK!", "Gaty gyssandyňyz! Ýaşyl reňk ýanmanka basmaly däl.")
            self.start_reaction_game()
            return
            
        end_time = time.time()
        reaction_time = end_time - self.start_time
        
        if reaction_time < 0.200:
            rating = "GÜÝÇLI"
            color_star = "⭐⭐⭐⭐⭐"
        elif 0.200 <= reaction_time < 0.280:
            rating = "GOWY"
            color_star = "⭐⭐⭐⭐"
        elif 0.280 <= reaction_time <= 0.350:
            rating = "KANAGATLANARLY (Ünsüňizi ýygnaň)"
            color_star = "⭐⭐⭐"
        else:
            rating = "Pes"
            color_star = "⭐⭐"
        
        result_msg = (
            f"Siziň reaksiýaňyz: {reaction_time:.3f} sekunt!\n"
            f"Baha: {rating}\n"
            f"Dereje: {color_star}\n\n"
            f"📊 REAKSIÝA NORMATIWLARY:\n"
            f"• < 0.200 s. — Güýçli \n"
            f"• 0.200 - 0.280 s. — Gowy \n"
            f"• 0.280 - 0.350 s. — Kanagatlanarly\n"
            f"• > 0.350 s. — Pes"
        )
        
        messagebox.showinfo("NETIJE WE NORMATIW", result_msg)
        
        
        self.start_reaction_game()

    


    #  MORZE ELIP
    def explain_morse(self):
        info = "PEÝDA: Operatiw aragatnaşyk ukyby.\n\nSiz berlen signaly harp görnüşinde tanamaly. Eger elipbiýi bilmeýän bolsaňyz, 'ÖWRENMEK' düwmesine basyň."
        
        
        msg_box = tk.Toplevel(self.root)
        msg_box.title("M.N. №22")
        msg_box.geometry("450x250")
        msg_box.transient(self.root)
        
        tk.Label(msg_box, text=info, font=("Arial", 11), wraplength=400, pady=25).pack()
        
        btn_frame = tk.Frame(msg_box)
        btn_frame.pack(side="bottom", pady=20)
        
        # start
        tk.Button(btn_frame, text="BAŞLA", bg="#4CAF50", fg="white", width=12, height=1, font=("Arial", 10, "bold"),
                  command=lambda: [msg_box.destroy(), self.start_morse()]).pack(side="left", padx=10)
        
        # owrediji
        tk.Button(btn_frame, text="ÖWRENMEK", bg="#3498DB", fg="white", width=12, height=1, font=("Arial", 10, "bold"),
                  command=self.show_morse_table).pack(side="left", padx=10)
        
        # bes etm
        tk.Button(btn_frame, text="ÝATYR", bg="#7F8C8D", fg="white", width=12, height=1, font=("Arial", 10, "bold"),
                  command=msg_box.destroy).pack(side="left", padx=10)


    def start_morse(self):
        self.clear_window()
        self.morse_dict = {'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.'}
        self.target_char = random.choice(list(self.morse_dict.keys()))
        self.target_code = self.morse_dict[self.target_char]
        
        tk.Label(self.root, text="M.N. №22: Morze signaly", font=("Arial", 18, "bold")).pack(pady=20)
        
        tk.Label(self.root, text="Gelen signal:", font=("Arial", 12)).pack()
        tk.Label(self.root, text=self.target_code, font=("Arial", 36, "bold"), fg="#2980b9").pack(pady=20)

        tk.Label(self.root, text="Bu haýsy harp?").pack()
        
        
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)
        
        options = list(self.morse_dict.keys())
        random.shuffle(options)
        
        for opt in options:
            tk.Button(btn_frame, text=opt, font=("Arial", 14, "bold"), width=5,
                      command=lambda o=opt: self.check_morse(o)).pack(side="left", padx=5)
        
        self.add_exit_button()

    def check_morse(self, guess):
        if guess == self.target_char:
            messagebox.showinfo("DOGRY", "Signal dogry kabul edildi!")
        else:
            messagebox.showerror("ÝALŇYŞ", f"Ýalňyş! Bu '{self.target_char}' harpydy.")
        self.show_start_screen()

    def show_morse_table(self):
        """Sözlük (Morze elipbiýi)"""
        top = tk.Toplevel(self.root)
        top.title("Morze elipbiýi")
        top.geometry("350x550")
        top.configure(bg="#ecf0f1")
        top.transient(self.root) 

        tk.Label(top, text="MORZE KODLARY", font=("Arial", 14, "bold"), bg="#ecf0f1", pady=10).pack()

        frame = tk.Frame(top, bg="#ecf0f1")
        frame.pack(padx=20)

        morse_ref = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 
            'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
            'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
            'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
            'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--', 'Z': '--..'
        }

        items = list(morse_ref.items())
        for i in range(len(items)):
            char, code = items[i]
            row = i % 13
            col = 0 if i < 13 else 1
            tk.Label(frame, text=f"{char} : {code}", font=("Courier", 12, "bold"), 
                     bg="#ecf0f1", pady=2).grid(row=row, column=col, padx=20, sticky="w")

        tk.Button(top, text="ÝAP", command=top.destroy, bg="#34495e", fg="white", width=15).pack(pady=20)


    # 4 tegelek
    def start_circles_setup(self):
        self.clear_window()

        tk.Label(self.root, text=" Dört tegelek", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Şertleri sazlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Giriş (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.circles_intro_s_var = tk.IntVar(value=5)
        tk.Spinbox(box, from_=0, to=30, increment=1, width=6, textvariable=self.circles_intro_s_var).grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )

        tk.Label(box, text="Aýlawyň dowamlylygy (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(
            row=1, column=0, sticky="w", pady=(8, 0)
        )
        self.circles_phase_s_var = tk.IntVar(value=12)
        tk.Spinbox(box, from_=5, to=60, increment=1, width=6, textvariable=self.circles_phase_s_var).grid(
            row=1, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        tk.Label(box, text="Tegelegiň sany  (1–4):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(
            row=2, column=0, sticky="w", pady=(8, 0)
        )
        self.circles_count_var = tk.IntVar(value=4)
        tk.Spinbox(box, from_=1, to=4, increment=1, width=6, textvariable=self.circles_count_var).grid(
            row=2, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        def start():
            intro_s = int(self.circles_intro_s_var.get())
            phase_s = int(self.circles_phase_s_var.get())
            count = int(self.circles_count_var.get())
            self.start_circles_meditation(intro_s=intro_s, phase_s=phase_s, max_phase=count)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#1ABC9C", fg="white", width=18, command=start).pack(
            pady=18
        )
        self.add_exit_button()

    def start_circles_meditation(self):
        self.start_circles_meditation(intro_s=5, phase_s=12, max_phase=4)

    def start_circles_meditation(self, intro_s=5, phase_s=12, max_phase=4):
        self.clear_window()
        self.circles_phase_s = int(phase_s)
        self.circles_max_phase = max(1, min(int(max_phase), 4))
        self.canvas = tk.Canvas(self.root, width=500, height=400, bg="#2c3e50")
        self.canvas.pack(pady=20)
        self.status_lbl = tk.Label(self.root, text="Üns ýagtylygy sazlanýar...", font=("Arial", 13, "italic"))
        self.status_lbl.pack(pady=10)
        
        intro = "Kellämiň içinde ýagtylyk bar.\nMen onuň şöhlelerini isleýşimçe dolandyrýaryn."
        self.canvas.create_text(250, 200, text=intro, fill="white", font=("Arial", 14), justify="center", tags="intro")
        self.add_exit_button()
        intro_ms = max(0, int(intro_s) * 1000)
        self.memory_timer = self.root.after(intro_ms, self.run_circle_phase, 1)

    def run_circle_phase(self, phase):
        self.canvas.delete("intro", "circle")
        phases = {
            1: ("ULY TEGELEK", "Daş-töweregiň hemmesini ýagtylandyryň (köçe, öýler, asman).", 180, "black"),
            2: ("ORTA TEGELEK", "Şöhläni bolýan zadyňyza gönükdiriň (otag, mebel, ýakyndaky adamlar).", 120, "#f1c40f"),
            3: ("KIÇI TEGELEK", "Şöhläni iň ýakyn töwerege gönükdiriň (stol, eller, klawiatura).", 60, "#e67e22"),
            4: ("IÇKI TEGELEK", "Şöhläni içiňize gönükdiriň: duýgularyňyz we beden duýuşlaryňyz.", 20, "#e74c3c")
        }
        if phase in phases and phase <= getattr(self, "circles_max_phase", 4):
            name, desc, size, color = phases[phase]
            self.canvas.create_oval(250-size, 200-size, 250+size, 200+size, outline=color, width=4, tags="circle")
            self.status_lbl.config(text=f"{name}\n{desc}", fg=color)
            phase_ms = max(1000, int(getattr(self, "circles_phase_s", 12)) * 1000)
            self.memory_timer = self.root.after(phase_ms, self.run_circle_phase, phase + 1)
        else:
            messagebox.showinfo("Taýýar", "Üns türgenleşigi tamamlandy.")
            self.show_start_screen()

    # yat test
    def start_memory_test(self):
        messagebox.showinfo("1-nji tapgyr: Eşidiş", "Sözler bir-birden PEÝDA bolar. Olary eşidýän ýaly göz öňüne getiriň.")
        self.run_audio_step(0)

    def run_audio_step(self, idx):
        self.clear_window()
        if idx < 10:
            tk.Label(self.root, text=self.audio_words[idx], font=("Arial", 35, "bold")).pack(expand=True)
            self.memory_timer = self.root.after(1500, lambda: self.run_audio_step(idx + 1))
        else: self.get_test_input("audio")

    def run_visual_step(self):
        self.clear_window()
        tk.Label(self.root, text="SANAWY ÝATLAŇ (10 sek):", font=("Arial", 14, "bold")).pack(pady=20)
        tk.Label(self.root, text="\n".join(self.visual_words), font=("Arial", 16), bg="white", relief="ridge", width=20).pack()
        self.memory_timer = self.root.after(10000, lambda: self.get_test_input("visual"))

    def get_test_input(self, t_type):
        self.clear_window()
        tk.Label(self.root, text="Sözleri boşluk bilen ýazyp giriň:", font=("Arial", 12)).pack(pady=20)
        e = tk.Entry(self.root, width=50, font=("Arial", 14)); e.pack(); e.focus_set()
        def check():
            words = e.get().lower().split()
            target = self.audio_words if t_type == "audio" else self.visual_words
            score = sum(1 for w in words if w in [x.lower() for x in target])
            if t_type == "audio":
                self.a_score = score; self.run_visual_step()
            else:
                res = f"Eşidiş: {self.a_score}, Görüş: {score}\n\n"
                res += "Görüş ýady agdyk!" if score > self.a_score else "Eşidiş ýady agdyk!"
                messagebox.showinfo("Netije", res); self.show_start_screen()
        tk.Button(self.root, text="OK", command=check).pack(pady=20)

        #  yzyndakyny bil
    def start_surveillance_setup(self):
        self.clear_window()
        tk.Label(self.root, text="Yzarlaýany tana", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Ýoluň uzynlygyny saýlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        self.surv_length_var = tk.IntVar(value=15)
        tk.Scale(box, from_=10, to=40, orient="horizontal", variable=self.surv_length_var, bg="#ecf0f1").pack(fill="x")

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#4CAF50", fg="white", 
                  width=18, command=self.start_surveillance_game).pack(pady=18)
        self.add_exit_button()

    def start_surveillance_game(self):
        self.clear_window()
        self.surv_length = self.surv_length_var.get()
        self.current_step = 0
        self.tail_id = f"ID-{random.randint(10, 99)}"
        self.is_tail_present = random.choice([True, False])
        self.seen_history = []
        self.start_time = time.time()
        
        self.status_label = tk.Label(self.root, text=f"Ädim: 0 / {self.surv_length}", font=("Arial", 14))
        self.status_label.pack(pady=5)
        
        self.people_frame = tk.Frame(self.root, pady=20)
        self.people_frame.pack()
        
        btn_box = tk.Frame(self.root)
        btn_box.pack(pady=20)

        tk.Button(btn_box, text="DOWAM ET (Enter)", font=("Arial", 11, "bold"), bg="#3498db", fg="white", 
                  width=20, height=2, command=self.next_surv_step).pack(pady=5)
        
        
        tk.Button(btn_box, text="YZYMDA ADAM BAR! (S)", font=("Arial", 11, "bold"), bg="#e74c3c", fg="white", 
                  width=20, height=2, command=self.check_tail_input).pack(pady=5)

        self.root.bind('<Return>', lambda e: self.next_surv_step())
        self.root.bind('<s>', lambda e: self.check_tail_input())
        self.root.bind('<S>', lambda e: self.check_tail_input())

        self.next_surv_step()

    def next_surv_step(self):
        self.current_step += 1
        if self.current_step > self.surv_length:
            self.end_surveillance(was_spotted=False, user_input_id=None)
            return

        self.status_label.config(text=f"Ädim: {self.current_step} / {self.surv_length}")
        for w in self.people_frame.winfo_children(): w.destroy()

        current_people = [f"ID-{random.randint(10, 99)}" for _ in range(2)]
        if self.is_tail_present and random.random() < 0.5: 
            current_people.append(self.tail_id)
        else:
            current_people.append(f"ID-{random.randint(10, 99)}")
        
        random.shuffle(current_people)
        self.seen_history.extend(current_people)

        for p_id in current_people:
            tk.Label(self.people_frame, text=p_id, font=("Courier", 16, "bold"), 
                     relief="solid", width=8, padx=10, pady=10, bg="white").pack(side="left", padx=5)

    
    def check_tail_input(self):
        
        user_answer = simpledialog.askstring(
            "Yzarlaýjynyň ID-sy", 
            "Sizi yzarlaýan adamyň ID-syny ýazyň (Meselem: ID-45):",
            parent=self.root
        )
        
        
        if not user_answer:
            return
            
        
        user_answer = user_answer.strip().upper()
        self.end_surveillance(was_spotted=True, user_input_id=user_answer)

    def end_surveillance(self, was_spotted, user_input_id=None):
        self.root.unbind('<Return>')
        self.root.unbind('<s>')
        self.root.unbind('<S>')
        
        t = round(time.time() - self.start_time, 2)
        count_tail = self.seen_history.count(self.tail_id)
        
        if was_spotted:
            if self.is_tail_present and count_tail >= 1 and user_input_id == self.tail_id:
                msg = f"GOWY! Siz {self.tail_id} obyekti tapdyňyz.\nOl {count_tail} gezek göründi.\nWagtyňyz: {t} sek."
                messagebox.showinfo("Netije", msg)
            else:
                if self.is_tail_present and count_tail >= 1:
                    msg = f"ÝALŇYŞLYK! Hakyky yzarlaýjy: {self.tail_id} (Ol {count_tail} gezek göründi).\nSiziň ýazan ID-ňyz: {user_input_id}"
                else:
                    msg = f"ÝALŇYŞLYK! Ýoluňyzda hiç hili amaly aňtaw ýokdy.\nSiziň ýazan ID-ňyz: {user_input_id}"
                messagebox.showerror("Netije", msg)
        else:
            if self.is_tail_present and count_tail >= 1:
                msg = f"ŞOWSUZ! Siziň yzyňyzdan {self.tail_id} aňtap ýördi (Ol {count_tail} gezek göründi)."
                messagebox.showerror("Netije", msg)
            else:
                msg = "ARASSA! Ýoluňyzda hiç hili amaly aňtaw ýok."
                messagebox.showinfo("Netije", msg)
        
        
        self.start_surveillance_setup()


    #  uns jem
    def start_u4_setup(self):
        self.clear_window()
        tk.Label(self.root, text="Ünsüň jemlenmesi", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Şertleri sazlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Dowamlylygy (min):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.u4_minutes_var = tk.IntVar(value=4)
        tk.Spinbox(box, from_=1, to=15, increment=1, width=6, textvariable=self.u4_minutes_var).grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )

        tk.Label(box, text="Şekil:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=1, column=0, sticky="w", pady=(8, 0))
        self.u4_shape_var = tk.StringVar(value="square+circle")
        shapes = [
            ("Kwadrat + tegelek (öňki ýaly)", "square+circle"),
            ("Diňe kwadrat", "square"),
            ("Diňe tegelek", "circle"),
        ]
        for i, (label, val) in enumerate(shapes):
            tk.Radiobutton(box, text=label, variable=self.u4_shape_var, value=val, bg="#ecf0f1", anchor="w").grid(
                row=2 + i, column=0, columnspan=2, sticky="w", pady=2
            )

        tk.Label(box, text="Ramkanyň reňki:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(
            row=5, column=0, sticky="w", pady=(8, 0)
        )
        self.u4_outline_var = tk.StringVar(value="blue")
        tk.Entry(box, textvariable=self.u4_outline_var, width=12).grid(row=5, column=1, sticky="w", padx=(10, 0), pady=(8, 0))

        tk.Label(box, text="Tegelegiň reňki:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(
            row=6, column=0, sticky="w", pady=(8, 0)
        )
        self.u4_fill_var = tk.StringVar(value="yellow")
        tk.Entry(box, textvariable=self.u4_fill_var, width=12).grid(row=6, column=1, sticky="w", padx=(10, 0), pady=(8, 0))

        self.u4_reminder_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            box,
            text="Soňkynda ýatlatma görkez",
            variable=self.u4_reminder_var,
            bg="#ecf0f1",
        ).grid(row=7, column=0, columnspan=2, sticky="w", pady=(10, 0))

        def start():
            minutes = int(self.u4_minutes_var.get())
            fig = self.u4_shape_var.get()
            outline = (self.u4_outline_var.get() or "blue").strip()
            fill = (self.u4_fill_var.get() or "yellow").strip()
            reminder = bool(self.u4_reminder_var.get())
            self.start_deep_concentration(minutes=minutes, figure=fig, outline=outline, fill=fill, reminder=reminder)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#E74C3C", fg="white", width=18, command=start).pack(
            pady=18
        )
        self.add_exit_button()

    def start_deep_concentration(self, minutes=4, figure="square+circle", outline="blue", fill="yellow", reminder=True):
        self.clear_window()
        minutes = max(1, int(minutes))
        tk.Label(self.root, text=f"{minutes} MINUT GÖZÜŇIZI AÝYRMAŇ", font=("Arial", 12)).pack(pady=10)
        c = tk.Canvas(self.root, width=300, height=300, bg="white"); c.pack()
        if figure in ("square+circle", "square"):
            c.create_rectangle(60, 60, 240, 240, outline=outline or "blue", width=3)
        if figure in ("square+circle", "circle"):
            c.create_oval(110, 110, 190, 190, fill=fill or "yellow")
        self.add_exit_button()
        if reminder:
            self.memory_timer = self.root.after(minutes * 60 * 1000, lambda: messagebox.showinfo("Tamam", "Täswiri ýatdan dikeldiň!"))

    # Shulte
    def start_shulte_setup(self):
        self.clear_window()
        tk.Label(self.root, text="Şübhe tablisalary", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Şertleri sazlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Ölçeg (N×N):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.shulte_size_var = tk.IntVar(value=5)
        tk.Spinbox(box, from_=3, to=8, increment=1, width=6, textvariable=self.shulte_size_var).grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )

        tk.Label(box, text="Düzgün:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=1, column=0, sticky="w", pady=(8, 0))
        self.shulte_mode_var = tk.StringVar(value="asc")
        modes = [
            ("1 → N (klassika)", "asc"),
            ("N → 1 (ters)", "desc"),
        ]
        for i, (label, val) in enumerate(modes, start=2):
            tk.Radiobutton(box, text=label, variable=self.shulte_mode_var, value=val, bg="#ecf0f1", anchor="w").grid(
                row=i, column=0, columnspan=2, sticky="w", pady=2
            )

        def start():
            size = int(self.shulte_size_var.get())
            mode = self.shulte_mode_var.get()
            self.start_shulte(size=size, mode=mode)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#4CAF50", fg="white", width=18, command=start).pack(
            pady=18
        )
        self.add_exit_button()

    def start_shulte(self, size=5, mode="asc"):
        self.clear_window()
        size = max(3, min(int(size), 8))
        self.shulte_size = size
        self.shulte_mode = mode if mode in ("asc", "desc") else "asc"
        total = size * size

        self.next_num = 1 if self.shulte_mode == "asc" else total
        self.start_time = time.time()

        self.label = tk.Label(self.root, text=f"Tap: {self.next_num}", font=("Arial", 16, "bold"))
        self.label.pack(pady=10)

        f = tk.Frame(self.root)
        f.pack()

        ns = list(range(1, total + 1))
        random.shuffle(ns)

        
        w = 6 if size <= 5 else 5
        h = 3 if size <= 5 else 2

        for i in range(total):
            btn = tk.Button(f, text=str(ns[i]), width=w, height=h, font=("Arial", 11, "bold"))
            btn.config(command=lambda v=ns[i], b=btn: self.check_shulte(v, b))
            btn.grid(row=i // size, column=i % size, padx=2, pady=2)

        self.add_exit_button()

    def check_shulte(self, n, b):
        if n == self.next_num:
            b.config(bg="#90EE90", state="disabled")
            if getattr(self, "shulte_mode", "asc") == "desc":
                self.next_num -= 1
            else:
                self.next_num += 1
            total = getattr(self, "shulte_size", 5) * getattr(self, "shulte_size", 5)

            if (getattr(self, "shulte_mode", "asc") == "asc" and self.next_num > total) or (
                getattr(self, "shulte_mode", "asc") == "desc" and self.next_num < 1
            ):
                t = round(time.time() - self.start_time, 2)
                self.save_record(t, mode=f"shulte_{getattr(self, 'shulte_size', 5)}x{getattr(self, 'shulte_size', 5)}_{getattr(self, 'shulte_mode', 'asc')}")
                messagebox.showinfo("Tamam", f"Wagt: {t} sek."); self.show_start_screen()
            else:
                self.label.config(text=f"Tap: {self.next_num}")
        else: b.config(bg="#FFCCCB"); self.root.after(150, lambda: b.config(bg="SystemButtonFace"))

    #  sekil yatlamak
    def start_u9_setup(self):
        self.clear_window()
        tk.Label(self.root, text="Ýatlama (şekiller)", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Şertleri sazlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Tor ölçegi:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.u9_grid_var = tk.IntVar(value=3)
        tk.Spinbox(box, from_=2, to=5, increment=1, width=6, textvariable=self.u9_grid_var).grid(row=0, column=1, sticky="w", padx=(10, 0))

        tk.Label(box, text="Awto‑gizlemek (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=1, column=0, sticky="w", pady=(8, 0))
        self.u9_hide_s_var = tk.IntVar(value=60)
        tk.Spinbox(box, from_=5, to=300, increment=5, width=6, textvariable=self.u9_hide_s_var).grid(
            row=1, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        tk.Label(box, text="Näçe dürli şekil:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=2, column=0, sticky="w", pady=(8, 0))
        self.u9_shapes_count_var = tk.IntVar(value=min(8, len(self.shapes)))
        tk.Spinbox(box, from_=3, to=len(self.shapes), increment=1, width=6, textvariable=self.u9_shapes_count_var).grid(
            row=2, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        def start():
            grid = int(self.u9_grid_var.get())
            hide_s = int(self.u9_hide_s_var.get())
            shapes_count = int(self.u9_shapes_count_var.get())
            self.start_memory_shapes(grid=grid, hide_after_s=hide_s, shapes_count=shapes_count)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#FF9800", fg="white", width=18, command=start).pack(
            pady=18
        )
        self.add_exit_button()

    def start_memory_shapes(self, grid=3, hide_after_s=60, shapes_count=None):
        self.clear_window()
        grid = max(2, min(int(grid), 5))
        total = grid * grid
        if shapes_count is None:
            shapes_count = len(self.shapes)
        shapes_count = max(1, min(int(shapes_count), len(self.shapes)))
        pool = list(self.shapes[:shapes_count])

        self.u9_grid = grid
        self.memory_data = [random.choice(pool) for _ in range(total)]

        g = tk.Frame(self.root); g.pack(pady=20)
        for i in range(total):
            tk.Label(g, text=self.memory_data[i], font=("Arial", 25), width=4, height=2, relief="ridge").grid(
                row=i // grid, column=i % grid
            )

        tk.Button(self.root, text="ÝATLADYM", command=self.hide_shapes).pack()
        self.add_exit_button()
        self.memory_timer = self.root.after(max(1, int(hide_after_s)) * 1000, self.hide_shapes)

    def hide_shapes(self):
        self.clear_window()
        grid = getattr(self, "u9_grid", 3)
        total = grid * grid
        self.user_ans = [""] * total
        g = tk.Frame(self.root); g.pack(pady=20)
        self.btns = []
        for i in range(total):
            b = tk.Button(g, text="", font=("Arial", 18), width=5, height=2, command=lambda x=i: self.choose_s(x))
            b.grid(row=i // grid, column=i % grid); self.btns.append(b)
        tk.Button(self.root, text="BARLA", command=self.check_m_res).pack(); self.add_exit_button()

    def choose_s(self, i):
        w = tk.Toplevel(self.root)
        for s in self.shapes: tk.Button(w, text=s, font=("Arial", 18), command=lambda c=s: [self.btns[i].config(text=c), self.user_ans.__setitem__(i, c), w.destroy()]).pack(side="left")

    def check_m_res(self):
        total = len(getattr(self, "memory_data", [])) or len(getattr(self, "user_ans", [])) or 0
        c = sum(1 for i in range(total) if self.user_ans[i] == self.memory_data[i])
        messagebox.showinfo("Jemi", f"Dogry: {c} / {total}"); self.show_start_screen()

    # FOKUS
    def start_u15_setup(self):
        self.clear_window()
        tk.Label(self.root, text="Akkomodasiýa(Uýgunlaşma)", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Şertleri sazlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Tizlik (geçişe ms):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.u15_ms_var = tk.IntVar(value=600)
        tk.Spinbox(box, from_=200, to=2000, increment=50, width=7, textvariable=self.u15_ms_var).grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )

        tk.Label(box, text="Aralyk sany (2–5):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=1, column=0, sticky="w", pady=(8, 0))
        self.u15_levels_var = tk.IntVar(value=3)
        tk.Spinbox(box, from_=2, to=5, increment=1, width=7, textvariable=self.u15_levels_var).grid(
            row=1, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        tk.Label(box, text="Dowamlylygy (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=2, column=0, sticky="w", pady=(8, 0))
        self.u15_duration_var = tk.IntVar(value=60)
        tk.Spinbox(box, from_=15, to=300, increment=15, width=7, textvariable=self.u15_duration_var).grid(
            row=2, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        def start():
            ms = int(self.u15_ms_var.get())
            levels = int(self.u15_levels_var.get())
            duration_s = int(self.u15_duration_var.get())
            self.start_focus(interval_ms=ms, levels=levels, duration_s=duration_s)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#2196F3", fg="white", width=18, command=start).pack(
            pady=18
        )
        self.add_exit_button()

    def start_focus(self):
        self.start_focus(interval_ms=600, levels=3, duration_s=60)

    def start_focus(self, interval_ms=600, levels=3, duration_s=60):
        self.clear_window()
        interval_ms = max(100, int(interval_ms))
        levels = max(2, min(int(levels), 5))
        duration_s = max(5, int(duration_s))

        can = tk.Canvas(self.root, width=400, height=300, bg="white")
        can.pack(pady=20)

        # "Aralyklary" döredýäris — kiçi tegelekler ýokarda, ulylar aşakda
        objs = []
        for i in range(levels):
            
            t = i / max(1, (levels - 1))
            size = int(24 + t * 70)
            cx, cy = 200, int(55 + t * 210)
            objs.append(can.create_oval(cx - size, cy - size, cx + size, cy + size, fill="gray"))

        end_at = time.time() + duration_s
        self.add_exit_button()

        def anim():
            if not can.winfo_exists():
                return
            if time.time() >= end_at:
                messagebox.showinfo("Tamam", "Taýýar. Gözüňize 10–20 sek dynç beriň.")
                self.show_start_screen()
                return
            idx = int((time.time() * 1000) / interval_ms) % len(objs)
            for i, o in enumerate(objs):
                can.itemconfig(o, fill="#e74c3c" if i == idx else "gray")
            self.memory_timer = self.root.after(interval_ms, anim)

        anim()

    #  SYNÇYLYK 
    def start_u17_setup(self):
        self.clear_window()
        if not hasattr(self, "u17_score"):
            self.u17_score = 0
            self.u17_total_games = 0

        tk.Label(self.root, text="Aňtawçy: Operatiw Ýat ", font=("Arial", 16, "bold"), fg="#1a252f").pack(pady=12)
        
        if self.u17_total_games > 0:
            acc = round((self.u17_score / self.u17_total_games) * 100, 1)
            tk.Label(
                self.root, 
                text=f"Netije: {self.u17_score} / {self.u17_total_games} ({acc}%)", 
                font=("Arial", 11, "bold"), fg="#2980b9"
            ).pack()

        tk.Label(self.root, text="Taktiki şertleri sazlaň:", font=("Arial", 11)).pack(pady=4)

        box = tk.Frame(self.root, bg="#2c3e50", padx=16, pady=16, bd=0)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Görkezme wagty (sek):", font=("Arial", 10, "bold"), fg="white", bg="#2c3e50").grid(row=0, column=0, sticky="w", pady=5)
        self.u17_show_s_var = tk.IntVar(value=6)  # Для спецслужб стандарт уменьшен (6 секунд)
        tk.Spinbox(box, from_=2, to=15, increment=1, width=5, font=("Arial", 10, "bold"), textvariable=self.u17_show_s_var).grid(
            row=0, column=1, sticky="w", padx=(10, 0), pady=5
        )

        tk.Label(box, text="Obýektleriň sany (Kynçylyk):", font=("Arial", 10, "bold"), fg="white", bg="#2c3e50").grid(row=1, column=0, sticky="w", pady=(10, 0))
        self.u17_level_var = tk.StringVar(value="3")
        levels = [
            ("Aňsat operatiw şertler (2 obyekt)", "2"),
            ("Kadaly operatiw şertler (3 obyekt)", "3"),
            ("Ýokary gysgyçly şertler (4 obyekt)", "4"),
        ]
        for i, (label, val) in enumerate(levels, start=2):
            tk.Radiobutton(box, text=label, variable=self.u17_level_var, value=val, bg="#2c3e50", fg="white", 
                           selectcolor="#34495e", font=("Arial", 10), anchor="w").grid(
                row=i, column=0, columnspan=2, sticky="w", pady=3
            )

        def start():
            show_s = int(self.u17_show_s_var.get())
            count = int(self.u17_level_var.get())
            self.start_observation(show_s=show_s, obj_count=count)

        tk.Button(self.root, text="SYNANŞYGA BAŞLA", font=("Arial", 12, "bold"), bg="#e74c3c", fg="white", width=22, bd=0, cursor="hand2", command=start).pack(
            pady=15
        )
        self.add_exit_button()

    def start_observation(self, show_s=6, obj_count=3):
        self.clear_window()
        self.u17_show_s = max(1, int(show_s))

        self.u17_color_names = {
            "red": "Gyzyl", "blue": "Gök", "green": "Ýaşyl", 
            "yellow": "Sary", "purple": "Gyrmyzy", "orange": "Mämişi"
        }
        self.u17_obj_types = {
            "target": "Nyşan ",
            "radar": "Radar stansiýasy",
            "bunker": "Gizlin ştab",
            "arrow": "Ugur görkeziji wektor"
        }
        
        
        self.sectors = ["A1", "A2", "A3", "B1", "B2", "B3", "C1", "C2", "C3"]
        self.sector_coords = {
            "A1": (20, 20),   "A2": (120, 20),  "A3": (220, 20),
            "B1": (20, 120),  "B2": (120, 120), "B3": (220, 120),
            "C1": (20, 220),  "C2": (120, 220), "C3": (220, 220)
        }

        self.u17_timer_lbl = tk.Label(self.root, text=f"Fiksasiýa wagty: {self.u17_show_s} sek", font=("Arial", 13, "bold"), fg="#e74c3c")
        self.u17_timer_lbl.pack(pady=5)

        
        can = tk.Canvas(self.root, width=320, height=320, bg="#111111", bd=2, relief="solid")
        can.pack(pady=5)

        
        for i in range(1, 3):
            can.create_line(i*100 + 20, 20, i*100 + 20, 320, fill="#2c3e50", dash=(4, 4))
            can.create_line(20, i*100 + 20, 320, i*100 + 20, fill="#2c3e50", dash=(4, 4))

       
        for idx, col in enumerate(["1", "2", "3"]):
            can.create_text(70 + idx*100, 12, text=col, fill="#7f8c8d", font=("Arial", 9, "bold"))
        for idx, row in enumerate(["A", "B", "C"]):
            can.create_text(10, 70 + idx*100, text=row, fill="#7f8c8d", font=("Arial", 9, "bold"))

        
        chosen_sectors = random.sample(self.sectors, min(obj_count, len(self.sectors)))
        palette = list(self.u17_color_names.keys())
        
        self.u17_current_matrix = {} 

        for sector in chosen_sectors:
            obj_type = random.choice(list(self.u17_obj_types.keys()))
            obj_color = random.choice(palette)
            
            
            palette.remove(obj_color)
            if not palette: palette = list(self.u17_color_names.keys())

            self.u17_current_matrix[sector] = {"type": obj_type, "color": obj_color}
            
            
            x, y = self.sector_coords[sector]

            
            if obj_type == "target":  
                can.create_oval(x+15, y+15, x+85, y+85, outline=obj_color, width=2)
                can.create_oval(x+35, y+35, x+65, y+65, outline=obj_color, width=2)
                can.create_line(x+10, y+50, x+90, y+50, fill=obj_color, width=1)
                can.create_line(x+50, y+10, x+50, y+90, fill=obj_color, width=1)
            
            elif obj_type == "radar":  
                can.create_line(x+20, y+85, x+50, y+30, fill=obj_color, width=3)
                can.create_line(x+80, y+85, x+50, y+30, fill=obj_color, width=3)
                can.create_arc(x+15, y+15, x+85, y+55, start=30, extent=120, outline=obj_color, width=3, style="arc")
                can.create_oval(x+47, y+27, x+53, y+33, fill=obj_color)

            elif obj_type == "bunker":  
                points = [x+50, y+15, x+85, y+35, x+85, y+75, x+50, y+95, x+15, y+75, x+15, y+35]
                can.create_polygon(points, outline=obj_color, fill="", width=2)
                can.create_oval(x+42, y+42, x+58, y+58, fill=obj_color, outline="white")

            elif obj_type == "arrow":  
                direction = random.choice(["NE", "NW", "SE", "SW"])
                if direction == "NE":
                    can.create_line(x+20, y+80, x+80, y+20, fill=obj_color, width=4, arrow="last")
                elif direction == "NW":
                    can.create_line(x+80, y+80, x+20, y+20, fill=obj_color, width=4, arrow="last")
                elif direction == "SE":
                    can.create_line(x+20, y+20, x+80, y+80, fill=obj_color, width=4, arrow="last")
                else:
                    can.create_line(x+80, y+20, x+20, y+80, fill=obj_color, width=4, arrow="last")

        self.add_exit_button()
        self.u17_start_time = time.time()
        self._u17_tick()

    def _u17_tick(self):
        elapsed = int(time.time() - self.u17_start_time)
        left = self.u17_show_s - elapsed
        if left > 0:
            self.u17_timer_lbl.config(text=f"Fiksasiýa wagty: {left} sek")
            self.memory_timer = self.root.after(500, self._u17_tick)
        else:
            self._u17_ask_intel_question()

    def _u17_ask_intel_question(self):
        self.clear_window()
        
        
        asked_sector = random.choice(list(self.u17_current_matrix.keys()))
        target_info = self.u17_current_matrix[asked_sector]
        
        obj_name_tk = self.u17_obj_types[target_info["type"]]
        obj_color_en = target_info["color"]
        obj_color_tk = self.u17_color_names[obj_color_en]

        tk.Label(self.root, text="HASABAT", font=("Arial", 15, "bold"), fg="#16a085").pack(pady=10)
        
       
        question_type = random.choice(["color", "sector"])
        
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=15)

        if question_type == "color":
            
            tk.Label(self.root, text=f"[{asked_sector}] sektorda ýerleşen\n\"{obj_name_tk}\"\nobyektiniň reňki nähilidi?", 
                     font=("Arial", 12, "bold"), justify="center").pack(pady=5)
            
            options = list(self.u17_color_names.keys())
            random.shuffle(options)

            def check_color(chosen, correct=obj_color_en):
                self.u17_total_games += 1
                if chosen == correct:
                    self.u17_score += 1
                    messagebox.showinfo("Şowly!", "Hakyky aňtawçy! Hasabat dogry tassyklady.")
                else:
                    messagebox.showerror("Şowsuz!", f"Ýalňyş operatiw maglumat!\nAsyl reňki: {self.u17_color_names[correct]}")
                self.start_u17_setup()

            for i, opt in enumerate(options):
                tk.Button(btn_frame, text=self.u17_color_names[opt], font=("Arial", 10, "bold"), width=13, height=2,
                          command=lambda o=opt: check_color(o)).grid(row=i//2, column=i%2, padx=5, pady=5)

        else:
            
            tk.Label(self.root, text=f"{obj_color_tk} reňkli \"{obj_name_tk}\"\nhaýsy sektorda ýerleşýärdi?", 
                     font=("Arial", 12, "bold"), justify="center").pack(pady=5)
            
            
            options = list(self.sector_coords.keys()) # Все 9 вариантов

            def check_sector(chosen, correct=asked_sector):
                self.u17_total_games += 1
                if chosen == correct:
                    self.u17_score += 1
                    messagebox.showinfo("Şowly!", "Koordinatalar anyk anyklandy. Nyşana urlan!")
                else:
                    messagebox.showerror("Şowsuz!", f"Koordinata nätogry!\nObyekt {correct} sektordady.")
                self.start_u17_setup()

            for i, opt in enumerate(options):
                tk.Button(btn_frame, text=opt, font=("Arial", 11, "bold"), width=8, height=2, bg="#34495e", fg="white",
                          command=lambda o=opt: check_sector(o)).grid(row=i//3, column=i%3, padx=5, pady=5)

        self.add_exit_button()



    #  STRUP‑TEST (tekste uns berman harplaryn renkine uns bermek)
    def start_stroop_setup(self):
        self.clear_window()

        tk.Label(self.root, text="Strup‑test", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(
            self.root,
            text="Şertleri sazlaň (kynlaşdyrsaňyz bolýar):",
            font=("Arial", 12),
        ).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        self.stroop_mode_var = tk.StringVar(value="mixed")
        tk.Label(box, text="Režim:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        modes = [
            ("Diňe gapma‑garşylyk (söz ≠ reňk)", "conflict"),
            ("Diňe gabat gelme (söz = reňk)", "match"),
            ("Gatnaşyk (50/50)", "mixed"),
            ("Düzgüni çalyşmak (REŇK/SÖZ)", "switch"),
        ]
        for i, (label, val) in enumerate(modes, start=1):
            tk.Radiobutton(
                box,
                text=label,
                variable=self.stroop_mode_var,
                value=val,
                bg="#ecf0f1",
                anchor="w",
            ).grid(row=i, column=0, sticky="w", pady=2)

        tk.Label(box, text="Dowamlylygy (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(
            row=0, column=1, sticky="w", padx=(20, 0)
        )
        self.stroop_duration_var = tk.IntVar(value=45)
        tk.Spinbox(box, from_=15, to=180, increment=5, width=6, textvariable=self.stroop_duration_var).grid(
            row=1, column=1, sticky="w", padx=(20, 0)
        )

        tk.Label(box, text="Toparda reňk sany:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(
            row=2, column=1, sticky="w", padx=(20, 0), pady=(8, 0)
        )
        self.stroop_color_count_var = tk.IntVar(value=min(6, len(self.colors)))
        tk.Spinbox(
            box,
            from_=3,
            to=len(self.colors),
            increment=1,
            width=6,
            textvariable=self.stroop_color_count_var,
        ).grid(row=3, column=1, sticky="w", padx=(20, 0))

        def start():
            mode = self.stroop_mode_var.get()
            duration = int(self.stroop_duration_var.get())
            color_count = int(self.stroop_color_count_var.get())
            self.start_stroop(mode=mode, duration_s=duration, color_count=color_count)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#34495E", fg="white", width=18, command=start).pack(
            pady=18
        )
        self.add_exit_button()

    def start_stroop(self, mode="mixed", duration_s=45, color_count=None):
        self.clear_window()
        
        # Карта перевода туркменских строк в понятные для Tkinter HEX-коды цветов
        self.tk_to_hex_colors = {
            "gyzyl": "#ff0000",     # Red
            "gök": "#0000ff",       # Blue
            "ýaşyl": "#008000",     # Green
            "mämişi": "#ffa500",    # Orange
            "gyrmyzy": "#800080",    # Purple / Melewşe
            "gara": "#000000"       # Black
        }
        
        self.stroop_correct = 0
        self.stroop_total = 0
        self.stroop_started_at = time.time()
        self.stroop_mode = mode or "mixed"
        self.stroop_duration_s = int(duration_s) if duration_s else 45
        
        if color_count is None:
            color_count = len(self.colors)
        color_count = max(3, min(int(color_count), len(self.colors)))
        self.stroop_active_colors = list(self.colors[:color_count])
        self.stroop_rule = "ink"

        header = tk.Frame(self.root)
        header.pack(pady=10, fill="x")
        self.stroop_status_lbl = tk.Label(
            header,
            text="",
            font=("Arial", 12, "bold"),
            fg="#2c3e50",
        )
        self.stroop_status_lbl.pack()

        self.stroop_word_lbl = tk.Label(
            self.root,
            text="",
            font=("Arial", 38, "bold"),
            pady=30,
        )
        self.stroop_word_lbl.pack()

        btns = tk.Frame(self.root)
        btns.pack(pady=10)
        for i, c in enumerate(self.stroop_active_colors):
            # Отображаем название на кнопке, используя ваш словарь self.color_names_ru
            btn_text = self.color_names_ru.get(c, c).title()
            tk.Button(
                btns,
                text=btn_text,
                width=14,
                height=2,
                font=("Arial", 11, "bold"),
                command=partial(self.stroop_answer, c),
            ).grid(row=i // 2, column=i % 2, padx=8, pady=6, sticky="nsew")

        self.add_exit_button()
        self._stroop_next()
        self._stroop_tick()

    def _stroop_tick(self):
        left = self.stroop_duration_s - int(time.time() - self.stroop_started_at)
        if left <= 0:
            acc = 0.0 if self.stroop_total == 0 else round(100.0 * self.stroop_correct / self.stroop_total, 1)
            messagebox.showinfo(
                "Jemi (Strup‑test)",
                f"Jogap: {self.stroop_total}\nDogry: {self.stroop_correct}\nTakyklyk: {acc}%",
            )
            self.show_start_screen()
            return
        self.stroop_status_lbl.config(
            text=f"{self._stroop_rule_text()} Wagt: {left} sek | {self.stroop_correct}/{self.stroop_total}"
        )
        self.memory_timer = self.root.after(250, self._stroop_tick)

    def _stroop_rule_text(self):
        if getattr(self, "stroop_rule", "ink") == "word":
            return "SÖZI (manysyny) basyň"
        return "HARPYŇ REŇKINI basyň"

    def _stroop_next(self):
        palette = getattr(self, "stroop_active_colors", None) or list(self.colors)
        word_color = random.choice(palette)
        mode = getattr(self, "stroop_mode", "mixed")

        if mode == "switch":
            self.stroop_rule = "word" if random.random() < 0.5 else "ink"
        else:
            self.stroop_rule = "ink"

        if mode == "match":
            ink_color = word_color
        elif mode == "conflict":
            choices = [c for c in palette if c != word_color]
            ink_color = random.choice(choices or palette)
        elif mode == "switch":
            if self.stroop_rule == "word":
                ink_color = random.choice(palette)
            else:
                choices = [c for c in palette if c != word_color]
                ink_color = random.choice(choices or palette)
        else:  
            if random.random() < 0.5:
                ink_color = word_color
            else:
                choices = [c for c in palette if c != word_color]
                ink_color = random.choice(choices or palette)

        self.stroop_expected = word_color if self.stroop_rule == "word" else ink_color
        
        # Получаем красивую строку для вывода текста (например "MÄMMIŞI REŇK")
        display_text = self.color_names_ru.get(word_color, word_color).title()
        
        # Безопасно конвертируем туркменское название цвета чернил в HEX-код для Tkinter
        ink_color_lower = str(ink_color).lower()
        tkinter_color_hex = getattr(self, "tk_to_hex_colors", {}).get(ink_color_lower, "#000000")
        
        self.stroop_word_lbl.config(text=display_text, fg=tkinter_color_hex)

    def stroop_answer(self, chosen_color):
        self.stroop_total += 1
        if chosen_color == getattr(self, "stroop_expected", None):
            self.stroop_correct += 1
        self._stroop_next()


    # jog ber
    def explain_u29(self):
        
        self.clear_window()
        tk.Label(self.root, text="Dialogda reaksiýa çaltlygy", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(
            self.root,
            text="Usul boýunça kagyzda ýazmak has gowy, emma bu ýerde wagt dowamlylygynda türgenleşip bolýar.",
            font=("Arial", 11),
            wraplength=600,
            justify="center",
        ).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Görnüş döretmek wagty (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.u29_seconds_var = tk.IntVar(value=60)
        tk.Spinbox(box, from_=20, to=300, increment=10, width=7, textvariable=self.u29_seconds_var).grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )

        tk.Label(box, text="Raundlar:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=1, column=0, sticky="w", pady=(8, 0))
        self.u29_rounds_var = tk.IntVar(value=1)
        tk.Spinbox(box, from_=1, to=5, increment=1, width=7, textvariable=self.u29_rounds_var).grid(
            row=1, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        self.u29_typing_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            box,
            text="Jogaplary programmada ýazmak (Programmany öçürseňiz jogalaryňyz ýiter — diňe kagyz ulanyň)",
            variable=self.u29_typing_var,
            bg="#ecf0f1",
            wraplength=520,
            justify="left",
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 0))

        def start():
            seconds = int(self.u29_seconds_var.get())
            rounds = int(self.u29_rounds_var.get())
            typing = bool(self.u29_typing_var.get())
            self.start_u29_logic(seconds=seconds, rounds=rounds, allow_typing=typing)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#16A085", fg="white", width=18, command=start).pack(pady=16)
        self.add_exit_button()

    def start_u29_logic(self, seconds=60, rounds=1, allow_typing=True):
        self.u29_seconds = max(10, int(seconds))
        self.u29_rounds_total = max(1, int(rounds))
        self.u29_round_idx = 1
        self.u29_allow_typing = bool(allow_typing)
        self.u29_all_rounds = []

        
        self.u29_database = [
            "Seni bu ýere getiren dostuň eýýäm ähli zady boýnuna aldy we seni günäkärledi.",
            "Bagyşlaň, ýöne men siziň bilen gürleşesim gelmeýär.",
            "Bu gezek hem puly töläp bilmersiňizmi?",
            "Sen hakynda hemmeler erbet zatlar gürleşýärler.",
            "Siz eýýäm duzaga düşdüňiz, sizi halas etjek ýeke-täk zat — biziň bilen hyzmatdaşlyk!",
            "Gideli bu ýerden, sen hemmeleriň ünsüni çekýärsiň.",
            "Siz maňa kömek edip bilmediňiz, başga hünärmen taparyn.",
            "Men seniň aýdan zatlaryňa hiç wagt ynanmaýaryn.",
            "Eger siz biziň şertlerimizi kabul etmeseňiz, gürrüňdeşlik gaty erbet gutarar.",
            "Ýalňyş ýere geldiňiz öýdýän, bu ýer size degişli däl."
            "Siziň bagyşlanmagyňyz üçin wagt gutardy, indi diňe iň agyr jaza garaşýar."
        ]
        self._u29_next_auto_round()

    def _u29_next_auto_round(self):
        
        self.u29_prompt = random.choice(self.u29_database)
        self._u29_generate_screen()

    def _u29_generate_screen(self):
        self.clear_window()
        self.u29_started_at = time.time()
        self.u29_ends_at = self.u29_started_at + self.u29_seconds

        tk.Label(self.root, text=f"Raund {self.u29_round_idx}/{self.u29_rounds_total} — MÜMKINÇILIK DÖRETMEK", 
                 font=("Arial", 14, "bold"), fg="#16A085").pack(pady=10)
        
        lbl_box = tk.LabelFrame(self.root, text="Garşydaşyň sözü (Replika)", font=("Arial", 10, "italic"))
        lbl_box.pack(pady=5, padx=20, fill="x")
        tk.Label(lbl_box, text=f"«{self.u29_prompt}»", font=("Arial", 12, "bold"), fg="#c0392b", wraplength=600).pack(pady=10)

        self.u29_timer_lbl = tk.Label(self.root, text="", font=("Arial", 12, "bold"))
        self.u29_timer_lbl.pack(pady=6)

        if self.u29_allow_typing:
            tk.Label(self.root, text="Jogaplary her setirde bir-birden ýazyň:", font=("Arial", 11)).pack(pady=(8, 2))
            self.u29_text = tk.Text(self.root, width=70, height=12, font=("Arial", 11))
            self.u29_text.pack(pady=6)
            self.u29_text.focus_set()
        else:
            self.u29_text = None
            tk.Label(
                self.root, text="Jogaplary KAGYZDA mümkin boldugyça çalt ýazyň.\nWagt gutaranda — «INDIKI» düwmäni basyň.",
                font=("Arial", 12), wraplength=600, justify="center", fg="#2980b9"
            ).pack(pady=40)

        def go_next():
            if self.memory_timer:
                self.root.after_cancel(self.memory_timer)
                self.memory_timer = None
            self._u29_review_screen()

        tk.Button(self.root, text="INDIKI", font=("Arial", 12, "bold"), width=18, command=go_next).pack(pady=10)
        self.add_exit_button()
        self._u29_tick()

    def _u29_tick(self):
        if not hasattr(self, 'u29_timer_lbl') or not self.u29_timer_lbl.winfo_exists(): return
        left = int(self.u29_ends_at - time.time())
        if left <= 0:
            self.u29_timer_lbl.config(text="Wagt gutardy. Süzgüje geçiň.", fg="red")
            return
        self.u29_timer_lbl.config(text=f"Galdy: {left} sek", fg="#d35400")
        self.memory_timer = self.root.after(250, self._u29_tick)

    def _u29_review_screen(self):
        raw = ""
        if self.u29_text is not None and self.u29_text.winfo_exists():
            raw = self.u29_text.get("1.0", "end").strip()
            
        self.clear_window()
        self.u29_all_rounds.append({"prompt": self.u29_prompt, "raw": raw, "selected": ""})

        tk.Label(self.root, text="SÜZGÜÇ", font=("Arial", 16, "bold"), fg="#2c3e50").pack(pady=10)
        tk.Label(
            self.root, text="Häzir iň gowy 2–5 sany laýyk sözlemi galdyryp, aşak ýazyň.",
            font=("Arial", 11), wraplength=600, justify="center"
        ).pack(pady=6)

        tk.Label(self.root, text=f"Nusga: «{self.u29_prompt}»", font=("Arial", 10, "bold"), wraplength=600, justify="center").pack(pady=4)

        tk.Label(self.root, text="Saýlanan jogaplary ýazyň (her setirde bir-birden):", font=("Arial", 11)).pack(pady=(10, 2))
        self.u29_selected_text = tk.Text(self.root, width=70, height=8, font=("Arial", 11))
        self.u29_selected_text.pack(pady=6)
        self.u29_selected_text.focus_set()

        if self.u29_allow_typing and raw:
            tk.Label(self.root, text="Siziň ýazan ilkinji jogaplaryňyz (NUSGA):", font=("Arial", 10, "italic")).pack(pady=(8, 2))
            src = tk.Text(self.root, width=70, height=4, font=("Arial", 10))
            src.insert("1.0", raw)
            src.config(state="disabled")
            src.pack(pady=4)

        def next_step():
            selected = self.u29_selected_text.get("1.0", "end").strip()
            self.u29_all_rounds[-1]["selected"] = selected
            self._u29_rehearsal_screen()

        tk.Button(self.root, text="INDIKI", font=("Arial", 12, "bold"), width=18, command=next_step).pack(pady=10)
        self.add_exit_button()

    def _u29_rehearsal_screen(self):
        self.clear_window()
        last = self.u29_all_rounds[-1]
        selected = (last.get("selected") or "").strip()

        tk.Label(self.root, text="GAÝTALAMA", font=("Arial", 16, "bold"), fg="#2c3e50").pack(pady=10)
        tk.Label(self.root, text="Saýlanan sözlemleri sesli aýdyp görüň. Ynamlylyga we intonasiýa üns beriň.", 
                 font=("Arial", 11), wraplength=600, justify="center").pack(pady=6)

        tk.Label(self.root, text=f"Nusga: «{last.get('prompt','')}»", font=("Arial", 10, "bold"), wraplength=600, justify="center").pack(pady=4)

        box = tk.Text(self.root, width=70, height=8, font=("Arial", 11))
        box.insert("1.0", selected if selected else "(siz saýlanan sözlemleri girizmänsiňiz)")
        box.config(state="disabled")
        box.pack(pady=8)

        tk.Label(
            self.root, text="Çalt we ynamly gürläp bilýänçäňiz gaýtalaň.\nMaslahat: aýnanyň öňünde hem bolýar.",
            font=("Arial", 10), fg="#34495E", wraplength=600, justify="center"
        ).pack(pady=6)

        def next_round():
            if self.u29_round_idx < self.u29_rounds_total:
                self.u29_round_idx += 1
                self._u29_next_auto_round()
            else:
                messagebox.showinfo("Taýýar", "Türgenleşik tamamlandy. Menýu-a gaýtarylýar.")
                self.show_start_screen()

        tk.Button(self.root, text="INDIKI RAUND / TAMAMLA", font=("Arial", 12, "bold"), width=28, command=next_round).pack(pady=12)
        self.add_exit_button()


    # grimasa(mimika)
    def start_book_u1_setup(self):
        self.clear_window()
        tk.Label(self.root, text="Grimasa", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Şertleri sazlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Bir ädim üçin sekunt:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.book_u1_step_s_var = tk.IntVar(value=20)
        tk.Spinbox(box, from_=5, to=60, increment=5, width=7, textvariable=self.book_u1_step_s_var).grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )

        self.book_u1_mirror_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            box,
            text="Men aýnanyň öňünde (maslahat berilýär)",
            variable=self.book_u1_mirror_var,
            bg="#ecf0f1",
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(10, 0))

        def start():
            step_s = int(self.book_u1_step_s_var.get())
            self.start_book_u1(step_s=step_s)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#8E44AD", fg="white", width=18, command=start).pack(
            pady=18
        )
        self.add_exit_button()

    def start_book_u1(self, step_s=20):
        self.clear_window()
        self.book_u1_step_s = max(5, int(step_s))
        self.book_u1_steps = [
            "1) Grimasa ediň: haýwanlar we emosiýalar. Dişleriňizi görkeziň, gülüň, ýüzüňizi we burnuňyzy buruştyryň, gaşlaryňyzy ýokary galdyryň.",
            "2) Göz öňüne getiriň: süýji apelsin — indi bolsa turşy limon. Iň güýçli edip ýüzüňizi gyşardyň.",
            "3) Agzyňyzda gyzgyn kartoşka bar diýip göz öňüňe getiriň. Ony bir ýaňagyňyzdan beýlekisine geçiriň (agyz ýapyk).",
            "4) Gaşlaryňyzy ýokarda (saklaň), soň güýçli gözleriňizi ýumuň we dessine göýberiň. Soňra «gulaga çenli» ýylgyryş → dodaklar turbajyk ýaly.",
            "5) Ýolbars: agzyňyzy mümkin boldugyça giň açyň, dodaklary biri‑birine garşy çekiň (agzy ýapman).",
            "6) Iki ýaňagyňyzy hem çişiriň → birden «Pfu!» edip gaýtalaň. Soňra howany goýbermän ýaňagyňyzy çişiriň ýa-da çekiň.",
            "7) Bir ýaňagy «şar» ýaly çişirip, ýokarky dodagyňyzy aşagyndan beýleki ýaňa geçirip, soň aşakky dodagyň aşagyndan yzyna gaýtaryň.",
            "8) «Dodaklar gijeýär»: dodaklaryňyzy diş bilen «gaşap» görüň (ýokarky, aşaky). Soňra dodaklary dişleriň üstüne çekip görüň.",
        ]
        self.book_u1_idx = 0
        self._book_u1_show_step()

    def _book_u1_show_step(self):
        self.clear_window()
        total = len(self.book_u1_steps)
        idx = self.book_u1_idx
        if idx >= total:
            messagebox.showinfo("Taýýar", "M.N. №1 tamamlandy. Ýüz has erkin we «janly» bolmaly.")
            self.show_start_screen()
            return

        tk.Label(self.root, text=f"M.N. №1 (kitap) — ädim {idx+1}/{total}", font=("Arial", 16, "bold"), fg="#8E44AD").pack(pady=10)
        tk.Label(self.root, text=self.book_u1_steps[idx], font=("Arial", 12), wraplength=600, justify="left").pack(pady=10)
        self.book_u1_timer_lbl = tk.Label(self.root, text="", font=("Arial", 12, "bold"))
        self.book_u1_timer_lbl.pack(pady=6)

        tk.Button(self.root, text="INDIKI", font=("Arial", 12, "bold"), width=18, command=self._book_u1_next).pack(pady=10)
        self.add_exit_button()

        self.book_u1_step_started = time.time()
        self._book_u1_tick()

    def _book_u1_tick(self):
        left = self.book_u1_step_s - int(time.time() - self.book_u1_step_started)
        if left <= 0:
            self.book_u1_timer_lbl.config(text="Wagt. «INDIKI» basyň.")
            return
        self.book_u1_timer_lbl.config(text=f"Galdy: {left} sek")
        self.memory_timer = self.root.after(250, self._book_u1_tick)

    def _book_u1_next(self):
        self.book_u1_idx += 1
        self._book_u1_show_step()

    # dart we raht
    def start_book_u3_setup(self):
        self.clear_window()
        tk.Label(self.root, text="M.N. №3 (kitap): Dartgynlanmak we rahatlanmak", font=("Arial", 16, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Şertleri sazlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Dartgynlanmak (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.book_u3_tense_s_var = tk.IntVar(value=5)
        tk.Spinbox(box, from_=2, to=10, increment=1, width=7, textvariable=self.book_u3_tense_s_var).grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )

        tk.Label(box, text="Rahatlanmak (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=1, column=0, sticky="w", pady=(8, 0))
        self.book_u3_relax_s_var = tk.IntVar(value=5)
        tk.Spinbox(box, from_=2, to=20, increment=1, width=7, textvariable=self.book_u3_relax_s_var).grid(
            row=1, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        tk.Label(box, text="Umumy gaýtalanyşy:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=2, column=0, sticky="w", pady=(8, 0))
        self.book_u3_reps_var = tk.IntVar(value=5)
        tk.Spinbox(box, from_=1, to=10, increment=1, width=7, textvariable=self.book_u3_reps_var).grid(
            row=2, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        def start():
            tense_s = int(self.book_u3_tense_s_var.get())
            relax_s = int(self.book_u3_relax_s_var.get())
            reps = int(self.book_u3_reps_var.get())
            self.start_book_u3(tense_s=tense_s, relax_s=relax_s, reps=reps)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#2E86C1", fg="white", width=18, command=start).pack(
            pady=18
        )
        self.add_exit_button()

    def start_book_u3(self, tense_s=5, relax_s=5, reps=5):
        self.clear_window()
        self.book_u3_tense_s = max(1, int(tense_s))
        self.book_u3_relax_s = max(1, int(relax_s))
        self.book_u3_reps_total = max(1, int(reps))
        self.book_u3_rep_idx = 1

        intro = (
            "Arkan ýatyň we bedeni rahatlandyrmaga synanyşyň.\n"
            "Dartgynlygyň güýçli saklanýan ýerini belläň (boýun, eginler, ýüz, eller, daban we ş.m.).\n\n"
            "Indi: HEMMESINI DART → BIRDEN RAHATLAN."
        )
        tk.Label(self.root, text="Taýýarlyk", font=("Arial", 16, "bold"), fg="#2E86C1").pack(pady=10)
        tk.Label(self.root, text=intro, font=("Arial", 11), wraplength=600, justify="left").pack(pady=10)
        tk.Button(self.root, text="BAŞLA", font=("Arial", 12, "bold"), width=18, command=self._book_u3_tense).pack(pady=10)
        self.add_exit_button()

    def _book_u3_tense(self):
        self.clear_window()
        tk.Label(self.root, text=f"Şert {self.book_u3_rep_idx}/{self.book_u3_reps_total}", font=("Arial", 16, "bold"), fg="#2E86C1").pack(pady=10)
        tk.Label(
            self.root,
            text=(
                "HEMME BEDENI DARTYŇ (5 sek):\n"
                "- gözleriňizi ýumuň, äňleri gysyň, ýüzüňizi buruştyryň\n"
                "- eginleri dartyp ýokary çekiň\n"
                "- dem alyp, demi saklaň\n"
                "- elleri-aýaklary dartyň, elleriňizi ýumruk ediň\n"
                "- aýak barmaklaryny özüňize tarap çekiň"
            ),
            font=("Arial", 11),
            wraplength=600,
            justify="left",
        ).pack(pady=10)
        self.book_u3_timer_lbl = tk.Label(self.root, text="", font=("Arial", 12, "bold"))
        self.book_u3_timer_lbl.pack(pady=6)
        self.add_exit_button()
        self.book_u3_phase = "tense"
        self.book_u3_phase_started = time.time()
        self._book_u3_tick()

    def _book_u3_relax(self):
        self.clear_window()
        tk.Label(self.root, text=f"Sikl {self.book_u3_rep_idx}/{self.book_u3_reps_total}", font=("Arial", 16, "bold"), fg="#2E86C1").pack(pady=10)
        tk.Label(
            self.root,
            text="BIRDEN RAHATLANYŇ we erkin ýatyň.",
            font=("Arial", 12),
            wraplength=600,
            justify="center",
        ).pack(pady=20)
        self.book_u3_timer_lbl = tk.Label(self.root, text="", font=("Arial", 12, "bold"))
        self.book_u3_timer_lbl.pack(pady=6)
        self.add_exit_button()
        self.book_u3_phase = "relax"
        self.book_u3_phase_started = time.time()
        self._book_u3_tick()

    def _book_u3_tick(self):
        dur = self.book_u3_tense_s if self.book_u3_phase == "tense" else self.book_u3_relax_s
        left = dur - int(time.time() - self.book_u3_phase_started)
        if left <= 0:
            if self.book_u3_phase == "tense":
                self._book_u3_relax()
            else:
                if self.book_u3_rep_idx >= self.book_u3_reps_total:
                    messagebox.showinfo("Taýýar", "M.N. №3 tamamlandy. 10–15 sek doly rahatlykda ýatyň.")
                    self.show_start_screen()
                else:
                    self.book_u3_rep_idx += 1
                    self._book_u3_tense()
            return
        self.book_u3_timer_lbl.config(text=f"Galdy: {left} sek")
        self.memory_timer = self.root.after(250, self._book_u3_tick)

    # yat (5sek)
    def start_u30_setup(self):
        self.clear_window()
        tk.Label(self.root, text="M.N. №30: Suratlar", font=("Arial", 18, "bold"), fg="#2c3e50").pack(pady=12)
        tk.Label(self.root, text="Şertleri sazlaň:", font=("Arial", 12)).pack(pady=6)

        box = tk.Frame(self.root, bg="#ecf0f1", padx=12, pady=12)
        box.pack(padx=18, pady=10, fill="x")

        tk.Label(box, text="Düzgün:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=0, column=0, sticky="w")
        self.u30_mode_var = tk.StringVar(value="grid")
        tk.Radiobutton(box, text="Bir surat → saýlaw", variable=self.u30_mode_var, value="single", bg="#ecf0f1", anchor="w").grid(
            row=1, column=0, columnspan=2, sticky="w", pady=2
        )
        tk.Radiobutton(box, text="Tor (birnäçe bilelikde) → öýjükde näme bardy", variable=self.u30_mode_var, value="grid", bg="#ecf0f1", anchor="w").grid(
            row=2, column=0, columnspan=2, sticky="w", pady=2
        )

        tk.Label(box, text="Görkezme wagty (sek):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=3, column=0, sticky="w", pady=(10, 0))
        self.u30_show_s_var = tk.IntVar(value=5)
        tk.Spinbox(box, from_=1, to=10, increment=1, width=7, textvariable=self.u30_show_s_var).grid(
            row=3, column=1, sticky="w", padx=(10, 0), pady=(10, 0)
        )

        tk.Label(box, text="Jogap warianty:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=4, column=0, sticky="w", pady=(8, 0))
        self.u30_options_var = tk.IntVar(value=4)
        tk.Spinbox(box, from_=3, to=9, increment=1, width=7, textvariable=self.u30_options_var).grid(
            row=4, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        tk.Label(box, text="Raundlar:", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(row=5, column=0, sticky="w", pady=(8, 0))
        self.u30_rounds_var = tk.IntVar(value=10)
        tk.Spinbox(box, from_=3, to=50, increment=1, width=7, textvariable=self.u30_rounds_var).grid(
            row=5, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        tk.Label(box, text="Tor ölçegi («Tor» sazlama üçin):", font=("Arial", 11, "bold"), bg="#ecf0f1").grid(
            row=6, column=0, sticky="w", pady=(8, 0)
        )
        self.u30_grid_var = tk.IntVar(value=3)
        tk.Spinbox(box, from_=2, to=4, increment=1, width=7, textvariable=self.u30_grid_var).grid(
            row=6, column=1, sticky="w", padx=(10, 0), pady=(8, 0)
        )

        def start():
            mode = self.u30_mode_var.get()
            show_s = int(self.u30_show_s_var.get())
            options = int(self.u30_options_var.get())
            rounds = int(self.u30_rounds_var.get())
            grid_n = int(self.u30_grid_var.get())
            self.start_u30(mode=mode, show_s=show_s, options=options, rounds=rounds, grid_n=grid_n)

        tk.Button(self.root, text="BAŞLA", font=("Arial", 13, "bold"), bg="#D35400", fg="white", width=18, command=start).pack(pady=18)
        self.add_exit_button()

    def start_u30(self, mode="grid", show_s=5, options=4, rounds=10, grid_n=3):
        self.clear_window()
        self.u30_mode = mode if mode in ("single", "grid") else "grid"
        self.u30_show_s = max(1, int(show_s))
        self.u30_options = max(3, min(int(options), 9))
        self.u30_rounds_total = max(1, int(rounds))
        self.u30_round_idx = 1
        self.u30_correct = 0
        self.u30_grid_n = max(2, min(int(grid_n), 4))

        
        self.u30_pics = list(dict.fromkeys(self.shapes + ["☀", "☂", "☁", "☕", "☎", "✈", "⌛", "⌂"]))
        self._u30_show_round()

    def _u30_show_round(self):
        self.clear_window()
        if self.u30_round_idx > self.u30_rounds_total:
            acc = 0.0 if self.u30_rounds_total == 0 else round(100.0 * self.u30_correct / self.u30_rounds_total, 1)
            messagebox.showinfo("Jemi (suratlar)", f"Raund: {self.u30_rounds_total}\nDogry: {self.u30_correct}\nTakyklyk: {acc}%")
            self.show_start_screen()
            return

        tk.Label(self.root, text=f"Raund {self.u30_round_idx}/{self.u30_rounds_total}", font=("Arial", 14, "bold")).pack(pady=10)
        if getattr(self, "u30_mode", "grid") == "grid":
            tk.Label(self.root, text="Nirede durandygyny ýatlaň:", font=("Arial", 12)).pack(pady=6)
        else:
            tk.Label(self.root, text="Suraty ýatlaň:", font=("Arial", 12)).pack(pady=6)

        if getattr(self, "u30_mode", "grid") == "grid":
            n = getattr(self, "u30_grid_n", 3)
            total = n * n
            
            if len(self.u30_pics) >= total:
                grid_pics = random.sample(self.u30_pics, total)
            else:
                grid_pics = [random.choice(self.u30_pics) for _ in range(total)]
            self.u30_grid_pics = grid_pics
            self.u30_target_idx = random.randrange(total)
            self.u30_correct_pic = grid_pics[self.u30_target_idx]

            frame = tk.Frame(self.root)
            frame.pack(pady=18)
            
            fs = 52 if n == 2 else (44 if n == 3 else 36)
            for i, p in enumerate(grid_pics):
                tk.Label(frame, text=p, font=("Arial", fs, "bold"), width=2, height=1, relief="ridge", bg="white").grid(
                    row=i // n, column=i % n, padx=6, pady=6
                )
        else:
            self.u30_correct_pic = random.choice(self.u30_pics)
            tk.Label(self.root, text=self.u30_correct_pic, font=("Arial", 90, "bold")).pack(pady=20)

        self.add_exit_button()
        self.memory_timer = self.root.after(self.u30_show_s * 1000, self._u30_ask)

    def _u30_ask(self):
        self.clear_window()
        if getattr(self, "u30_mode", "grid") == "grid":
            n = getattr(self, "u30_grid_n", 3)
            idx = getattr(self, "u30_target_idx", 0)
            r, c = (idx // n) + 1, (idx % n) + 1
            tk.Label(self.root, text=f"Öýjükde näme bardy: setir {r}, sütün {c}?", font=("Arial", 14, "bold")).pack(pady=12)
        else:
            tk.Label(self.root, text="Haýsy surat bardy?", font=("Arial", 14, "bold")).pack(pady=12)

        
        pool = [p for p in self.u30_pics if p != self.u30_correct_pic]
        k = max(2, self.u30_options - 1)
        opts = random.sample(pool, k=min(k, len(pool))) + [self.u30_correct_pic]
        random.shuffle(opts)

        grid = tk.Frame(self.root)
        grid.pack(pady=10)
        for i, p in enumerate(opts):
            tk.Button(
                grid,
                text=p,
                font=("Arial", 30, "bold"),
                width=4,
                height=2,
                command=lambda choice=p: self._u30_answer(choice),
            ).grid(row=i // 3, column=i % 3, padx=8, pady=8)

        self.add_exit_button()

    def _u30_answer(self, choice):
        if choice == self.u30_correct_pic:
            self.u30_correct += 1
        self.u30_round_idx += 1
        self._u30_show_round()

    def save_record(self, t, mode="shulte"):
        
        recs = []
        if os.path.exists(self.records_file):
            with open(self.records_file, "r", encoding="utf-8") as f:
                for line in f.readlines():
                    line = line.strip()
                    if not line:
                        continue
                    if "|" in line:
                        m, sec = line.split("|", 1)
                        try:
                            recs.append((m, float(sec)))
                        except ValueError:
                            pass
                    else:
                        
                        try:
                            recs.append(("shulte_5x5_asc", float(line)))
                        except ValueError:
                            pass

        recs.append((mode, float(t)))

        
        by_mode = {}
        for m, sec in recs:
            by_mode.setdefault(m, []).append(sec)
        for m in by_mode:
            by_mode[m] = sorted(by_mode[m])[:5]

        with open(self.records_file, "w", encoding="utf-8") as f:
            for m in sorted(by_mode.keys()):
                for sec in by_mode[m]:
                    f.write(f"{m}|{sec}\n")

    def show_records(self):
        if not os.path.exists(self.records_file):
            messagebox.showinfo("Rekordlar", "Boş")
        else:
            by_mode = {}
            with open(self.records_file, "r", encoding="utf-8") as f:
                for line in f.readlines():
                    line = line.strip()
                    if not line:
                        continue
                    if "|" in line:
                        m, sec = line.split("|", 1)
                        by_mode.setdefault(m, []).append(sec)
                    else:
                        by_mode.setdefault("shulte_5x5_asc", []).append(line)

            parts = []
            for m in sorted(by_mode.keys()):
                parts.append(m)
                parts.extend([f"  {x}" for x in by_mode[m][:5]])
                parts.append("")
            messagebox.showinfo("Rekordlar (sek)", "\n".join(parts).strip())

if __name__ == "__main__":
    root = tk.Tk(); app = AgentTrainer(root); root.mainloop()
