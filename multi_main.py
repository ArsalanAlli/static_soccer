import multiprocessing
import time
import random
import httpx
from lxml import html
import re
from to_excel import save_to_excel as se

final_data = []


def club_info(url, header):
    club_data = {}
    resp_team_page = httpx.get(url, headers=header)
    club_page = html.fromstring(resp_team_page.content)

    club_name = club_page.xpath("//*[contains(@class ,'space-title-box')]/h1/text()")[0]
    club_url = club_page.xpath("//div[contains(text(), 'URL')]/following-sibling::div/a/@href")
    if len(club_url) == 0:
        club_url = ['URL not Found']

    club_data = {"club_name": club_name,
                  "club_url": club_url,
                  }
    final_data.append(club_data)
    print(club_data)
    print("final data lsit contains", final_data)
    # se("final_sheet.xlsx", final_data)



if __name__ == '__main__':
    # surl = "https://de-vereine.de/basketball/a/"
    soccer_az = ['https://de-vereine.de/basketball/a/','https://de-vereine.de/basketball/b/','https://de-vereine.de/basketball/c/',
                 'https://de-vereine.de/basketball/d/','https://de-vereine.de/basketball/e/','https://de-vereine.de/basketball/f/',
                 'https://de-vereine.de/basketball/g/','https://de-vereine.de/basketball/h/','https://de-vereine.de/basketball/i/',
                 'https://de-vereine.de/basketball/j/','https://de-vereine.de/basketball/k/','https://de-vereine.de/basketball/l/',
                 'https://de-vereine.de/basketball/m/','https://de-vereine.de/basketball/n/','https://de-vereine.de/basketball/o/',
                 'https://de-vereine.de/basketball/p/','https://de-vereine.de/basketball/q/','https://de-vereine.de/basketball/r/',
                 'https://de-vereine.de/basketball/s/','https://de-vereine.de/basketball/t/','https://de-vereine.de/basketball/u/',
                 'https://de-vereine.de/basketball/v/','https://de-vereine.de/basketball/w/','https://de-vereine.de/basketball/x/',
                 'https://de-vereine.de/basketball/y/','https://de-vereine.de/basketball/z/' ]
    for url in soccer_az:
    # for url in surl:
        header = {"User-Agent":
                      "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"}

        resp_start_url = httpx.get(url, headers=header)
        # print(resp_start_url)
        start_page = html.fromstring(resp_start_url.content)

        clubs = start_page.xpath("//*[@class='row']/div[@class = 'col-sm-4']/a/@href")

        for clubs_url in clubs:
            p1 = multiprocessing.Process(target= club_info, args=(clubs_url, header,))
            p1.start()
            print("total club entries: ", len(final_data))

    print(final_data)