from imageProcessing import *
import numpy as np
from skimage.draw import line_aa, line
import skimage.metrics as sm
from skimage.util import view_as_windows as vaw
from PIL import Image
from time import sleep
from copy import deepcopy
import utils as ut
from chromosome import loadChoromosome



def comparareNorm(x,y):
	return np.sum(np.abs(x-y))


class ObjectiveFuncion():
	def run(input):
		raise Exception("No evaluation funcion")



class KernelAbsDiff(ObjectiveFuncion):
	
	def __init__(self, imageData, kernelSize, weights=None):
		self.image = imageData	
		self.upscaleSize = len(imageData)*kernelSize
		self.imageSize = len(self.image)
		self.kernelSize = kernelSize
		self.shape = (self.kernelSize, self.kernelSize)
		self.mask = np.full(self.shape, 1/kernelSize**2)
		self.backtrackData = None
		self.upscaledPoints = createOutlinePoints(self.upscaleSize, ut.PIN_NUMBER)
		self.weights = weights if weights is not None else np.ones(self.image.shape)


	def run(self, chromosome, downscaled=False):
		upsampledImage = chromosome.makeImage(self.upscaleSize, self.upscaledPoints)
		downsampledImage = downsample(upsampledImage, self.kernelSize)
		if downscaled:
			return downsampledImage, comparareNorm(self.weights*downsampledImage , self.weights*self.image)
		else: 
			return upsampledImage, comparareNorm(self.weights*downsampledImage , self.weights*self.image)


	def fasterRun(self, chromosome, i, solution, points):
		
		if not chromosome.data[i]:
			return self.run(chromosome)[1]
		else:
			a, b = chromosome.find(i)
			x, y, newValue = makeLine(a, b, self.upscaledPoints, solution)
			backtrackData = deepcopy(solution[x,y])
			solution[x,y] = newValue
			downsampledImage = downsample(solution, self.kernelSize)
			solution[x,y] = backtrackData
			return comparareNorm(self.weights*downsampledImage , self.weights*self.image)
		

	def backtrack(self, data):
		x, y, oldValues = self.backtrackData
		data[x,y] = oldValues


	def updateProblem(self, problem):
		self.image = 1 - problem.getDataCopy()
		self.imageSize = len(self.image)
		self.points = problem.points
		self.upscaledPoints = self.points*8



class LineDarkness(ObjectiveFuncion):
	
	def __init__(self, imageData):
		self.image = 1 - imageData

	def run(self, chromosome):
		img = chromosome.makeImage(len(self.image))
		return img

	def updateProblem(self, problem):
		self.image = problem.getDataCopy()


	def fasterRun(self, chromosome, i, solution, points):
		a, b = chromosome.find(i)
		return -self.lineWeight(a, b , points, solution)


	def lineWeight(self, a, b , points, data):
		a1, a2, b1, b2 = points[a][0], points[a][1], points[b][0], points[b][1]
		x,y,val = line_aa(a1, a2, b1, b2)
		return np.sum(data[x,y])/np.linalg.norm([max(a1, b1)- min(a1, b1), max(a2, b2)-min(a2, b2)])

