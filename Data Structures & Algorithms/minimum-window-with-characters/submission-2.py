class Solution:
    def minWindow(self, s: str, t: str) -> str:

        besoins = {x:t.count(x) for x in t}
        objectif = len(besoins)
        fenetre = {}

        debut = 0
        fin = 0
        valides = 0

        best_len = float("inf")
        best_debut = 0
        best_fin = 0

        for fin, c in enumerate(s):
            if c in fenetre:
                fenetre[c] += 1
            else:
                fenetre[c] = 1
            
            if c in besoins:
                if besoins[c] == fenetre[c]:
                    valides += 1
                    if valides == objectif:
                        while debut <= fin and valides == objectif:
                            if valides == objectif:
                                    if fin - debut + 1 < best_len:
                                        best_len = fin - debut + 1
                                        best_debut = debut
                                        best_fin = fin
                                        
                            sortant = s[debut]
                            fenetre[sortant] -= 1
                            debut += 1
                            if sortant in besoins and fenetre[sortant] < besoins[sortant]:
                                valides -= 1
                                
        if best_len == float("inf"):
            return ""
        return s[best_debut:best_fin+1]
        

        

                        




        