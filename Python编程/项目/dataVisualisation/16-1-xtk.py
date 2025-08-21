import csv
from datetime import datetime
from matplotlib import pyplot as plt
#从天气中获取最高气温
#从文件中获取日期、最高气温和最低气温
filename = 'sitka_weather_2014.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    dates,highs,lows = [],[],[]
    for row in reader:
        try:
            current_date = datetime.strptime(row[0],"%Y-%m-%d")
            high = int(row[1])
            low = int(row[3])
        except ValueError:
            print(current_date,'missing date')
        else:
            dates.append(current_date)
            highs.append(high)
            lows.append(low)
    #print(highs)
#根据数据绘制图形
fig = plt.figure(dpi=128,figsize=(10,6))
plt.plot(dates,highs,c='red',alpha=0.5)
plt.plot(dates,lows,c='blue',alpha=0.5)
#plt.plot(dates,highs,c='red')
#plt.plot(dates,lows,c='blue')
#设置图形的格式
#plt.title("Daily high and low temperatures - 2014",fontsize=24)
title= "Daily high and low temperatures - 2014\nSitka"
plt.title(title,fontsize=20)
#plt.xlabel('',fontsize=16)
plt.xlabel('',fontsize=16)
fig.autofmt_xdate()
plt.ylabel("Temperature(F)",fontsize=16)
plt.ylim(10,130)
plt.show()

