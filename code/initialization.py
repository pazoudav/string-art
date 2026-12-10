import numpy as np
from mutation import RandomNbitsFlip
from chromosome import Chromosome

class PopulationCreation():
	def __init__(self, problem):
		self.problem = problem


	def run(self):
		raise Exception("no creation function")

	def updateProblem(self, problem):
		self.problem = problem


class RandomChromosome(PopulationCreation):
	def __init__(self, problem, perc):
		self.problem = problem
		self.perc = perc
	
	def run(self):
		ch = Chromosome(self.problem.size)
		ch = RandomNbitsFlip(self.perc).run(ch)
		return ch

class RandomBinString(PopulationCreation):
	def run(self):
		chromosome = np.random.randint(0, high=2, size=self.problem.size)
		return chromosome



class Initialization():
	def __init__(self, populationSize, creatorFunction):
		self.populationSize = populationSize
		self.creatorFunction = creatorFunction

	def run(self):
		return np.array([self.creatorFunction.run() for x in range(self.populationSize)])

	def updateProblem(self, problem):
		self.creatorFunction.updateProblem(problem)