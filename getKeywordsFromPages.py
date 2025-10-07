from bs4 import BeautifulSoup
from urllib.request import urlopen
import re


getAllLinks = open("findAllJobLinksFromKarieraGrFirst20Pages.txt", "r")
links = getAllLinks.readlines() # get Links in lines (string [])
getAllLinks.close()


def removeTag(startTag,endTag,page):
	found = page.find(startTag)
	while ( found != -1 ) :
		found2 = page.find(endTag,found+len(startTag))
		if ( found2 != -1 ) :
			page = page[0:found]+page[found2+len(endTag):]
		found = page.find(startTag)
	return page
	
	
def getHtmlLines(link):
	f = urlopen(link)
	return f.readlines() # get Html in lines (string [])


def cutHtmlPages(link):
	getKeywordsFromPages = open("getKeywordsFromPages.html", "ab")
	lines = getHtmlLines(link)
	flag = False
	for line in lines:
		sline = line.decode("utf-8")
		if ( """<span id="JobDetails_ucJobDetails_litDescription">""" in sline ) :
			flag = True
		elif ( """<div id="ActionBarBottom">""" in sline ) :
			flag = False
		if ( flag ) :
			sline = sline.replace("<br />\r","")
			sline = sline.replace("<br />","")
			sline = sline.replace("</ul>\r","")
			sline = sline.replace("<ul>\r","")
			sline = sline.replace("<ul>","")
			sline = sline.replace("</ul>","")
			sline = removeTag("<",">",sline)
			sline = sline.strip()
			if ( sline != ""  and sline != "\r" and sline != "\r\n" and sline != "\n" and not "<!--" in sline):
				getKeywordsFromPages.write(sline.encode("utf-8"))
	getKeywordsFromPages.close()



for link in links:
	cutHtmlPages(link)


