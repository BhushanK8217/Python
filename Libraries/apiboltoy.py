#APIs or “application programming interfaces” allow you to connect to the code of others.
#requests is a package that allows your program to behave as a web browser would.

import requests #what it does is that it allows you to make HTTP requests. 
import sys
import json # it does is that it allows you to work with JSON data. and also formats that data.

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
print(json.dumps(response.json(), indent=2))

import requests #what it does is that it allows you to make HTTP requests. 
import sys
import json # it does is that it allows you to work with JSON data. and also formats that data.

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=5&term=" + sys.argv[1])#http request to the server.]

o = response.json()#it converts the JSON data into a dictionary.
for result in o ["results"]:#from the dictionary of results we extract the value of trackName key.
    print(result["trackName"])
