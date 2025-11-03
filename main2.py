import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
# history art nature animals math walks shopping
nodes = [
    {"name": "Замок Люборта", "ajactives": ['history', 'nature'], "town": "Луцьк"},
    {"name": "л1", "ajactives": [], "town": "Луцьк"},
    {"name": "л2", "ajactives": [], "town": "Луцьк"},
    {"name": "л3", "ajactives": [], "town": "Луцьк"},
    {"name": "л4", "ajactives": [], "town": "Луцьк"},
    {"name": "л5", "ajactives": [], "town": "Луцьк"},
    {"name": "Океонаріум", "ajactives": ['animals'], "town": "Львів"},
    {"name": "лв1", "ajactives": [], "town": "Львів"},
    {"name": "лв2", "ajactives": [], "town": "Львів"},
    {"name": "лв3", "ajactives": [], "town": "Львів"},
    {"name": "лв4", "ajactives": [], "town": "Львів"},
    {"name": "лв5", "ajactives": [], "town": "Львів"},
    {"name": "Хрещатик", "ajactives": ['walks', 'history', 'shopping'], "town": "Київ"},
    {"name": "к1", "ajactives": [], "town": "Київ"},
    {"name": "к2", "ajactives": [], "town": "Київ"},
    {"name": "к3", "ajactives": [], "town": "Київ"},
    {"name": "к4", "ajactives": [], "town": "Київ"},
    {"name": "к5", "ajactives": [], "town": "Київ"},
    {"name": "Зоопарк", "ajactives": ['animals', 'nature', 'walks'], "town": "Рівне"},
    {"name": "р1", "ajactives": [], "town": "Рівне"},
    {"name": "р2", "ajactives": [], "town": "Рівне"},
    {"name": "р3", "ajactives": [], "town": "Рівне"},
    {"name": "р4", "ajactives": [], "town": "Рівне"},
    {"name": "р5", "ajactives": [], "town": "Рівне"}
]

for node in nodes:
    G.add_node(node["name"], **node)

for n in nodes:
    for a in n["ajactives"]:
        for i in nodes:
            if i["name"] != n["name"]:
                for a2 in i["ajactives"]:
                    if a == a2:
                        G.add_edge(n["name"], i["name"])


with open("data.txt", "r", encoding="utf-8") as file:
    cont = file.read().split("\n")
inp_town = cont[0]
inp_aj = cont[1].split(" ")

G.add_node(f"new{cont[2]}", ajactives=inp_aj, town=inp_town)
# edge_data = G.get_edge_data()

smth = G.nodes[f"new{cont[2]}"]
print(smth)
for f in G.nodes:
    if f != f"new{cont[2]}":
        for l in G.nodes[f]["ajactives"]:
            if str(smth["ajactives"]).find(l) != -1:
                G.add_edge(f"new{cont[2]}", f)

# print(smth)
# print(f"{inp_town} {inp_aj}") для себе
plt.figure(figsize=(14, 10))
pos = nx.spring_layout(G, seed=7, k=0.6)

nx.draw_networkx_nodes(G, pos, node_color="lightyellow", node_size=800)
nx.draw_networkx_edges(G, pos, edge_color="green", width=2)
nx.draw_networkx_labels(G, pos, font_size=10, font_family="sans-serif", font_weight="bold")
plt.axis("off") # вимикає видимість осей
plt.tight_layout()
plt.show()


