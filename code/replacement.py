import numpy as np

class Replacement():
	def run(self):
		raise NotImplementedError("replacement not implemented")


class GeneralReplacement(Replacement):
	def run(self, oldPopulation, oldFitness, newPopulation, newFintess):
		return self.newPopulation


class RandomReplacement(Replacement):
	def run(self, oldPopulation, oldFitness, newPopulation, newFintess):
		population = np.append(oldPopulation, newPopulation,axis=0)
		randomIdx = np.random.choice(np.arange(len(population)), len(oldPopulation), replace=False)
		return population[randomIdx]


class TruncationReplacement(Replacement):
	def run(self, oldPopulation, oldFitness, newPopulation, newFintess):
		population = np.append(oldPopulation, newPopulation,axis=0)
		fitness = np.append(oldFitness, newFintess)
		idx = np.argsort(fitness)
		population = population[idx]
		return population[:len(oldFitness)]
		

