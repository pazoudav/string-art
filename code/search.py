import numpy as np
import time
from copy import deepcopy
from imageProcessing import saveDataToImage
from chromosome import Chromosome
import utils as ut

def GRASP(problem, construstiveHeuristic, localSearch, input_=None,  continues=True):
	chromosome = construstiveHeuristic.run(problem, input_=input_, continues=continues)
	return localSearch.run(problem, input_=chromosome)


class LocalRandomized():
	def __init__(self, fitnessFunction, mutation, terminalCondition, initFunction, choiceRatio, changeLimit=100):
		self.terminalCondition = terminalCondition
		self.choiceRatio = choiceRatio
		self.fitnessFunction = fitnessFunction
		self.mutation = mutation
		self.initFunction = initFunction
		self.addition = True
		self.changeLimit = changeLimit

	def run(self, problem, input_=None, print_=True, continues=True):
		chromosome = Chromosome(problem.size) if input_ == None else input_
		solution, solutionValue = self.fitnessFunction.run(chromosome)
		changed = self.changeLimit
		print('iteration | fitness | number of strings used')
		for k in range(self.terminalCondition):
			if k%100 == 0:
				#saves intermediet result
				print(f"---{k}--- | {solutionValue:.4f} | {np.sum(chromosome.data)}") 
				saveDataToImage(solution, type_='jpg')
				chromosome.save()
			bestIdx = self.findBestLine(chromosome, solution, solutionValue, problem.points)
			if bestIdx == None:
				self.addition = not self.addition
				changed -= 1
			else:	
				changed = self.changeLimit
				chromosome.switch(bestIdx)
				solution, solutionValue = self.fitnessFunction.run(chromosome)
			if changed == 0:
				break
		
		return chromosome


	def findBestLine(self, chromosome, solution, solutionValue, points):
		idxs = np.random.choice(np.arange(chromosome.size), int(chromosome.size*self.choiceRatio), replace=False)
		bestIdx = None
		for i in idxs:
			chromosome.switch(i)
			tempValue = self.fitnessFunction.fasterRun(chromosome, i, solution, points)
			if tempValue < solutionValue:
				bestIdx = i
				chromosome.switch(i)
				break
			chromosome.switch(i)
		return bestIdx


class EvolutionarySearch():
	def __init__(self, fitnessFunction, initFunction, selection, crossover, 
				 mutation, probOfMutation, replacement, maxCycles):
		self.fitnessFunction= fitnessFunction
		self.mutation = mutation
		self.maxCycles = maxCycles
		self.statistic = statistic
		self.initFunction = initFunction
		self.selection = selection
		self.crossover = crossover
		self.probOfMutation = probOfMutation
		self.replacement = replacement

	
	def run(self, population=None):
		if population is None:
			population = self.initFunction.run()
		populationFitness = np.array([self.fitnessFunction.run(x)[1] for x in population],dtype=object)
		solution, solutionValue = population[0], None
		addition = True
		for i in range(1,self.maxCycles+1):
			print(f"{i}: {solutionValue} {np.sum(solution.data)}")
			if i%20 == 0:		
				solution.save(tag=f'_{self.fitnessFunction.imageSize}-{self.fitnessFunction.kernelSize}')
				saveDataToImage(self.fitnessFunction.run(solution, downscaled=True)[0], "jpg", custom=f'_{self.fitnessFunction.imageSize}-{self.fitnessFunction.kernelSize}-e')
			parentIdx = self.selection.run(populationFitness)
			parents = population[parentIdx]
			children = self.crossover.run(parents)
			children = [self.mutation.run(x) if np.random.rand() < self.probOfMutation else x for x in children]
			childrenFitness = np.array([self.fitnessFunction.run(x)[1] for x in children],dtype=object)
			population = self.replacement.run(population, populationFitness, children, childrenFitness)
			populationFitness = np.array([self.fitnessFunction.run(x)[1] for x in population],dtype=object)
			solution, solutionValue = population[np.argmin(populationFitness)], np.min(populationFitness)
			
		return bestCreature[0]
