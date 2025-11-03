import networkx as nx
import asyncio
from hypercorn.asyncio import serve
from hypercorn.config import Config
# import matplotlib.pyplot as plt
from node2vec import Node2Vec
from fastapi import FastAPI
from pydantic import BaseModel
from ... import List

nodes = [
    {"name": "Замок Любарта", "adjectives": ['історія', 'природа', 'прогулянки'], "town": "Луцьк"},
    {"name": "Кафедральний костел Святих апостолів Петра і Павла", "adjectives": ['історія', 'релігія', 'таємниці', 'підземелля'], "town": "Луцьк"},
    {"name": "Будинок Голованя", "adjectives": ['історія', 'таємниці', 'скульптури\статуї'], "town": "Луцьк"},
    {"name": "Луцький зоопарк", "adjectives": ['тварини', 'природа', 'прогулянки'], "town": "Луцьк"},
    {"name": "парк імені Л. Українки", "adjectives": ['атракціони', 'природа', 'прогулянки'], "town": "Луцьк"},
    {"name": "Луцька Венеція", "adjectives": ['природа', 'прогулянки', 'човни'], "town": "Луцьк"},
    {"name": "Старе місто", "adjectives": ['історія', 'прогулянки'], "town": "Луцьк"},
    {"name": "Волинський академічний обласний український музично-драматичний театр імені Тараса Шевченка", "adjectives": ['мистетство'], "town": "Луцьк"},
    {"name": "Океонаріум", "adjectives": ['тварини'], "town": "Львів"},
    {"name": "Площа Ринок", "adjectives": ['прогулянки'], "town": "Львів"},
    {"name": "Оперний театр", "adjectives": ['мистетство'], "town": "Львів"},
    {"name": "Високий замок", "adjectives": ['історія', 'прогулянки'], "town": "Львів"},
    {"name": "Личаківський цвинтар", "adjectives": ['історія', 'прогулянки', 'патріотизм'], "town": "Львів"},
    {"name": "Парк розваг Уруру", "adjectives": ['атракціони'], "town": "Львів"},
    {"name": "Домініканський собор", "adjectives": ['історія', 'релігія'], "town": "Львів"},
    {"name": "Парк Івана Франка та Львівський національний університет ім. І. Франка", "adjectives": ['освіта', 'патріотизм', 'прогулянки'], "town": "Львів"},
    {"name": "Хрещатик", "adjectives": ['прогулянки', 'історія', 'шопінг'], "town": "Київ"},
    {"name": "Києво-Печерська лавра", "adjectives": ['історія', 'релігія', 'природа'], "town": "Київ"},
    {"name": "Музей Математики Кубоїд", "adjectives": ['освіта', 'мистетство'], "town": "Київ"},
    {"name": "Майдан Незалежності", "adjectives": ['прогулянки', 'патріотизм'], "town": "Київ"},
    {"name": "Ботанічний сад імені Гришка", "adjectives": ['прогулянки', 'природа', 'ботаніка'], "town": "Київ"},
    {"name": "Батьківщина-Мати", "adjectives": ['патріотизм', 'історія', 'скульптури\статуї'], "town": "Київ"},
    {"name": "Арка Дружби народів", "adjectives": ['прогулянки', 'природа', 'скульптури\статуї'], "town": "Київ"},
    {"name": "Золоті ворота", "adjectives": ['історія', 'скульптури\статуї'], "town": "Київ"},
    {"name": "Зоопарк", "adjectives": ['тварини', 'природа', 'прогулянки'], "town": "Рівне"},
    {"name": "Парк «Лебединка»", "adjectives": ['природа', 'прогулянки'], "town": "Рівне"},
    {"name": "Городище Оствиця", "adjectives": ['природа', 'прогулянки', 'човни'], "town": "Рівне"},
    {"name": "Парк імені Тараса Шевченка", "adjectives": ['природа', 'прогулянки'], "town": "Рівне"},
    {"name": "Пагорб Слави", "adjectives": ['природа', 'прогулянки', 'історія', 'скульптури\статуї'], "town": "Рівне"},
    {"name": "Скеледром «Козак»", "adjectives": ['природа', 'спорт'], "town": "Рівне"},
    {"name": "Гідропарк", "adjectives": ['природа', 'прогулянки', 'скульптури\статуї'], "town": "Рівне"},
    {"name": "Таємничі підземелля Рівного", "adjectives": ['історія', 'підземелля', 'таємниці'], "town": "Рівне"}
]


class Item(BaseModel):
    town: str
    interests: List[str]
    num: int | None = 1


app = FastAPI()


@app.post("/api/work_node2vec/calc")
def calc_graph(item: Item):
    try:
        G = nx.Graph()
        # history art nature animals math walks shopping

        for node in nodes:
            G.add_node(node["name"], **node)

#        with open("data.txt", "r", encoding="utf-8") as file:
#            cont = file.read().split("\n")
#        inp_town = cont[0]
#        inp_aj = cont[1].split(" ")



        G.add_node(f"new{item.num}", adjectives=item.interests, town=item.town)
        # edge_data = G.get_edge_data()
        for n in G.nodes:
            for i in G.nodes:
                if i != n:
                    # print(G[n])
                    common = set(G.nodes[n]["adjectives"]) & set(G.nodes[i]["adjectives"])
                    weight = len(common)
                    if weight > 0:
                        G.add_edge(n, i, weight=weight)

        node2vec = Node2Vec(
            G,                  # граф
            dimensions=16,      # розмірність вектора (64 — типово, 16 — для простоти)
            walk_length=10,     # довжина одного проходу по графу
            num_walks=100,      # скільки разів проходити по кожному вузлу
            workers=1,          # кількість потоків (1 для Windows)
            seed=42             # фіксує результат
        )

        model = node2vec.fit(window=5, min_count=1, sg=1)

        town_nodes = []
        for nde in G.nodes:
            if G.nodes[nde]["town"] == item.town:
                town_nodes.append(nde)
        # town_nodes = [node for node in G.nodes if G.nodes[node]["town"] == item.town]

        similar = []
        target = f"new{item.num}"

        for nd in town_nodes:
            if nd in model.wv and nd != target:
                similarity = model.wv.similarity(target, nd)
                similar.append((nd, similarity))

        similar.sort(key=lambda x: x[1], reverse=True)

        if len(similar) == 0:
            similar.append(town_nodes)
        else:
            similar = similar[:4]

        #with open('return_data.txt', 'w', encoding='utf-8') as file:
        #    for el in list(similar):
        #        file.write(f"{el[0]}\n")
        return [item[0] for item in similar]
    except Exception as e:
        return 'error'

async def run():
    config = Config()
    config.bind = ["127.0.0.1:8000"]
    await serve(app, config)

if __name__ == "__main__":
    asyncio.run(run())


# print(smth)
# print(f"{inp_town} {inp_aj}") для себе
# plt.figure(figsize=(14, 10))
# pos = nx.spring_layout(G, seed=7, k=0.6)
#
# nx.draw_networkx_nodes(G, pos, node_color="lightyellow", node_size=800)
# nx.draw_networkx_edges(G, pos, edge_color="green", width=2)
# nx.draw_networkx_labels(G, pos, font_size=10, font_family="sans-serif", font_weight="bold")
# plt.axis("off") # вимикає видимість осей
# plt.tight_layout()
# edge_labels = nx.get_edge_attributes(G, 'weight')
# nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='darkgreen', font_size=9)
# plt.show()


