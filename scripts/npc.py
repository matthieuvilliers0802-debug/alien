from scripts.player import Player
class Npc(Player):
    def get_interaction_area(num):
        interhit=num.get_hit_player().inflate(200,0)
        return interhit

    