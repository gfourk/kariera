from bs4 import BeautifulSoup
from urllib.request import urlopen
import re

getKeywordsFromPages = open("getKeywordsFromPages.html", "rb")
lines = getKeywordsFromPages.readlines() # get Links in lines (string [])
getKeywordsFromPages.close()

lexiko = {}
for line in lines:
	sline = line.decode("utf-8").strip()
	if ( sline ):
		words = sline.split()
		for word in words:
			word = word.encode("utf-8")
			if ( word in lexiko ):
				lexiko[word] = lexiko[word]+1
			else:
				lexiko[word] = 1



writeKeywordsStatistics = open("writeKeywordsStatistics.txt", "w")
	
sorted_x = sorted(lexiko.items(), key=lambda x: x[1], reverse=True)
for word in sorted_x:
	writeKeywordsStatistics.write("%s\n" % str(word) )

writeKeywordsStatistics.close()
