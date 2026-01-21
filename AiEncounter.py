import requests
import itertools

class ai_encounter:
   

    def generate_encounter(self, whitelist, max_cr, max_mon):
        url = "http://localhost:11434/api/generate"
        
        if max_cr == 0:
            self.max_crs = "any cr"
        else:
            self.max_crs = max_cr

        self.max_mons = max_mon
        self.whitelist = whitelist
        
        if self.whitelist == "none":
            payload = {
                "model": "llama3",
                "prompt": (f"FORGET ALL PREVIOUS MESSAGES. You are a strict encounter generator. Generate exactly {self.max_mons} monsters, no repeats, from only the monster manual, with any CR; if no valid combination exists output only: This is not a viable encounter.; if valid, output the encounter exactly once and output only Name, Type, Armor Class, Hit Points, and Challenge Rating for each monster, with no explanation, no calculations, no commentary, and no extra text before or after, all in one line seperated by commas; internally and silently verify the monster count equals {self.max_mons} before responding, and if either check fails output only the failure message."),
                #"prompt": (f"FORGET ALL PREVIOUS MESSAGES. Gererate a DnD Encounter, composed of a maximum and minimum of exactly {self.max_mons} monsters with no repeats, and a maximum and minnimum CR total of exactly {self.max_crs}, again, the total cr of the monsters should exactly total to {self.max_crs}. Make sure you exactly match the maximums, only return each monsters name, type, armor class, CR, and health. If the comination is undoable, return only the message: This is not a viable encounter. Again, if the combination is possible, ONLY RETURN THE CR, NAME, HEALTH, AC, and TYPE of each monster, with no other response, and only print the encounter once."),
                #"prompt": (f"FORGET ALL PREVIOUS MESSAGES. You are a strict encounter generator. Only use the provided whitelist {self.whitelist}. Generate exactly {self.max_mons} monsters, no repeats, from only the monster manual, each with a numeric CR, and the CR values must exactly match one combination from {self.whitelist} and sum to exactly {self.max_crs}; if no valid combination exists in {self.whitelist}, output only: This is not a viable encounter.; if valid, output the encounter exactly once and output only Name, Type, Armor Class, Hit Points, and Challenge Rating for each monster, with no explanation, no calculations, no commentary, and no extra text before or after; internally and silently verify the monster count equals {self.max_mons} and the CR total equals {self.max_crs} before responding, and if either check fails output only the failure message."),
                "stream": False
            }
        else:
            payload = {
                "model": "llama3",
                "prompt": (f"FORGET ALL PREVIOUS MESSAGES. You are a strict encounter generator. Only use the provided whitelist {self.whitelist}. Generate exactly {self.max_mons} monsters, no repeats, from only the monster manual, each with a numeric CR, and the CR values must exactly match one combination from {self.whitelist} and sum to exactly {self.max_crs}; if no valid combination exists in {self.whitelist}, output only: This is not a viable encounter.; if valid, output the encounter exactly once and output only Name, Type, Armor Class, Hit Points, and Challenge Rating for each monster, with no explanation, no calculations, no commentary, and no extra text before or after, all in one line seperated by commmas; internally and silently verify the monster count equals {self.max_mons} and the CR total equals {self.max_crs} before responding, and if either check fails output only the failure message."),
                #"prompt": (f"FORGET ALL PREVIOUS MESSAGES. Gererate a DnD Encounter, composed of a maximum and minimum of exactly {self.max_mons} monsters with no repeats, and a maximum and minnimum CR total of exactly {self.max_crs}, again, the total cr of the monsters should exactly total to {self.max_crs}. Make sure you exactly match the maximums, only return each monsters name, type, armor class, CR, and health. If the comination is undoable, return only the message: This is not a viable encounter. Again, if the combination is possible, ONLY RETURN THE CR, NAME, HEALTH, AC, and TYPE of each monster, with no other response, and only print the encounter once."),
                #"prompt": (f"FORGET ALL PREVIOUS MESSAGES. You are a strict encounter generator. Generate exactly {self.max_mons} monsters, no repeats, from only the monster manual, with any CR; if no valid combination exists output only: This is not a viable encounter.; if valid, output the encounter exactly once and output only Name, Type, Armor Class, Hit Points, and Challenge Rating for each monster, with no explanation, no calculations, no commentary, and no extra text before or after; internally and silently verify the monster count equals {self.max_mons} before responding, and if either check fails output only the failure message."),
                "stream": False
            }     

        response = requests.post(url, json=payload)
        response.raise_for_status()

        return(response.json()["response"])
    
    def generate_whitelist(self, max_mons, max_crs):
        if max_crs == 0:
            self.max_crs = int(max_crs)
        else:
            self.max_crs = float(max_crs)
        
        
        self.combos = set()
        self.max_mons = max_mons
        CR_VALUES = [
            1/8, 1/4, 1/2, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30
        ]

        if self.max_crs == 0.0 or self.max_crs == 0:
            return "Skip"
        elif (self.max_mons * 29 > self.max_crs):
            for combo in itertools.combinations_with_replacement(CR_VALUES, self.max_mons):
                if abs(sum(combo) - self.max_crs) < 1e-9:
                    self.combos.add(tuple(sorted(combo, reverse=True)))
            
            #return sorted(self.combos, reverse=True)
        else:
            return "Fail"


        return sorted(self.combos, reverse=True)

