from PIL import Image
from imageProcessing import *
from copy import deepcopy


PROJECT_PATH = "C:/Users/pazou/Documents/CVUT/projekt/"
IMAGE_PATH = PROJECT_PATH + "images/"

class Problem():
	def __init__(self, fileName, dataSize, pointNum, dimming=1.0, gamma=None):
		self.name = fileName
		self.dataSize = dataSize
		self.pointNum = pointNum
		self.size = pointNum
		self.points = createOutlinePoints(dataSize, pointNum)
		self.image = Image.open(fileName)
		self.data = preprocessImage(imageToData(self.image, dataSize), gamma=gamma, dimming=dimming)
		self.solution = self.data


	def getDataCopy(self):
		return deepcopy(self.data)
