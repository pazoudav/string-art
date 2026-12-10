import numpy as np


class Selection():
	def __init__(self, fractionOfParents, fitnessValues, params=None):
		self.fractionOfParents = fractionOfParents
		self.params = params

	def run(self):
		raise Exception("selection function not implemented")


class TournamentSelection(Selection):
	"""
		vytvori fractionOfParents*velikost populace rodicu
		velikost turnaje bude fractionOfSize*velikost populace
	"""
	def __init__(self, fractionOfParents, fractionOfSize, params=None):
		Selection.__init__(self, fractionOfParents, params)
		self.fractionOfSize = fractionOfSize

	def run(self, fitnessValues):
		parents = []
		ranking = np.argsort(fitnessValues)
		populationSize = len(fitnessValues)
		for i in range(int(self.fractionOfParents*populationSize)):
			tournament = np.random.choice(ranking, int(self.fractionOfSize*populationSize))
			parents.append( tournament[np.argmin(fitnessValues[tournament])])

		return parents




