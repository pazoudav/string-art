import numpy as np
from chromosome import *
from copy import deepcopy

class Crossover():

	def prepare(self, parents):
		parents = np.array(parents)
		if len(parents)%2 != 0:
			parents = parents[:-1]
		parentLenght = len(parents[0].data)
		parents = np.split(parents, len(parents)//2)
		return parents, parentLenght

	def breed(self, p1, p2):
		...

	def run(self, parents):
		parents, parentLenght = self.prepare(parents)
		children = np.empty(1)
		for cuple in parents:
			parent1, parent2 = cuple[0], cuple[1]
			newChildren = self.breed(parent1, parent2)
			children = np.append(children, newChildren)

		return children[1:]


class UniformCrossover(Crossover):
	def __init__(self, mixRatio=0.5):
		self.mixRatio = mixRatio
		self.parentLenght = None

	def run(self, parents):
		self.parentLenght = parents[0].size
		return super().run(parents)


	def breed(self, p1, p2):

		idxs = np.random.randint(1, high=self.parentLenght, size=int(self.mixRatio*self.parentLenght))
		child1, child2 = deepcopy(p1), deepcopy(p2)
		child1.data[idxs] = p2.data[idxs] 
		child2.data[idxs] = p1.data[idxs]
		return child1, child2


class AndOrCrossover(Crossover):
	
	def run(self, parents):
		self.parentLenght = parents[0].size
		return super().run(parents)

	def breed(self, p1, p2):
		child1, child2 = deepcopy(p1), deepcopy(p1)
		child1.data = np.logical_and(p1.data, p2.data)
		child2.data = np.logical_or( p1.data, p2.data)
		print(f'andSum = {np.sum(child1.data)}, orSum = {np.sum(child2.data)}')
		return child1, child2




