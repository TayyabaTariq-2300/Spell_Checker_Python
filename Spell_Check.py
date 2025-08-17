from spellchecker import SpellChecker


class SpellCheckerApp:
    def __init__(self):
        self.spell = SpellChecker()

    def correct_text(self,text):
        words = text.split()
        corrected_words = []

        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                print(f"\n Correcting {word} to {corrected_word}")
                corrected_words.append(corrected_word)
            else:
                corrected_words.append(word)

        return " ".join(corrected_words)


    def run(self):
        print("\n ==================Spell Checker App====================")
        while True:
            text = input("\n Enter text/type exit to quit: ")
            if text.lower() == 'exit':
                break

            corrected_text = self.correct_text(text)
            print(f"\n Corrected Text: {corrected_text}")


#running main program,if the file is run directly, python sets name = main.. so this condition is true.if file is imported from another file, then condition is false.
if __name__ == "__main__":
    SpellCheckerApp().run()

