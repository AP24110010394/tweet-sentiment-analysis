import networkx as nx 
import matplotlib.pyplot as plt 
import random 
import itertools 

# 1. Create a graph with ' n ' nodes , where the nodes are the countries . 
G = nx.Graph() 
n = 8
G.add_nodes_from ( i for i in range ( 1 , n + 1 ) ) 
mapping = {1:'P1',2:'P2',3:'P3',4:'P4',5:'P5',6:'P7',7:'P8'}
G = nx.relabel_nodes( G , mapping ) 

# 2 . Make it a complete graph by adding all possible edges . Also , assign 
signs = ["+","-"]
for i in G.nodes():
	for j in G.nodes(): 
		if i!=j : 
			G.add_edge(i,j,sign=random.choice ( signs ))

# 3. Display the network . 
edge_labels = nx.get_edge_attributes ( G , 'sign' ) 
pos = nx.circular_layout(G ) 
nx.draw ( G,pos,node_size =2000)
nx.draw_networkx_edge_labels( G , pos , edge_labels = edge_labels , font_size = 20 , font_color= 'red')
plt.show()