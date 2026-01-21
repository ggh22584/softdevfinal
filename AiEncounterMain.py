from ai_controller import EncounterController
import os
class ai_main:
    def main():
        #os.system("ollama serve")
        controller = EncounterController()
        controller.run()

    if __name__ == "__main__":
        main()
