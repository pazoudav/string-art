import numpy as np
from PIL import Image
from imageProcessing import *
import constructiveHeuristic
from chromosome import *
from objectiveFunction import KernelAbsDiff, LineDarkness
from problem import Problem
from search import LocalRandomized, GRASP, EvolutionarySearch
from mutation import RandomNbitsFlip, AnnealedRandomNbitsFlip, OneBitFlip, BitNmutation
from initialization import RandomChromosome, Initialization
from crossover import UniformCrossover, AndOrCrossover
from replacement import TruncationReplacement
from selection import TournamentSelection
import utils as ut
import argparse


if __name__ == '__main__':
	parser = argparse.ArgumentParser(formatter_class=argparse.RawTextHelpFormatter)
	parser.add_argument('algorithm', help=	'local 	| local search\n'+
											'const 	| constructive heuristic\n'+
											'grasp	| Greedy randomized adaptive search procedure, local search initialized by constructive heuristic')
	parser.add_argument('input', help=		'path to an image file')
	parser.add_argument('output', help=		'name and forma of the outputed file (e.g. picture.jpg), saved in /project/stringart/\n'+
											'	supports formats supported by pillow (jpg, png, bmp...)')	
	parser.add_argument('render_parametrs', nargs=2, type=int,
									help=	'two integers R K for rendering funtion\n'+
											'R - resolution of the output image, must be <= than resolution of input image\n'+
											'K - size of the kernel, reccomended values: [1, 2, 4, 8]')
	parser.add_argument('-i', default= ut.INF, type=int, 
									help=	'maximal number of iterations for the chosen algorithm,\n\t by default algorith terminates when it cannot found an improving solution' )
	parser.add_argument('-w', help=			'path to a weight mask image, resolution >= R (from render_parametrs)')
	parser.add_argument('-g', type=int, 
									help=	'optional parametr value k for contrast improvement')
	parser.add_argument('-d', type=float, default=1., 
									help=	'dimming the image by this value [0-1]')
	parser.add_argument('-p', default=256, type=int, 
									help=	'number of pins')
	parser.add_argument('-ch', help=		'path to input chromosome file')
	parser.add_argument('-r', type=float, default=0.01,
									help= 'ratio of subset/allLines, best line is chosen from subset')
	parser.add_argument('--continues', action='store_true', 
									help=	'uses continues string in constructive heurictic')
	parser.add_argument('--stringPath', action='store_true', 
									help=	'generates a continues path for the resulting string art')

	args = parser.parse_args()
	ut.PIN_NUMBER = args.p
	size, kernel = args.render_parametrs
	problem = Problem((args.input), size, args.p, dimming=args.d, gamma=args.g)


	if args.w:
		weight_mask = loadMask(args.w, size)
	else:
		weight_mask = None

	if args.ch:
		chromosome = loadChoromosome(args.ch)
	else:
		chromosome = None

	fitnessFunction = KernelAbsDiff(problem.getDataCopy(), kernel, weights=weight_mask)
	constructive = constructiveHeuristic.AdditiveGreedyRandomized(LineDarkness(problem.getDataCopy()), BitNmutation(), args.i, fitnessFunction, args.r)
	local = LocalRandomized(fitnessFunction, BitNmutation(), args.i, None, args.r, changeLimit=10)

	match args.algorithm:
		case 'local':
			output = local.run(problem, print_=True, input_=chromosome)
		case 'const':
			output = constructive.run(problem, print_=True, continues=args.continues, input_=chromosome)
		case 'grasp':
			constructive.terminalCondition //= 2
			local.terminalCondition //= 2
			output = GRASP(problem, constructive, local, input_=chromosome, continues=args.continues)

	saveDataToImage(fitnessFunction.run(output, downscaled=True)[0], fileName=args.output)
	if args.stringPath:
		print(output.stringPath())






"""
evolutionSearch = EvolutionarySearch(fitnessFunction, 
	Initialization(ut.POPULATION_SIZE, RandomChromosome(problem, 0.001)), 
	TournamentSelection(1,0.5), 
	UniformCrossover(), 
	RandomNbitsFlip(0.0001), 
	0.8, 
	TruncationReplacement(), 
	1000000)
"""


