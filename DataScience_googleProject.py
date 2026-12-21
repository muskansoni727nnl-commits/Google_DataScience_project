import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
import plotly.express as px 
from pytrends.request import TrendReq 
 
#setup pytrend librabry and keyword define

pytrends=TrendReq(hl='en-US',tz=360)
keyword=input("Enter your keyword here: ").strip().lower()

#DataRequest
pytrends.build_payload([keyword],cat=0,timeframe='today 12-m',geo='',gprop='' )
data = pytrends.interest_over_time()

# Display the data
print(data.head())

#Country Wise interest

region_data = pytrends.interest_by_region()
region_data=region_data.sort_values(by=keyword,ascending=False).head(15)
# plt.figure(figsize=(10,6))
# sns.barplot(x=region_data[keyword],y=region_data.index,palette="Blues_d")
# plt.title(f"Top Countries searching for '{keyword}' ")
# plt.xlabel("Interest")
# plt.ylabel("country")
# plt.show()

#World Map 
# region_data=region_data.reset_index()
# fig=px.choropleth(region_data,
#                   locations="geoName",
#                   locationmode='country names',
#                   color=keyword,
#                   title=f"Search interest for '{keyword}' by Country",
#                   color_continuous_scale="Reds"
#                   )
# fig.show()

#Time wise interest

# time_df=pytrends.interest_over_time()
# plt.figure(figsize=(12,6))
# plt.plot(time_df.index,time_df[keyword],marker='*',color="pink")
# plt.title(f"search interest over time '{keyword}'")
# plt.xlabel("Date")
# plt.ylabel("Interest")
# plt.grid(True)
# plt.show()

# Multiple Related Keywords

kw_list=["cloud_computing","data science","agentic ai","machine learning"]
pytrends.build_payload(kw_list,cat=0,timeframe='today 12-m',geo='',gprop='')
compare_df=pytrends.interest_over_time()
plt.figure(figsize=(12,6))
for kw in kw_list:
    plt.plot(compare_df.index,compare_df[kw],label=kw)
plt.title("keyword comparison over time")
plt.xlabel("Date")
plt.ylabel("Interest")
plt.legend()
plt.grid(True)
plt.show()