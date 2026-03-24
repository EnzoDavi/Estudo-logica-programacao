import urllib
import urllib.request

try:
    urllib.request.urlopen("https://www.youtube.com")
except:
    print("erro")
else:
    print("ok") 