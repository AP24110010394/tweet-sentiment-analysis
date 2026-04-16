import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt


user = ['id_str', 'in_reply_to_user_id_str', 'sentiment']
df = pd.read_csv('D:\Programing\Python\MainProject\trump_tweets.csv', sep= ' ', names= user )

df.head()

G = nx.from_pandas_edgelist(df, source='user_from', target='user_to',edge_attr = 'trust', create_using= nx.DiGraph)

pos = nx.spring_layout(G)
plt.figure(figsize=(13, 13))
nx.draw_networkx_edge_labels(G,pos=pos, edge_labels= sentiment, font_size= 12 )
nx.draw_networkx(G, pos, with_labels=True, node_color='r', edge_color='g', node_size=1200, arrowsize= 30)
plt.show()