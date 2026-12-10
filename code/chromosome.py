import numpy as np
from skimage.draw import line_aa, line
#import skimage.metrics as sm
from scipy.signal import convolve2d
from PIL import Image
import utils as ut
from imageProcessing import *
import networkx as nx


class Chromosome():
	def __init__(self, length):
		self.length = length
		self.data = np.full((length*(length-1))//2, False)
		self.lookupTable = np.zeros(length, dtype=int)
		for i in range(1,length):
			self.lookupTable[i] = self.lookupTable[i-1]+length-i
		self.size = len(self.data)
		self.fitness = np.inf

	def find(self, *args):
		if len(args) == 2:
			a, b = min(args[0],args[1]), max(args[0],args[1])
			return self.lookupTable[a] + b - a - 1
		elif len(args) == 1:
			i = args[0]
			a = np.argmin(self.lookupTable <= i) - 1 #prvni vyskyt False - 1
			return (a, a + i - self.lookupTable[a] + 1 )  

	def add(self, i,j):
		self.data[self.find(i,j)] = True

	def subtract(self, i, j):
		self.data[self.find(i,j)] = False

	def isEdge(self, *args):
		if len(args) == 2:
			return self.data[self.find(args[0],args[1])]
		elif len(args) == 1:
			return self.data[args[0]]

	def switch(self, idx):
		self.data[idx] = 1- self.data[idx]


	def makeImage(self, imageSize, bigPoints=None):
		bigPoints = createOutlinePoints(imageSize, self.length) if bigPoints is None else bigPoints
		bigImage = np.full((imageSize, imageSize), 1.)
		for i, edge in enumerate(self.data):
			if not edge:
				continue
			a, b = self.find(i)
			x,y,val = makeLine(a, b, bigPoints, bigImage)
			bigImage[x, y] = val

		return bigImage


	def saveImage(self, imageSize, extra=""):
		saveDataToImage(self.makeImage(imageSize), "bmp", extra)


	def __str__(self):
		return f"size({self.length}) {self.data}"


	def save(self, fileName=None):
		data = ['1' if gene else '0' for gene in self.data]
		data = ''.join(data)
		fileName = ut.TIMESTAMP + '.ch' if fileName == None else fileName
		with open(fileName, 'w') as f:
			f.write(str(data[:self.size]) + '\n')


	def stringPath(self):
		G = nx.Graph()
		for idx in range(self.size):
			if self.isEdge(idx):
				a,b = self.find(idx)
				G.add_edge(a, b)
		components = list(nx.connected_components(G))
		for idx in range(len(components) - 1):
			comp1, comp2 = list(components[idx]), list(components[idx+1])
			G.add_edge(comp1[0], comp2[0])
		G = nx.eulerize(G)
		path = np.array(list(nx.eulerian_circuit(G)))
		return list(path[:,0])


def loadChoromosome(fileName):
	print(fileName)
	with open(fileName, 'r') as f:
		lines = f.readlines()
	final = lines[-1]
	size = len(final)
	D = 1 + 8*size
	length = int((1 + D**0.5)/2)
	chromosome = Chromosome(length)
	data = [char == '1' for char in final]
	chromosome.data = np.array(data)[:chromosome.size]

	return chromosome




