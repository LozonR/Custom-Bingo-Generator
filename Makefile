num ?= 200

output.pdf:
	python3 main.py $(num)
	img2pdf ./output/*.png -o output.pdf

clean:
	rm -rf output
	rm output.pdf
	mkdir output
