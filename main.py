import tkinter as tk
from tkinter import messagebox
import random


class WordleLogicEngine:
    def __init__(self):
        self.target_word = ""
        self.current_attempt = 0
        self.max_attempts = 6
        self.word_length = 5
        self.hebrew_dictionary = set()

        self.load_hebrew_dictionary_to_memory()
        self.set_daily_target_word()

    def load_hebrew_dictionary_to_memory(self):
        raw_words_block = """
        שולחן מדינה משפחה תיאום ערימה מערכת תמונה עבודה תשובה קבוצה יכולת סיפור חולצה ציפור 
        שמיים כניסה יציאה פרצוף מאפיל פיתוח מיוחד אחרון תקווה אמונה מחברת מדרכה רמזור מנהרה 
        בניין מקלחת מנורה צפירה שריקה צעצוע מסלול בריכה צלילה גלישה שמשיה אוניה זריחה שקיעה 
        ראשון שלישי רביעי חמישי חתונה ספרים פרחים חדרים דלתות קירות סרטים הצגות אנשים 
        בגדים חופים מרשים עננים מכשיר ירקות ענבים אבטיח כרטיס אשראי שירות מכירה קופאי קניון 
        תרופה זריקה רעידה בדיקה גרעון מרפאה פלסטר משטרה ניידת ספינה מלחמה ממשלה שכונה הצבעה 
        מפלגה דרכון תעודה ריפוד יהדות נצרות אסלאם תפילה כנסיה צילום ריקוד שירים משורר 
        הופעה גלריה ספורט קפיצה תחרות מדליה ילדים מכללה תלמיד שיעור הפסקה תארים 
        מדעים עברית ספרות חומרה תוכנה קישור קבצים תיקיה סיסמה משתמש חשבון תגובה 
        שיתוף תהליך אירוע סביבה שמירה יצירה קריאה כתיבה אבטחה כלכלה חקירה תביעה 
        חללית מצלמה מסגרת תרמיל מדורה חורשה ביטול חיבור חיסור חילוק פתרון משימה 
        סיכום פירוט אזהרה המלצה דרישה תלונה דיבור שתיקה לחישה הליכה עמידה ישיבה 
        שכיבה שחייה נהיגה הפלגה רכיבה אכילה שתייה בליעה לעיסה טעימה ראייה שמיעה 
        נגיעה מישוש חשיבה הרגשה ידיעה דמיון הצלחה יתרון הוצאה הכנסה תשלום מזומן 
        נחושת שבירה עופרת אוויר מעיין מישור מחשבה רעיון משאית צוללת סוודר כפפות 
        חגורה עניבה איפור מברשת מטאטא ניקוי כביסה ייבוש גיהוץ בישול אפייה טיגון 
        צלייה מסירה חיתוך קילוף ערבוב מזיגה כורסה וילון טלפון סוללה ארמון תאורה 
        פטריה אפונה קישוא טחינה חומוס עדשים גבינה וודקה טקילה פסנתר כינור תופים 
        גיטרה רמקול פורמט פלייר מנעול קרטון פרווה מחרשה חליבה חולדה ינשוף 
        ברווז אפרוח מסירה עכביש דבורה תולעת צפרדע קרפדה תמנון אלמוג פתאום 
        מספיק עצבים ניתוח מדחום אתמול מוקדם מאוחר תוצאה אגרוף מתוקה מלוחה צהובה 
        כחולה שחורה אדומה ירוקה גדולה קטנים ארוכה חלשים חזקים רחוקה קרובה איטית 
        פשוטה טבעית מוזרה מתונה מבריק עמומה שקופה שלמים חלקית מיותר חשובה פנימי 
        מצוין קדמית אחורי כפולה פלילי אזרחי משולש מרובע עיגול 
        ארנבת כסאות צלחות ספלים 
        גזעים אבנים סלעים חולות גשמים ברקים רעמים 
        שלגים טיפות תמרור פקקים תאונה 
        אחיות סירות רכבות פנסים שטרות 
        קבלות הנחות מתנות עטיפה עוגות משחקי בובות קלפים 
        קוביה נסיכה סוסים דרקון מכשפה פירות 
        איתות מילים אגדות מכחול דפדפת 
        תיקים ילקוט כיתות מורים צלצול טקסים 
        שבתות עונות חודשי שניות רגעים זמנים 
        """
        self.hebrew_dictionary = {
            word.strip() for word in raw_words_block.split()
            if len(word.strip()) == self.word_length
        }

    def set_daily_target_word(self):
        if not self.hebrew_dictionary:
            self.target_word = "שולחן"
            return
        words_list = list(self.hebrew_dictionary)
        self.target_word = random.choice(words_list)
        print(f"Debug: The target word is: {self.target_word}")

    def is_valid_hebrew_word(self, word: str) -> bool:
        return word in self.hebrew_dictionary

    def evaluate_guess_against_target_word(self, guess: str) -> list[str]:
        colors = ["gray"] * self.word_length
        target_letter_counts = {}
        for char in self.target_word:
            target_letter_counts[char] = target_letter_counts.get(char, 0) + 1

        for i in range(self.word_length):
            if guess[i] == self.target_word[i]:
                colors[i] = "green"
                target_letter_counts[guess[i]] -= 1

        for i in range(self.word_length):
            if colors[i] == "gray":
                char = guess[i]
                if char in target_letter_counts and target_letter_counts[char] > 0:
                    colors[i] = "yellow"
                    target_letter_counts[char] -= 1

        return colors

    def check_win_or_lose_condition(self, guess: str) -> str:
        self.current_attempt += 1
        if guess == self.target_word:
            return 'win'
        elif self.current_attempt >= self.max_attempts:
            return 'lose'
        else:
            return 'continue'


class WordleUI:
    def __init__(self, root, logic_engine: WordleLogicEngine):
        self.root = root
        self.root.title("Wordle v2")

        self.bg_color = self.generate_light_color()
        self.root.configure(bg=self.bg_color)

        self.logic = logic_engine

        self.current_row = 0
        self.current_col = 0
        self.labels_grid = []
        self.keyboard_buttons = {}
        self.is_animating = False

        self.create_grid_ui()
        self.create_virtual_keyboard_ui()

        self.root.bind("<Key>", self.handle_physical_keyboard_event)

    def generate_light_color(self):
        r = random.randint(235, 255)
        g = random.randint(235, 255)
        b = random.randint(235, 255)
        return f"#{r:02x}{g:02x}{b:02x}"

    def create_grid_ui(self):
        grid_frame = tk.Frame(self.root, bg=self.bg_color)
        grid_frame.pack(pady=15)

        for row in range(self.logic.max_attempts):
            row_labels = []
            for col in range(self.logic.word_length):
                lbl = tk.Label(grid_frame, text="", width=3, height=1,
                               font=("Helvetica", 28, "bold"),
                               bg="#ffffff", fg="black",
                               relief="solid", borderwidth=2)
                lbl.grid(row=row, column=self.logic.word_length - 1 - col, padx=4, pady=4)
                row_labels.append(lbl)
            self.labels_grid.append(row_labels)

    def create_virtual_keyboard_ui(self):
        keyboard_frame = tk.Frame(self.root, bg=self.bg_color)
        keyboard_frame.pack(side="bottom", pady=10)

        row1 = ["ק", "ר", "א", "ט", "ו", "ן", "ם", "פ"]
        row2 = ["ש", "ד", "ג", "כ", "ע", "י", "ח", "ל", "ך", "ף"]
        row3 = ["ז", "ס", "ב", "ה", "נ", "מ", "צ", "ת", "ץ"]
        rows = [row1, row2, row3]

        for r_idx, row in enumerate(rows):
            row_frame = tk.Frame(keyboard_frame, bg=self.bg_color)
            row_frame.pack(side="top", pady=2)

            if r_idx == 2:
                btn_enter = tk.Button(row_frame, text="Enter", width=5, height=1,
                                      command=self.on_enter_press, font=("Helvetica", 12, "bold"))
                btn_enter.pack(side="left", padx=3)

            for char in row:
                btn = tk.Button(row_frame, text=char, width=3, height=1,
                                font=("Helvetica", 14),
                                command=lambda c=char: self.on_key_press(c))
                btn.pack(side="left", padx=2)
                self.keyboard_buttons[char] = btn

            if r_idx == 2:
                btn_del = tk.Button(row_frame, text="Del", width=5, height=1,
                                    command=self.on_delete_press, font=("Helvetica", 12, "bold"))
                btn_del.pack(side="left", padx=3)
    def handle_physical_keyboard_event(self, event):
        if self.is_animating: return

        char = event.char.lower()

        eng_to_heb = {
            'q': '/', 'w': '\'', 'e': 'ק', 'r': 'ר', 't': 'א', 'y': 'ט', 'u': 'ו', 'i': 'ן', 'o': 'ם', 'p': 'פ',
            'a': 'ש', 's': 'ד', 'd': 'ג', 'f': 'כ', 'g': 'ע', 'h': 'י', 'j': 'ח', 'k': 'ל', 'l': 'ך', ';': 'ף',
            'z': 'ז', 'x': 'ס', 'c': 'ב', 'v': 'ה', 'b': 'נ', 'n': 'מ', 'm': 'צ', ',': 'ת', '.': 'ץ'
        }

        if char in eng_to_heb:
            char = eng_to_heb[char]

        if 'א' <= char <= 'ת':
            self.on_key_press(char)
        elif event.keysym == "Return":
            self.on_enter_press()
        elif event.keysym == "BackSpace":
            self.on_delete_press()

    def on_key_press(self, char: str):
        if getattr(self, 'is_animating', False): return
        if self.current_col < self.logic.word_length and self.current_row < self.logic.max_attempts:
            lbl = self.labels_grid[self.current_row][self.current_col]
            lbl.config(text=char)
            self.current_col += 1

    def on_delete_press(self):
        if getattr(self, 'is_animating', False): return
        if self.current_col > 0:
            self.current_col -= 1
            lbl = self.labels_grid[self.current_row][self.current_col]
            lbl.config(text="")

    def on_enter_press(self):
        if getattr(self, 'is_animating', False): return

        if self.current_col < self.logic.word_length:
            messagebox.showwarning("שגיאה", "חסרות אותיות במילה!")
            return

        guess_chars = []
        for col in range(self.logic.word_length):
            guess_chars.append(self.labels_grid[self.current_row][col].cget("text"))
        guess = "".join(guess_chars)

        if not self.logic.is_valid_hebrew_word(guess):
            messagebox.showwarning("שגיאה", "המילה לא נמצאת במילון!")
            return

        colors = self.logic.evaluate_guess_against_target_word(guess)
        self.update_grid_colors_with_animation(colors, guess)

    def update_grid_colors_with_animation(self, colors: list[str], guess: str):
        self.is_animating = True
        color_map = {"green": "#538d4e", "yellow": "#b59f3b", "gray": "#3a3a3c"}

        for col, color_name in enumerate(colors):
            hex_color = color_map.get(color_name, "#ffffff")
            delay = col * 400
            self.root.after(delay, self.animate_single_letter, self.current_row, col, hex_color)

        total_delay = self.logic.word_length * 400
        self.root.after(total_delay, self.post_animation_check, guess)

    def animate_single_letter(self, row, col, hex_color):
        lbl = self.labels_grid[row][col]
        lbl.config(bg=hex_color, fg="white")

        char = lbl.cget("text")
        if char in self.keyboard_buttons:
            self.keyboard_buttons[char].config(bg=hex_color, fg="white")

    def post_animation_check(self, guess: str):
        self.is_animating = False

        game_state = self.logic.check_win_or_lose_condition(guess)
        if game_state == "win":
            messagebox.showinfo("ניצחון!", "כל הכבוד! גילית את המילה.")
            self.root.destroy()
        elif game_state == "lose":
            messagebox.showinfo("הפסד", f"לא נורא. המילה הייתה: {self.logic.target_word}")
            self.root.destroy()
        else:
            self.current_row += 1
            self.current_col = 0

if __name__ == "__main__":
    root = tk.Tk()
    engine = WordleLogicEngine()
    app = WordleUI(root, engine)
    root.mainloop()