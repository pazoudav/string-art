import numpy as np
import time, calendar, datetime


TIMESTAMP = str(calendar.timegm(time.gmtime()))

PIN_NUMBER = 256
INF = np.uint64(np.uint64(0) - 1)


def stepper():
	START += 1
	return START


def getTimestamp():
	return str(calendar.timegm(time.gmtime()))


def saveAsText(data, fileName=None, tag=""):
	fileName = TIMESTAMP if fileName == None else fileName
	with open(SAVE_PATH + fileName + tag + '.txt', 'w') as f:
		f.write(str(data) + '\n')

def updateTime():
	global TIMESTAMP
	TIMESTAMP = str(calendar.timegm(time.gmtime()))


def loadText(fileName):
	with open(SAVE_PATH + fileName + '.txt', 'r') as f:
		lines = f.readlines()
	return lines





