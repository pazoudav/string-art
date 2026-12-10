
code run by me on python version 3.10.2

install required modules by running
	>pip install -r requirements.txt

to make stringart from IMAGE using ALGorithm run:
	>python main.py ALG IMAGE outputName outputResolution kernelSize
	for more details and available parametrs use:
		>python ./main.py -h

recomended outputResolution, kernelSize combinations
	for local search: outputResolution* kernelSize > =1000, outputResolution>=256
	for const. heur.: imageResolution*{x|1,2,4}  
				

