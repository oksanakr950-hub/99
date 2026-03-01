# import urllib.request
# import requests
#
# opener = urllib.request.build_opener()
#
# response = opener.open('https://httpbin.org/')
#
# print(response.read())
#
# resp = requests.get('https://httpbin.org/')
# print(resp.content)









import requests

rpl = []
response = requests.get("https://coinmarketcap.com/")
# print(response.text)
RT = response.text
RP = RT.split("<span>")
for pe1 in RP:
    if pe1.startswith("$"):
        for pe2 in pe1.split("</span>"):
            # print(pe2)
            if pe2.startswith("$") and pe2[1].isdigit():
                # print(pe2)
                rpl.append(pe2)


print(rpl)

bitcoin = rpl[1]
print(bitcoin)
bitcoinprice = str(bitcoin.replace("$", "").replace(",", ""))
print(bitcoinprice)

bitcoinGrn = float(bitcoinprice) * 43.5
print("Біткоін в грн - ", bitcoinGrn)