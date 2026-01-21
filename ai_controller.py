from AiEncounterRunner import Ai_encounter_view
from AiEncounter import ai_encounter

class EncounterController:
    def __init__(self):
        self.model = ai_encounter()
        self.view = Ai_encounter_view()

    def run(self):
        total_cr = self.view.get_total_cr()
        max_monsters = self.view.get_max_monsters()

        print("\nFetching monsters and generating encounter...")
        #self.model.fetch_monsters(total_cr)
        whitelist = self.model.generate_whitelist(total_cr, max_monsters)
        
        if whitelist == "Fail":
            encounter = "Fail"
            #self.veiw.display_encounter(encounter)
        elif whitelist == "Skip":
            whitelist = "none"
            encounter = self.model.generate_encounter(whitelist,total_cr, max_monsters)
        else:
            encounter = self.model.generate_encounter(whitelist,total_cr, max_monsters)

        self.view.display_encounter(encounter)
