#from AiEncounter import ai_encounter

class Ai_encounter_view:
    def get_total_cr(self):
        return int(input("Enter maximum CR: "))

    def get_max_monsters(self):
        return int(input("Enter maximum number of monsters: "))

    def display_encounter(self, encounter):
        if not encounter:
            print(" No encounter could be generated.")
            return
        elif encounter == "Fail":
            print(" No encounter could be generated.")
        else:
            print(encounter)

    #print("\nFetching monsters and generating encounter...")
   # encounter = generator.generate_encounter(get_total_cr, get_max_monsters)