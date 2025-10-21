# import requests module
import requests

# f"https://picsum.photos/id/1200/800"
def urls(num):
# store for url list
    url_list = [ ]

    # making urls by means of for loops
    for index in range(0,num):
        url = f"https://picsum.photos/id/{index}/1200/800"
        url_list.append(url)


    # iterate url_list by means of for loops
    for count,i in enumerate(url_list):
        req_url = requests.get(i)

        if req_url.status_code == 200:
            file_name = f"image {count}.jpg"

            with open(file_name,'wb') as file:
                file.write(req_url.content)

            print("Image download successfully")

        else:
            print("Image not download successfully")


n = int(input("how much you want to download image: "))

while n <= 0:
    print("Invalid number!")
    m = int(input("how much you want to download image: "))
    n = m

else:
    urls(n)










