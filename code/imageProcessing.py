from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import time, calendar
from skimage.draw import line_aa, line
from skimage.util import view_as_windows as vaw
import utils as ut


def loadMask(fileName, size):
	mask = Image.open(fileName)
	return 1 - imageToData(mask, size)


def imageToData(image, dataSize):
	image = image.convert(mode='L')
	width, height = image.size
	size = min(width, height)
	image = image.crop((width//2 - size//2, height//2 - size//2, width//2 + size//2, height//2 + size//2)) ##crops the center portion of an image
	
	image.thumbnail((dataSize, dataSize))
	image = mask_circle(image)
	data = np.array(image)
	data = data/255.0
	return data

def preprocessImage(image, gamma=None, dimming=1):
	if gamma != None:
		image = 1/(1+np.exp(-gamma*(image-0.5)))
	return dimming*image


def saveDataToImage(data, type_='', custom="", maxSize=10000, fileName=None):
	fileName = ut.TIMESTAMP if fileName is None else fileName
	im = Image.fromarray(np.uint8(255*data))
	im = im.convert("L")
	if (len(data) > maxSize):
		im.thumbnail((maxSize, maxSize))
	type_ = type_ if type_ == '' else '.' + type_
	im.save(fileName + custom + type_)


def showImageFromData(data):
	im = Image.fromarray(np.uint8(255*data))
	im = im.convert("L")
	im.show()


def createOutlinePoints(size, num):
	points = []
	angle = 2*np.pi/num
	r = size/2
	for i in range(num):
		x, y =  size/2 + r*np.cos(i*angle) , size/2 - r*np.sin(i*angle)
		points.append(np.uint16((min(x,size-1),min(y,size-1))))
	return points


def makeLine_aa(a, b, points, data):
	#makes anti-alised line
	x, y, val = line_aa(points[a][0], points[a][1], points[b][0], points[b][1]) 
	newData = np.vectorize(lambda x, y : min(x,y))(1.0 - val, data[x, y])
	return x, y, newData


def makeLine(a, b, points, data):
	x, y = line(points[a][0], points[a][1], points[b][0], points[b][1]) 
	newData = np.zeros(data[x,y].shape)
	return x, y, newData


def mask_circle(pil_img):
	#sets the pixels outsice of the pins to white
	background = Image.new(pil_img.mode, pil_img.size, 255)
	mask = Image.new("L", pil_img.size, 0)
	draw = ImageDraw.Draw(mask)
	draw.ellipse((0, 0, pil_img.size[0] - 0, pil_img.size[1] - 0), fill=255)

	return Image.composite(pil_img, background, mask)


def downsample(data, kernelSize):
	#applies box filter to an image
	shape = (kernelSize, kernelSize)
	mask = np.full(shape, 1/kernelSize**2)
	return np.tensordot(vaw(data, shape, kernelSize), mask, axes=((2,3),(0,1)))


def renderChromosome(chromosome, samplingFunction, sampleRate, imageSize, fileName=ut.TIMESTAMP):
	data = samplingFunction(chromosome.makeImage(imageSize*sampleRate), sampleRate)
	saveDataToImage(data, 'jpg', fileName=fileName)




