#!/usr/bin/env python

from PIL import Image
import os

for file in os.listdir('.'):
	if "." in file and file.split('.')[1] == 'tga':
		print(file)
		image = Image.open(file)
		if not os.path.exists(os.path.join('./medium/', file)):
			image.resize((41, 26)).save('medium/'+file)
		if not os.path.exists(os.path.join('./small/', file)):
			image.resize((10, 7)).save('small/'+file)