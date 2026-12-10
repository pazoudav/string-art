from imageProcessing import *
import numpy as np
from skimage.draw import line_aa, line
import skimage.metrics as sm
from chromosome import Chromosome
from utils import *



class AdditiveGreedyRandomized():
	def __init__(self, fitnessFunctions, mutation, terminalCondition, evalFunction, choiceRatio):
		self.terminalCondition = terminalCondition
		self.choiceRatio = choiceRatio
		self.fitnessFunctions = fitnessFunctions
		self.mutation = mutation
		self.evalFunction = evalFunction

	def run(self, problem, input_=None, print_=True, continues=False):
		chromosome = Chromosome(problem.size) if input_ == None else input_
		choiceFunction = randomContineusIdxs if continues else randomIdxs
		solution = 1 - problem.getDataCopy()
		lineFitness = 0
		value = np.inf
		prev = 0
		print('iterations/number of strings | fitness')
		for k in range(self.terminalCondition):
			if k%100 == 0:
				img, newValue = self.evalFunction.run(chromosome, downscaled=True)
				print(f"---{k}--- | {newValue}")
				saveDataToImage(img, type_='jpg')
				chromosome.save()
				if newValue > value:
					break
				value = newValue
			bestIdx, prev = self.findBestLine(chromosome, solution, problem.points, choiceFunction, prev)
			if bestIdx == None:
				break
			lineFitness = self.updateSolution(chromosome, bestIdx, solution, problem.points)
		return chromosome


	def findBestLine(self, chromosome, solution, points, choiceFunction, prev):
		bestIdx = None
		while bestIdx is None:
			idxs = choiceFunction(chromosome, self.choiceRatio, prev)
			solutionValue = 0
			for i in idxs:
				if chromosome.isEdge(i):
					continue
				chromosome.switch(i)
				tempValue = self.fitnessFunctions.fasterRun(chromosome, i, solution, points)
				if tempValue <= solutionValue:
					bestIdx = i
					solutionValue = tempValue
				chromosome.switch(i)
		x, y = chromosome.find(bestIdx)
		prev = x if y == prev else y

		return bestIdx, prev


	def updateSolution(self, chromosome, bestIdx, solution, points):
		chromosome.switch(bestIdx)
		lineFitness = self.fitnessFunctions.fasterRun(chromosome, bestIdx, solution, points)
		a,b = chromosome.find(bestIdx)
		x,y,data  = makeLine(a, b, points, solution)
		solution[x,y] = data
		return lineFitness


def randomIdxs(chromosome, choiceRatio, *args):
	return np.random.choice(np.arange(chromosome.size), int(chromosome.size*choiceRatio), replace=False)


def randomContineusIdxs(chromosome, choiceRatio, prev):
	neighborIdx = [chromosome.find(i, prev) for i in np.arange(chromosome.length) if i != prev]
	return np.random.choice(neighborIdx, int(len(neighborIdx) * choiceRatio), replace=False)