#Purpose of the script do pagination through posibble offset id..
#and beautify current page with unicode characters.
#.has_attr()
import sys
from collections import defaultdict

import pandas as pd
from dotenv import load_dotenv 
#Loading environment variables from .env file
load_dotenv()
import os
#Accessing environment variables
MAINURL=os.getenv("MAINURL")
USERAGENT=os.getenv("USERAGENT")
CONTENTTYPE=os.getenv("CONTENTTYPE")
PHPSESSID=os.getenv("PHPSESSID")   

from BruteForceTool.BruteForce import *
from dataclasses import *


def parsingHtml(html)->defaultdict:
    result=pd.DataFrame()#it is possesed end of the for loop.
    
    #creating soup
    from bs4 import BeautifulSoup
    from collections import defaultdict
    soup=BeautifulSoup(html,"html.parser")
    #finding a tag
    allPlays=soup.find_all("a")

    #parsingname of play
    # print("===========================")
    # print("============================")
    # print("Entered onePageDatas DataFrame:\t")
    onePageDatas=pd.DataFrame(columns=["names","places","date","link","place-link","img-url"])
    # onePageDatas=onePageDatas.T
    # print("===========================")
    # print("===========================")

    flag= False
    con=None
    for idx, play in enumerate(allPlays):
        # if idx is None:
        #     continue

        namesAndPlaces=play.get_text()
        # print(play)
        if namesAndPlaces == "":
            continue

        if not flag:
            #names
            # data={}
            series=pd.Series(index=onePageDatas.columns,name=idx,dtype=object)
            series["names"]=namesAndPlaces
            # data["names"]=namesAndPlaces
            flag=True
            con=namesAndPlaces
            ##adding link
            link=play.get("href")
            continue
        flag=False

        # img_tag = soup.find("img")
        # src = img_tag.get("src") if img_tag else None
        imgTag=soup.find("img")
        if imgTag:
            imgUrl=imgTag.get("src")
            date=imgTag.get("alt")
            date=date.split()[:2]
            date=" ".join(date)


            # from datetime import datetime as dtm
            # # #converting date variable to datetime object
            # obj=dtm.strptime(date,"“%Y-%m-%d-%H:%M:%S”")
            #



        else:
            imgUrl=None



        if play.has_attr("href"):
            placeLink = play.get("href")
        else:
            placeLink=None

        series.loc["places"]=namesAndPlaces
        series.loc["date"]=date

        series.loc["link"]=link
        series.loc["place-link"]=placeLink

        series.loc["img-url"]=imgUrl


        result=result._append(series)


    return result


def main():
    # try:
        #stacking endpoints
        #get_request
        #pagination
        mainUrl=MAINURL
        allData=pd.DataFrame()


        headers = {
            "User-Agent": USERAGENT,
            "Content-Type": CONTENTTYPE,
            "Cookies":PHPSESSID #very important
        }

        # "_": 1746327076265,timeStamps
        endpoints=BruteForce()
        mainUrl=endpoints.stackingEndpoints(mainUrl,"/frontend","/load_more_activity_via_ajax")
        initialParams={"activity_type_id": 1} # all the params are deprecated.
        #"offset":126,


        print(mainUrl)
        print("Initialized pagination...",end="\t")
        # response=endpoints.get_request(mainUrl,headers=headers,params=initialParams)
        # print(response['html'])

        data=endpoints.pagination(mainUrl,initialParams,headers,0,147,paramName="offset",increment=1,parseFunc=parsingHtml)
        data.to_csv("data.csv")


        # print(data)
        # df=pd.DataFrame(data)
        # df.to_csv("theater.csv")







        #turn dict data structures to json data format


        # endpoints.pagination(mainUrl,initialParams,0,405,"offset",parsingHtml)

    # except ValueError as e:
    # json_=endpoints.get_request(mainurl,**initialParams)#return dict object
    # html_=json_["html"]
    # parsingHtml(html_)

    # endpoints.pagination(1,405,True,"offset")

if __name__ == "__main__":
    main()


















