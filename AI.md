VECTOR2


import csv

def save_generation(generation, mouses):
    with open("simulation_data.csv", "a", newline="") as file:
        writer = csv.writer(file)

        for i, mouse in enumerate(mouses):
            writer.writerow([
                generation,
                i,
                mouse.state["fitness"],
                mouse.state["food_eaten"],
                mouse.state["energy"],
                mouse.state["energy_used"]
            ])



def cross_mutation(self, parent1_dna, parent2_dna):

    parent1_weights, parent1_biases = parent1_dna
    parent2_weights, parent2_biases = parent2_dna

    # WEIGHTS
    for layer_index, layer in enumerate(self.weights):
        for index in range(len(layer)):

            self.weights[layer_index][index] = r.choice([
                parent1_weights[layer_index][index],
                parent2_weights[layer_index][index]
            ])

    # BIASES
    for layer_index, layer in enumerate(self.biases):
        for index in range(len(layer)):

            self.biases[layer_index][index] = r.choice([
                parent1_biases[layer_index][index],
                parent2_biases[layer_index][index]
            ])



MINE {
        def cross_mutation(self,parent1_dna,parent2_dna):
        parent1_weights = [layer.copy() for layer in parent1_dna[0]]
        parent1_biases = [layer.copy() for layer in parent1_dna[1]]

        parent2_weights = [layer.copy() for layer in parent2_dna[0]]
        parent2_biases = [layer.copy() for layer in parent2_dna[1]]

        # WEIGHTS
        for index in range(self.INC):
            self.weights[0][index] = r.choice(parent1_weights[0][index],parent2_weights[0][index])
        for column in range(self.HLGC):
            for index in range(self.HLNC):
                self.weights[column+1][index] = r.choice(parent1_weights[column+1][index],parent2_weights[column+1][index])
        for index in range(self.ONC):
            self.weights[-1][index] = r.choice(parent1_weights[-1][index],parent2_weights[-1][index])
        # BIASES
        for column in range(self.HLCC):
            for index in range(self.HLNC):
                self.biases[column][index] = r.choice(parent1_biases[column][index],parent2_biases[column][index])
        for index in range(self.ONC):
            self.biases[-1][index] = r.choice(parent1_biases[-1][index],parent2_biases[-1][index])

}


offspring