import tkinter as tk

class ModernMessageBox:
    @staticmethod
    def show(parent, title, message, msg_type="info"):
        dialog = tk.Toplevel(parent)
        dialog.title("")
        
        # Calculate height based on message length
        message_lines = message.count('\n') + 1
        estimated_height = 280 + (message_lines * 25)
        estimated_height = max(350, min(estimated_height, 500))  # Min 350, Max 500
        
        dialog.geometry(f"550x{estimated_height}")
        dialog.configure(bg="#1a1a2e")
        dialog.resizable(False, False)
        dialog.transient(parent)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (550 // 2)
        y = (dialog.winfo_screenheight() // 2) - (estimated_height // 2)
        dialog.geometry(f"550x{estimated_height}+{x}+{y}")
        
        # Icon and color based on type
        if msg_type == "error":
            icon = "❌"
            color = "#ff4757"
        elif msg_type == "success":
            icon = "✅"
            color = "#00ff88"
        elif msg_type == "warning":
            icon = "⏰"
            color = "#ff9900"
        elif msg_type == "gameover":
            icon = "💀"
            color = "#ff0000"
        else:
            icon = "ℹ️"
            color = "#00d4ff"
        
        # Content frame
        content_frame = tk.Frame(dialog, bg="#0f3460")
        content_frame.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Icon
        icon_label = tk.Label(
            content_frame,
            text=icon,
            font=("Arial", 48),
            bg="#0f3460",
            fg=color
        )
        icon_label.pack(pady=(25, 5))
        
        # Title
        title_label = tk.Label(
            content_frame,
            text=title,
            font=("Arial", 22, "bold"),
            bg="#0f3460",
            fg=color
        )
        title_label.pack(pady=(5, 15))
        
        # Message
        message_label = tk.Label(
            content_frame,
            text=message,
            font=("Arial", 13),
            bg="#0f3460",
            fg="#ffffff",
            wraplength=480,
            justify="center"
        )
        message_label.pack(pady=(5, 20), padx=20)
        
        # OK Button
        ok_btn = tk.Button(
            content_frame,
            text="OK",
            font=("Arial", 14, "bold"),
            bg=color,
            fg="#1a1a2e",
            activebackground=color,
            command=dialog.destroy,
            cursor="hand2",
            padx=50,
            pady=12,
            relief="flat",
            width=15
        )
        ok_btn.pack(pady=(10, 25))
        
        # Bind Enter key to close
        dialog.bind("<Return>", lambda e: dialog.destroy())
        dialog.bind("<Escape>", lambda e: dialog.destroy())
        
        # Wait for dialog to close
        dialog.wait_window()

class RiddleDoorGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Mystery Doors - 10 Levels Challenge")
        self.root.geometry("900x750")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(False, False)
        
        self.current_level = 0
        self.current_question = 0
        self.score = 0
        self.lives = 3
        self.mistakes_on_current = 0  # Track mistakes per question
        self.time_left = 90  # 1 minute 30 seconds
        self.timer_running = False
        self.timer_id = None
        
        # 10 Levels with 5 questions each
        self.levels = [
            # Level 1 - Easy Riddles
            [
                {"question": "I speak without a mouth and hear without ears.\nI have no body, but come alive with wind.\nWhat am I?", "answer": "echo", "hint1": "It's a sound phenomenon", "hint2": "You often hear it in caves or mountains"},
                {"question": "The more you take, the more you leave behind.\nWhat am I?", "answer": "footsteps", "hint1": "You create these when you walk", "hint2": "They can be tracked in sand or snow"},
                {"question": "What has hands but cannot clap?", "answer": "clock", "hint1": "It tells you something important", "hint2": "You look at it to know the time"},
                {"question": "What gets wet while drying?", "answer": "towel", "hint1": "Found in your bathroom", "hint2": "You use it after a shower"},
                {"question": "What has a head and tail but no body?", "answer": "coin", "hint1": "It's made of metal", "hint2": "You use it to buy things"}
            ],
            # Level 2 - Nature Riddles
            [
                {"question": "I fall from the sky but I'm not rain.\nI'm white and cold.\nWhat am I?", "answer": "snow", "hint1": "Winter weather", "hint2": "Children love to build things with it"},
                {"question": "I have roots that nobody sees.\nI'm taller than trees.\nWhat am I?", "answer": "mountain", "hint1": "It's a landform", "hint2": "People climb it for adventure"},
                {"question": "I come out at night without being called.\nI disappear in the day without being stolen.\nWhat am I?", "answer": "stars", "hint1": "They're in the sky", "hint2": "Astronomers study them"},
                {"question": "I run but never walk.\nI have a mouth but never talk.\nWhat am I?", "answer": "river", "hint1": "It's a body of water", "hint2": "It flows from mountains to the sea"},
                {"question": "I have bark but I'm not a dog.\nI have rings but I'm not jewelry.\nWhat am I?", "answer": "tree", "hint1": "It's a plant", "hint2": "Birds make nests in it"}
            ],
            # Level 3 - Object Riddles
            [
                {"question": "I have cities, but no houses.\nI have mountains, but no trees.\nI have water, but no fish.\nWhat am I?", "answer": "map", "hint1": "It helps with navigation", "hint2": "You unfold it to see locations"},
                {"question": "What has keys but no locks,\nspace but no room,\nand you can enter but can't go inside?", "answer": "keyboard", "hint1": "It's a computer accessory", "hint2": "You type on it"},
                {"question": "I have a neck but no head.\nI wear a cap but have no face.\nWhat am I?", "answer": "bottle", "hint1": "It holds liquids", "hint2": "You can drink from it"},
                {"question": "I have teeth but cannot bite.\nWhat am I?", "answer": "comb", "hint1": "Used for grooming", "hint2": "Found in your bathroom"},
                {"question": "I have a face and two hands,\nbut no arms or legs.\nWhat am I?", "answer": "clock", "hint1": "It hangs on the wall", "hint2": "It ticks and shows time"}
            ],
            # Level 4 - Tricky Riddles
            [
                {"question": "What can travel around the world\nwhile staying in the corner?", "answer": "stamp", "hint1": "It goes on letters", "hint2": "Post offices sell them"},
                {"question": "What gets bigger the more you take away from it?", "answer": "hole", "hint1": "It's empty space", "hint2": "Digging makes it larger"},
                {"question": "I'm light as a feather,\nbut the strongest person can't hold me for long.\nWhat am I?", "answer": "breath", "hint1": "You need it to live", "hint2": "You inhale and exhale it"},
                {"question": "What goes up but never comes down?", "answer": "age", "hint1": "Everyone has it", "hint2": "You celebrate it with birthdays"},
                {"question": "I have four legs in the morning,\ntwo legs at noon,\nand three legs in the evening.\nWhat am I?", "answer": "human", "hint1": "It's about life stages", "hint2": "Baby crawls, adult walks, elder uses cane"}
            ],
            # Level 5 - Word Riddles
            [
                {"question": "What word becomes shorter\nwhen you add two letters to it?", "answer": "short", "hint1": "It's an adjective", "hint2": "Think literally about the word itself"},
                {"question": "What five-letter word becomes shorter\nwhen you add two letters to it?", "answer": "short", "hint1": "Add 'er' to it", "hint2": "The opposite of tall"},
                {"question": "What begins with T, ends with T,\nand has T in it?", "answer": "teapot", "hint1": "You use it for drinks", "hint2": "British people love it"},
                {"question": "What word is spelled incorrectly\nin every dictionary?", "answer": "incorrectly", "hint1": "It's in the question itself", "hint2": "Think about the word 'incorrectly'"},
                {"question": "What can you hold without ever\ntouching or using your hands?", "answer": "breath", "hint1": "Related to breathing", "hint2": "You do it constantly to live"}
            ],
            # Level 6 - Logic Riddles
            [
                {"question": "I am taken from a mine and shut in a wooden case,\nfrom which I am never released.\nYet I am used by almost everyone.\nWhat am I?", "answer": "pencil lead", "hint1": "It's used for writing", "hint2": "It's graphite, not actual lead"},
                {"question": "What has many keys but can't open\nany doors or locks?", "answer": "piano", "hint1": "It's a musical instrument", "hint2": "You press its keys to make music"},
                {"question": "What has one eye but cannot see?", "answer": "needle", "hint1": "Used for sewing", "hint2": "Thread goes through it"},
                {"question": "What can fill a room but takes up no space?", "answer": "light", "hint1": "You can see it", "hint2": "Comes from bulbs or sun"},
                {"question": "I can be cracked, made, told, and played.\nWhat am I?", "answer": "joke", "hint1": "It makes people laugh", "hint2": "Comedians tell them"}
            ],
            # Level 7 - Advanced Riddles
            [
                {"question": "The more of me there is,\nthe less you can see.\nWhat am I?", "answer": "darkness", "hint1": "Opposite of light", "hint2": "It's nighttime without any illumination"},
                {"question": "I'm always hungry and must be fed.\nThe finger I touch will soon turn red.\nWhat am I?", "answer": "fire", "hint1": "It's hot and burns", "hint2": "You need it for camping"},
                {"question": "I have no life, but I can die.\nWhat am I?", "answer": "battery", "hint1": "It powers devices", "hint2": "Your phone needs it"},
                {"question": "What can you catch but not throw?", "answer": "cold", "hint1": "It's an illness", "hint2": "You sneeze when you have it"},
                {"question": "What has words but never speaks?", "answer": "book", "hint1": "You read it", "hint2": "Libraries are full of them"}
            ],
            # Level 8 - Mystery Riddles
            [
                {"question": "I'm tall when I'm young,\nand short when I'm old.\nWhat am I?", "answer": "candle", "hint1": "It gives light", "hint2": "It melts as it burns"},
                {"question": "What belongs to you but other people\nuse it more than you do?", "answer": "name", "hint1": "You were given it at birth", "hint2": "People call you by it"},
                {"question": "I shave every day but my beard\nstays the same.\nWhat am I?", "answer": "barber", "hint1": "It's a profession", "hint2": "Works in a hair salon"},
                {"question": "What building has the most stories?", "answer": "library", "hint1": "It's full of books", "hint2": "It's a quiet place for reading"},
                {"question": "What can point in every direction\nbut can't reach the destination?", "answer": "finger", "hint1": "It's part of your body", "hint2": "You have five on each hand"}
            ],
            # Level 9 - Expert Riddles
            [
                {"question": "I never was, am always to be.\nNo one ever saw me, nor ever will.\nYet I am the confidence of all\nwho live and breathe.\nWhat am I?", "answer": "tomorrow", "hint1": "It's about time", "hint2": "It comes after today"},
                {"question": "I am not alive, but I grow.\nI don't have lungs, but I need air.\nWhat am I?", "answer": "fire", "hint1": "It's hot and bright", "hint2": "Water can extinguish it"},
                {"question": "What disappears the moment you say its name?", "answer": "silence", "hint1": "It's the absence of sound", "hint2": "Libraries require it"},
                {"question": "I can fly without wings.\nI can cry without eyes.\nWhat am I?", "answer": "cloud", "hint1": "It's in the sky", "hint2": "It brings rain"},
                {"question": "What is always in front of you\nbut can't be seen?", "answer": "future", "hint1": "It's about time", "hint2": "It hasn't happened yet"}
            ],
            # Level 10 - Master Level
            [
                {"question": "I am the beginning of the end,\nthe end of every place.\nI am the beginning of eternity,\nthe end of time and space.\nWhat am I?", "answer": "e", "hint1": "It's a letter", "hint2": "Look at the first and last letters of the words"},
                {"question": "What is so fragile that saying its name breaks it?", "answer": "silence", "hint1": "It's the absence of noise", "hint2": "Speaking disrupts it"},
                {"question": "I have no beginning, end, or middle.\nWhat am I?", "answer": "circle", "hint1": "It's a shape", "hint2": "It goes round and round"},
                {"question": "What comes once in a minute,\ntwice in a moment,\nbut never in a thousand years?", "answer": "m", "hint1": "It's a letter", "hint2": "Count the letter M in each word"},
                {"question": "I am always coming but never arrive.\nWhat am I?", "answer": "tomorrow", "hint1": "It's about time", "hint2": "When it arrives, it becomes today"}
            ]
        ]
        
        self.create_widgets()
        self.show_welcome_screen()
    
    def create_widgets(self):
        self.main_frame = tk.Frame(self.root, bg="#1a1a2e")
        self.main_frame.pack(fill="both", expand=True)
    
    def clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    def stop_timer(self):
        self.timer_running = False
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
    
    def start_timer(self):
        self.time_left = 90
        self.timer_running = True
        self.update_timer()
    
    def update_timer(self):
        if not self.timer_running:
            return
        
        if self.time_left > 0:
            self.time_left -= 1
            
            # Update timer display
            minutes = self.time_left // 60
            seconds = self.time_left % 60
            self.timer_label.config(text=f"⏱️ {minutes}:{seconds:02d}")
            
            # Change color based on time left
            if self.time_left <= 10:
                self.timer_label.config(fg="#ff0000")  # Red
            elif self.time_left <= 30:
                self.timer_label.config(fg="#ff9900")  # Orange
            else:
                self.timer_label.config(fg="#00ff88")  # Green
            
            self.timer_id = self.root.after(1000, self.update_timer)
        else:
            # Time's up!
            self.timer_running = False
            self.time_up()
    
    def time_up(self):
        self.lives -= 1
        self.mistakes_on_current += 1
        
        if self.lives <= 0:
            self.stop_timer()
            ModernMessageBox.show(
                self.root,
                "Game Over",
                f"Time's up! No lives remaining.\n\nThe answer was: {self.levels[self.current_level][self.current_question]['answer']}",
                "gameover"
            )
            self.show_game_over_screen()
        else:
            self.stop_timer()
            riddle = self.levels[self.current_level][self.current_question]
            
            # Build hint message based on number of mistakes
            hint_msg = f"Time ran out! Try again!\n\nLives remaining: {self.lives}\n\n"
            
            if self.mistakes_on_current == 1:
                # First mistake - show hint1
                hint_msg += f"💡 Hint: {riddle['hint1']}"
            elif self.mistakes_on_current >= 2:
                # Second mistake - show both hints
                hint_msg += f"💡 Hint 1: {riddle['hint1']}\n💡 Hint 2: {riddle['hint2']}"
            
            ModernMessageBox.show(
                self.root,
                "Time's Up!",
                hint_msg,
                "warning"
            )
            # Stay on the same question, just refresh to show updated lives
            self.show_game_screen()
    
    def show_welcome_screen(self):
        self.clear_frame()
        
        title = tk.Label(
            self.main_frame,
            text="🚪 MYSTERY DOORS 🚪",
            font=("Arial", 48, "bold"),
            bg="#1a1a2e",
            fg="#00d4ff"
        )
        title.pack(pady=60)
        
        subtitle = tk.Label(
            self.main_frame,
            text="10 Levels • 5 Questions Each • 50 Riddles Total",
            font=("Arial", 18),
            bg="#1a1a2e",
            fg="#ffffff"
        )
        subtitle.pack(pady=15)
        
        rules_frame = tk.Frame(self.main_frame, bg="#0f3460", relief="flat")
        rules_frame.pack(pady=30, padx=100, fill="x")
        
        rules_title = tk.Label(
            rules_frame,
            text="⚡ GAME RULES ⚡",
            font=("Arial", 16, "bold"),
            bg="#0f3460",
            fg="#ffd700"
        )
        rules_title.pack(pady=15)
        
        rules_text = tk.Label(
            rules_frame,
            text="• You have 3 LIVES per question (❤️ ❤️ ❤️)\n• Each question has 1:30 timer\n• Wrong answer = Lose 1 life (stay on question)\n• Time runs out = Lose 1 life (stay on question)\n• Lives reset to 3 on next question\n• 0 Lives = Game Over!",
            font=("Arial", 14),
            bg="#0f3460",
            fg="#ffffff",
            justify="left"
        )
        rules_text.pack(pady=(0, 20))
        
        start_btn = tk.Button(
            self.main_frame,
            text="START ADVENTURE",
            font=("Arial", 18, "bold"),
            bg="#00d4ff",
            fg="#1a1a2e",
            activebackground="#00a8cc",
            activeforeground="#ffffff",
            command=self.show_game_screen,
            cursor="hand2",
            padx=40,
            pady=20,
            relief="flat"
        )
        start_btn.pack(pady=30)
    
    def show_game_screen(self):
        self.clear_frame()
        
        # Top bar with level, score, lives, and timer
        top_frame = tk.Frame(self.main_frame, bg="#16213e", height=80)
        top_frame.pack(fill="x")
        top_frame.pack_propagate(False)
        
        # Left side - Level
        level_label = tk.Label(
            top_frame,
            text=f"LEVEL {self.current_level + 1}",
            font=("Arial", 20, "bold"),
            bg="#16213e",
            fg="#00d4ff"
        )
        level_label.place(x=30, y=15)
        
        # Center - Lives (with proper heart display)
        lives_frame = tk.Frame(top_frame, bg="#16213e")
        lives_frame.place(relx=0.5, y=20, anchor="n")
        
        for i in range(3):
            if i < self.lives:
                # Red heart for remaining lives
                heart = tk.Label(
                    lives_frame,
                    text="♥",
                    font=("Arial", 28, "bold"),
                    bg="#16213e",
                    fg="#ff0000"  # Bright red color
                )
            else:
                # Broken heart for lost lives
                heart = tk.Label(
                    lives_frame,
                    text="💔",
                    font=("Arial", 24),
                    bg="#16213e"
                )
            heart.pack(side="left", padx=3)
        
        # Right side - Score
        score_label = tk.Label(
            top_frame,
            text=f"⭐ {self.score}",
            font=("Arial", 18),
            bg="#16213e",
            fg="#ffd700"
        )
        score_label.place(x=770, y=15)
        
        # Timer bar (second row)
        timer_frame = tk.Frame(self.main_frame, bg="#0f3460", height=50)
        timer_frame.pack(fill="x")
        timer_frame.pack_propagate(False)
        
        self.timer_label = tk.Label(
            timer_frame,
            text="⏱️ 1:30",
            font=("Arial", 24, "bold"),
            bg="#0f3460",
            fg="#00ff88"
        )
        self.timer_label.pack(pady=8)
        
        # Question progress indicators (1-2-3-4-5 circles)
        progress_frame = tk.Frame(self.main_frame, bg="#1a1a2e")
        progress_frame.pack(pady=25)
        
        for i in range(5):
            if i < self.current_question:
                # Completed question - green
                color = "#00ff88"
                text_color = "#1a1a2e"
                text = "✓"
            elif i == self.current_question:
                # Current question - blue
                color = "#00d4ff"
                text_color = "#1a1a2e"
                text = str(i + 1)
            else:
                # Upcoming question - gray
                color = "#444444"
                text_color = "#888888"
                text = str(i + 1)
            
            circle = tk.Label(
                progress_frame,
                text=text,
                font=("Arial", 16, "bold"),
                bg=color,
                fg=text_color,
                width=3,
                height=1,
                relief="flat"
            )
            circle.pack(side="left", padx=8)
        
        # Riddle container
        riddle_frame = tk.Frame(self.main_frame, bg="#0f3460")
        riddle_frame.pack(padx=60, pady=20, fill="both", expand=True)
        
        # Question number
        q_num_label = tk.Label(
            riddle_frame,
            text=f"Question {self.current_question + 1} of 5",
            font=("Arial", 14, "italic"),
            bg="#0f3460",
            fg="#aaaaaa"
        )
        q_num_label.pack(pady=(15, 10))
        
        # Riddle text
        riddle = self.levels[self.current_level][self.current_question]
        riddle_label = tk.Label(
            riddle_frame,
            text=riddle["question"],
            font=("Arial", 17),
            bg="#0f3460",
            fg="#ffffff",
            wraplength=700,
            justify="center"
        )
        riddle_label.pack(pady=25)
        
        # "Your Answer" label centered
        answer_label = tk.Label(
            riddle_frame,
            text="Your Answer:",
            font=("Arial", 16, "bold"),
            bg="#0f3460",
            fg="#00d4ff"
        )
        answer_label.pack(pady=(30, 15))
        
        # Answer entry centered
        self.answer_entry = tk.Entry(
            riddle_frame,
            font=("Arial", 16),
            bg="#1a1a2e",
            fg="#ffffff",
            insertbackground="#ffffff",
            width=30,
            relief="flat",
            justify="center"
        )
        self.answer_entry.pack(ipady=12)
        self.answer_entry.focus()
        self.answer_entry.bind("<Return>", lambda e: self.check_answer())
        
        # Submit button
        submit_btn = tk.Button(
            riddle_frame,
            text="SUBMIT ANSWER",
            font=("Arial", 16, "bold"),
            bg="#00d4ff",
            fg="#1a1a2e",
            activebackground="#00a8cc",
            command=self.check_answer,
            cursor="hand2",
            padx=40,
            pady=12,
            relief="flat"
        )
        submit_btn.pack(pady=25)
        
        # Start the timer
        self.start_timer()
    
    def check_answer(self):
        self.stop_timer()
        
        user_answer = self.answer_entry.get().strip().lower()
        correct_answer = self.levels[self.current_level][self.current_question]["answer"].lower()
        riddle = self.levels[self.current_level][self.current_question]
        
        if user_answer == correct_answer:
            self.score += 20
            ModernMessageBox.show(
                self.root,
                "Correct!",
                "Well done! Moving to next question...",
                "success"
            )
            self.current_question += 1
            self.mistakes_on_current = 0  # Reset mistakes for next question
            
            # Reset lives to 3 for the next question
            self.lives = 3
            
            if self.current_question >= 5:
                # Level completed
                self.show_level_complete_screen()
            else:
                # Next question
                self.show_game_screen()
        else:
            # Wrong answer - lose a life
            self.lives -= 1
            self.mistakes_on_current += 1
            
            if self.lives <= 0:
                ModernMessageBox.show(
                    self.root,
                    "Game Over",
                    f"Wrong answer! No lives remaining.\n\nThe answer was: {correct_answer}",
                    "gameover"
                )
                self.show_game_over_screen()
            else:
                # Build hint message based on number of mistakes
                hint_msg = f"That's not correct! Try again!\n\nLives remaining: {self.lives}\n\n"
                
                if self.mistakes_on_current == 1:
                    # First mistake - show hint1
                    hint_msg += f"💡 Hint: {riddle['hint1']}"
                elif self.mistakes_on_current >= 2:
                    # Second mistake - show both hints
                    hint_msg += f"💡 Hint 1: {riddle['hint1']}\n💡 Hint 2: {riddle['hint2']}"
                
                ModernMessageBox.show(
                    self.root,
                    "Wrong Answer",
                    hint_msg,
                    "error"
                )
                # Stay on the same question - just refresh the screen to show updated lives
                self.show_game_screen()
    
    def show_level_complete_screen(self):
        self.clear_frame()
        
        congrats = tk.Label(
            self.main_frame,
            text=f"🎉 LEVEL {self.current_level + 1} COMPLETE! 🎉",
            font=("Arial", 36, "bold"),
            bg="#1a1a2e",
            fg="#00ff88"
        )
        congrats.pack(pady=80)
        
        score_label = tk.Label(
            self.main_frame,
            text=f"Current Score: {self.score}",
            font=("Arial", 22),
            bg="#1a1a2e",
            fg="#ffd700"
        )
        score_label.pack(pady=20)
        
        if self.current_level < 9:
            next_btn = tk.Button(
                self.main_frame,
                text=f"➡️ GO TO LEVEL {self.current_level + 2}",
                font=("Arial", 18, "bold"),
                bg="#00d4ff",
                fg="#1a1a2e",
                activebackground="#00a8cc",
                command=self.next_level,
                cursor="hand2",
                padx=40,
                pady=15,
                relief="flat"
            )
            next_btn.pack(pady=40)
        else:
            self.show_victory_screen()
    
    def next_level(self):
        self.current_level += 1
        self.current_question = 0
        self.lives = 3  # Reset lives for new level
        self.show_game_screen()
    
    def show_victory_screen(self):
        self.clear_frame()
        
        victory_label = tk.Label(
            self.main_frame,
            text="👑 MASTER RIDDLER! 👑",
            font=("Arial", 48, "bold"),
            bg="#1a1a2e",
            fg="#ffd700"
        )
        victory_label.pack(pady=60)
        
        message = tk.Label(
            self.main_frame,
            text="You've conquered all 10 levels!",
            font=("Arial", 24),
            bg="#1a1a2e",
            fg="#ffffff"
        )
        message.pack(pady=20)
        
        final_score = tk.Label(
            self.main_frame,
            text=f"Final Score: {self.score} / 1000",
            font=("Arial", 28, "bold"),
            bg="#1a1a2e",
            fg="#00ff88"
        )
        final_score.pack(pady=30)
        
        # Performance rating
        if self.score >= 900:
            rating = "Perfect! 🌟🌟🌟"
        elif self.score >= 700:
            rating = "Excellent! 🌟🌟"
        elif self.score >= 500:
            rating = "Good Job! 🌟"
        else:
            rating = "Keep Practicing!"
        
        rating_label = tk.Label(
            self.main_frame,
            text=rating,
            font=("Arial", 20, "italic"),
            bg="#1a1a2e",
            fg="#00d4ff"
        )
        rating_label.pack(pady=10)
        
        restart_btn = tk.Button(
            self.main_frame,
            text="🔄 PLAY AGAIN",
            font=("Arial", 18, "bold"),
            bg="#00d4ff",
            fg="#1a1a2e",
            activebackground="#00a8cc",
            command=self.restart_game,
            cursor="hand2",
            padx=40,
            pady=15,
            relief="flat"
        )
        restart_btn.pack(pady=40)
    
    def show_game_over_screen(self):
        self.clear_frame()
        
        game_over = tk.Label(
            self.main_frame,
            text="💀 GAME OVER 💀",
            font=("Arial", 48, "bold"),
            bg="#1a1a2e",
            fg="#ff0000"
        )
        game_over.pack(pady=80)
        
        message = tk.Label(
            self.main_frame,
            text=f"You reached Level {self.current_level + 1}, Question {self.current_question + 1}",
            font=("Arial", 20),
            bg="#1a1a2e",
            fg="#ffffff"
        )
        message.pack(pady=20)
        
        final_score = tk.Label(
            self.main_frame,
            text=f"Final Score: {self.score}",
            font=("Arial", 24, "bold"),
            bg="#1a1a2e",
            fg="#ffd700"
        )
        final_score.pack(pady=30)
        
        restart_btn = tk.Button(
            self.main_frame,
            text="🔄 TRY AGAIN",
            font=("Arial", 18, "bold"),
            bg="#00d4ff",
            fg="#1a1a2e",
            activebackground="#00a8cc",
            command=self.restart_game,
            cursor="hand2",
            padx=40,
            pady=15,
            relief="flat"
        )
        restart_btn.pack(pady=20)
    
    def restart_game(self):
        self.stop_timer()
        self.current_level = 0
        self.current_question = 0
        self.score = 0
        self.lives = 3
        self.mistakes_on_current = 0
        self.time_left = 90
        self.show_welcome_screen()

if __name__ == "__main__":
    root = tk.Tk()
    game = RiddleDoorGame(root)
    root.mainloop()