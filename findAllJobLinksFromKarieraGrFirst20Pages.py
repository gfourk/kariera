from bs4 import BeautifulSoup
from urllib.request import urlopen
import re


def getLinks(url):
	html_page = urlopen(url)
	soup = BeautifulSoup(html_page,"html.parser")
	links = []

	for link in soup.findAll('a', attrs={'href': re.compile("^https://")}):
		if "%ce%b8%ce%ad%cf%83%ce%b5%ce%b9%cf%82%20%ce%b5%cf%81%ce%b3%ce%b1%cf%83%ce%af%ce%b1%cf%82" in link.get('href') :
			if ( link.get('href') not in links ):
				links.append(link.get('href'))

	return links


def getAllLinks():
	links = getLinks("https://www.kariera.gr/%CE%AD%CF%81%CE%B5%CF%85%CE%BD%CE%B1?q=Java&loc=")
	for i in range(2,6):
		links = links+getLinks("https://www.kariera.gr/%CE%AD%CF%81%CE%B5%CF%85%CE%BD%CE%B1?q=developer&loc=&sc=1"+"&loc=&pg="+str(i))
	return links


links = getAllLinks()

f = open("findAllJobLinksFromKarieraGrFirst20Pages.txt", "w")

for link in links:
	f.write("%s\n" % link)

f.close()
