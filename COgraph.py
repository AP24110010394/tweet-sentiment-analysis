import pandas as pd
import networkx as nx 
import matplotlib.pyplot as plt 
import random 
import itertools 

# 1. Create a graph with ' n ' nodes , where the nodes are the countries
Tweets = pd.read_csv("trump_tweets.csv",usecols=["id_str",'in_reply_to_user_id_str'],skiprows=range(1,1270),nrows=10)
print(Tweets)
G= nx.Graph() 
n= len(Tweets)
G.add_nodes_from ( i for i in range ( 1 , n + 1 ) ) 



plt.show()
