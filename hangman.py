import tkinter as tk
import random
import pygame


WORD_LIST = ["python", "hangman", "algorithm", "datastructure", "programming"]


pygame.mixer.init()



SOUND_PATH = "C:\\Users\\hp\\Documents\\DsalabProject\\gamesound.wav"



class Node:
    def __init__(self, letter):
        self.letter = letter
        self.guessed = False
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, letter):
        new_node = Node(letter)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def reveal_word(self):
        result = []
        current = self.head
        while current:
            result.append(current.letter if current.guessed else "_")
            current = current.next
        return " ".join(result)

    def guess_letter(self, letter):
        found = False
        current = self.head
        while current:
            if current.letter == letter:
                current.guessed = True
                found = True
            current = current.next
        return found

    def all_guessed(self):
        current = self.head
        while current:
            if not current.guessed:
                return False
            current = current.next
        return True

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")
        self.root.geometry("600x400")
        self.root.config(bg="lightblue")

        self.word = LinkedList()
        self.tries_left = 6
        self.guessed_letters = set()

       
        self.menu_frame = None
        self.game_frame = None
        self.instruction_frame = None

        self.show_menu()

    def show_menu(self):
        """Display the main menu."""
        self.clear_frames()
        self.menu_frame = tk.Frame(self.root, bg="lightblue")
        self.menu_frame.pack(fill="both", expand=True)

     
        title_label = tk.Label(self.menu_frame, text="HANGMAN GAME", font=("Helvetica", 28, "bold"), bg="lightblue", fg="darkblue")
        title_label.pack(pady=20)

 
        start_button = tk.Button(self.menu_frame, text="Start Game", font=("Helvetica", 16), command=self.start_game, bg="green", fg="white", width=15)
        start_button.pack(pady=10)


        instruction_button = tk.Button(self.menu_frame, text="Instructions", font=("Helvetica", 16), command=self.show_instructions, bg="orange", fg="white", width=15)
        instruction_button.pack(pady=10)


        exit_button = tk.Button(self.menu_frame, text="Exit", font=("Helvetica", 16), command=self.root.quit, bg="red", fg="white", width=15)
        exit_button.pack(pady=10)

    def show_instructions(self):
        """Display the instructions screen."""
        self.clear_frames()
        self.instruction_frame = tk.Frame(self.root, bg="lightblue")
        self.instruction_frame.pack(fill="both", expand=True)

       
        title_label = tk.Label(self.instruction_frame, text="How to Play", font=("Helvetica", 24, "bold"), bg="lightblue", fg="darkblue")
        title_label.pack(pady=20)

     
        instructions = (
            "1. Guess the letters of the word, one at a time.\n"
            "2. Each incorrect guess decreases your tries.\n"
            "3. The game ends when you guess the word or run out of tries.\n"
            "4. Press 'Start Game' to play!"
        )
        instructions_label = tk.Label(self.instruction_frame, text=instructions, font=("Helvetica", 16), bg="lightblue", justify="left", wraplength=500)
        instructions_label.pack(pady=20)

        # Back Button
        back_button = tk.Button(self.instruction_frame, text="Back to Menu", font=("Helvetica", 16), command=self.show_menu, bg="darkblue", fg="white", width=15)
        back_button.pack(pady=10)

    def start_game(self):
        """Start the game screen."""
        self.clear_frames()
        self.game_frame = tk.Frame(self.root, bg="lightblue")
        self.game_frame.pack(fill="both", expand=True)

        
        self.word_label = tk.Label(self.game_frame, text="", font=("Helvetica", 20), pady=10, bg="lightblue")
        self.word_label.pack()

   
        self.hangman_label = tk.Label(self.game_frame, text=self.get_hangman_stage(), font=("Courier", 15), bg="lightblue", justify="left")
        self.hangman_label.pack()

      
        self.input_frame = tk.Frame(self.game_frame, bg="lightblue")
        self.input_frame.pack(pady=10)

        self.guess_entry = tk.Entry(self.input_frame, font=("Helvetica", 16), width=5)
        self.guess_entry.grid(row=0, column=0, padx=5)

        self.submit_button = tk.Button(self.input_frame, text="Submit Guess", command=self.make_guess, font=("Helvetica", 14))
        self.submit_button.grid(row=0, column=1, padx=5)

        
        self.feedback_label = tk.Label(self.game_frame, text="", font=("Helvetica", 14), fg="red", pady=10, bg="lightblue")
        self.feedback_label.pack()

       
        self.restart_button = tk.Button(self.game_frame, text="Restart Game", command=self.start_game, font=("Helvetica", 14))
        self.restart_button.pack(pady=10)

        
        back_button = tk.Button(self.game_frame, text="Back to Menu", command=self.show_menu, font=("Helvetica", 14), bg="darkblue", fg="white", width=15)
        back_button.pack(pady=10)

       
        self.initialize_game()

        
        self.play_music()

    def initialize_game(self):
        """Set up the initial game state."""
        random_word = random.choice(WORD_LIST)
        self.word = LinkedList()
        for letter in random_word:
            self.word.append(letter)
        self.tries_left = 6
        self.guessed_letters = set()
        self.feedback_label.config(text="")
        self.update_display()

    def make_guess(self):
        guess = self.guess_entry.get().lower()
        self.guess_entry.delete(0, tk.END)

        if not guess.isalpha() or len(guess) != 1:
            self.feedback_label.config(text="Please enter a single letter.")
            return

        if guess in self.guessed_letters:
            self.feedback_label.config(text=f"You already guessed '{guess}'.")
        else:
            self.guessed_letters.add(guess)
            if self.word.guess_letter(guess):
                self.feedback_label.config(text=f"Good guess! '{guess}' is in the word.", fg="green")
                if self.word.all_guessed():
                    self.feedback_label.config(text="Congratulations! You guessed the word!", fg="blue")
                    self.end_game()
            else:
                self.tries_left -= 1
                self.feedback_label.config(text=f"Wrong guess! '{guess}' is not in the word.", fg="red")
                if self.tries_left == 0:
                    self.feedback_label.config(text="Game over! Better luck next time.", fg="red")
                    self.end_game()

        self.update_display()

    def update_display(self):
        """Update the word and hangman display."""
        self.hangman_label.config(text=self.get_hangman_stage())
        self.word_label.config(text=self.word.reveal_word())

    def get_hangman_stage(self):
        stages = [
            """
               ----- 
               |   | 
               O   | 
              /|\\  | 
              / \\  | 
                   | 
            =========
            """,
            """
               ----- 
               |   | 
               O   | 
              /|\\  | 
              /    | 
                   | 
            =========
            """,
            """
               ----- 
               |   | 
               O   | 
              /|\\  | 
                   | 
                   | 
            =========
            """,
            """
               ----- 
               |   | 
               O   | 
              /|   | 
                   | 
                   | 
            =========
            """,
            """
               ----- 
               |   | 
               O   | 
               |   | 
                   | 
                   | 
            =========
            """,
            """
               ----- 
               |   | 
               O   | 
                   | 
                   | 
                   | 
            =========
            """,
            """
               ----- 
               |   | 
                   | 
                   | 
                   | 
                   | 
            =========
            """,
        ]
        return stages[6 - self.tries_left]

    def play_music(self):
        """Play the background music"""
        pygame.mixer.music.load(SOUND_PATH)
        pygame.mixer.music.play(-1, 0.0) 

    def end_game(self):
        self.guess_entry.config(state="disabled")
        self.submit_button.config(state="disabled")

    def clear_frames(self):
        """Remove all frames from the window."""
        for widget in self.root.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanGame(root)
    root.mainloop()
