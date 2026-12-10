import numpy as np
from chromosome import Chromosome
from copy import deepcopy

class Mutation():
	def run(self, chromosome):
		return chromosome

class BitNmutation(Mutation):
	def run(self, chromosome, n):
		new = deepcopy(chromosome)
		new.data[n] = 1 - new.data[n]
		return new


class OneBitFlip(Mutation):
	def __init__(self, position):
		self.position = position

	def changePosition(self, newPosition):
		self.position = newPosition

	def run(self, chromosome):
		newChromosome = deepcopy(chromosome)
		newChromosome.data[self.position] = 1 - newChromosome.data[self.position]
		return newChromosome


class RandomBitFlip(Mutation):
	def run(self, chromosome):
		idx = np.random.randint(0, len(chromosome.data))
		newChromosome = deepcopy(chromosome)
		newChromosome.data[idx] = 1 - newChromosome.data[idx]
		return newChromosome


class RandomNbitsFlip(Mutation):
	def __init__(self, flipRatio):
		self.flipRatio = flipRatio

	def run(self, chromosome):
		idxs = np.random.choice(np.arange(chromosome.size), int(chromosome.size*self.flipRatio), replace=False)
		newChromosome = deepcopy(chromosome)
		newChromosome.data[idxs] = 1 - newChromosome.data[idxs]
		return newChromosome

class RandomBinaryNbitsFlip(Mutation):
	def __init__(self, flipRatio):
		self.flipRatio = flipRatio

	def run(self, chromosome):
		idxs = np.random.choice(np.arange(len(chromosome.data)), int(len(chromosome.data)*self.flipRatio), replace=False)
		newChromosome = deepcopy(chromosome)
		newChromosome[idxs] = 1 - newChromosome[idxs]
		return newChromosome


class AnnealedRandomNbitsFlip(RandomNbitsFlip):
	def __init__(self, tempertureFunction):
		self.tempertureFunction = tempertureFunction
		self.time = 1

	def run(self, chromosome):
		choiceSizeT =  int(len(chromosome.data)*self.tempertureFunction(self.time))
		choiceSize = choiceSizeT if choiceSizeT >= 1 else 1
		print("choiceSize:",choiceSize)
		idxs = np.random.choice(np.arange(len(chromosome.data)), choiceSize, replace=False)
		newChromosome = deepcopy(chromosome)
		newChromosome.data[idxs] = 1 - newChromosome.data[idxs]
		self.time += 1
		return newChromosome