from tactics import tactics,tactics_weight
from objectives import objectives,objectives_weight
from formations import formations,formation_weight

class Advisor:

    def __init__(self):
        self.tact_keys = []
        self.tact_values = None
        self.objec_keys = None
        self.chosen_tact = None
        self.ambition = None
        self.stars = []
        self.final_score = 0

    def get_tactics(self):
        self.tact_keys = list(tactics.keys())
        self.tact_values = list(tactics.values())
        return [
            (self.tact_keys[i], self.tact_values[i]["description"])
            for i in range(len(tactics))
        ]


    def get_objectives(self):
        self.objec_keys = list(objectives.keys())
        objective_list = [self.objec_keys[i] for i in range(len(objectives))]
        return objective_list



    def suggestion(self,chosen_tact,ambition,stars):
        tactical_dict = {}
        final_scores = {}
        for tactic in tactics_weight:
            tactical_fit = 0
            weights = list(tactics_weight[tactic].values())
            for star, weight in zip(stars,weights):
                tactical_fit += star * weight
            tactical_dict[tactic] = tactical_fit
            objective_fit = objectives_weight[ambition][tactic]

            final_score = tactical_fit + objective_fit
            final_scores[tactic] = final_score

        best_tactic = sorted(final_scores.items(), key=lambda item: item[1], reverse=True)

        if best_tactic[0][1] == best_tactic[1][1]:
            if best_tactic[0][0] == chosen_tact or best_tactic[1][0] == chosen_tact:
                final_scores[chosen_tact] += 1
                best_tactic = sorted(
                    final_scores.items(),
                    key=lambda item: item[1],
                    reverse=True
            )
            return f"You should use: {best_tactic[0][0]}"

        return f"You should use: {best_tactic[0][0]}"

    def has_position(self,formation, player_position):
        if not player_position:
            return False
        player_position = player_position.lower()
        for position in formations[formation]["positions"]:
            if position.startswith(player_position):
                return True
        return False

    def formation_suggestion(self,best_position,stars):
        formation_dict = {}
        for formation in formation_weight:
            form = 0
            if self.has_position(formation,best_position):
                form += 5
            weights = list(formation_weight[formation].values())
            for star, weight in zip(stars, weights):
                form += star * weight
            formation_dict[formation] = form
            print(formation_dict)
        best_formation = sorted(formation_dict.items(), key=lambda item: item[1], reverse=True)

        return best_formation[0][0]


