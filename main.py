from collections import deque

kullanilacak = {

    "ahmet": ["mehmet", "ayse", "zeynep", "furkan"],

    "mehmet": ["ahmet", "can", "elif", "hakan"],

    "ayse": ["ahmet", "zeynep", "selin", "eda"],

    "zeynep": ["ahmet", "ayse", "kerem", "mert"],

    "can": ["mehmet", "berk", "emre"],

    "elif": ["mehmet", "selin", "gamze"],

    "selin": ["ayse", "elif", "kerem", "sude"],

    "kerem": ["zeynep", "selin", "berk", "kaan"],

    "berk": ["can", "kerem", "tolga"],

    "furkan": ["ahmet", "murat", "deniz"],

    "murat": ["furkan", "deniz", "cenk"],

    "deniz": ["furkan", "murat", "ipek"],

    "ipek": ["deniz", "ece"],

    "ece": ["ipek", "bora"],

    "bora": ["ece"],

    "hakan": ["mehmet", "yusuf"],

    "yusuf": ["hakan", "serkan"],

    "serkan": ["yusuf", "omer"],

    "omer": ["serkan"],

    "eda": ["ayse", "naz"],

    "naz": ["eda", "asli"],

    "asli": ["naz"],

    "emre": ["can", "burak", "onur"],

    "burak": ["emre", "onur"],

    "onur": ["emre", "burak", "jale"],

    "jale": ["onur"],

    "gamze": ["elif", "sude"],

    "sude": ["gamze", "selin"],

    "kaan": ["kerem", "tolga"],

    "tolga": ["kaan", "berk"],

    "mert": ["zeynep"],

    "cenk": ["murat"],

    # tamamen ayrı grup
    "ali": ["veli", "selma"],

    "veli": ["ali", "selma"],

    "selma": ["ali", "veli"],

    # başka ayrı grup
    "kaan2": ["lale"],

    "lale": ["kaan2"],

    # yalnız kişiler
    "yalcin": [],

    "gul": [],

    "tuna": []
}

def dfs_traversal(node,graph,visited=None):
    if visited is None:
        visited = set()
    
    if node in visited:
        return
    
    print(node)
    visited.add(node)

    for komsu in graph[node]:
        dfs_traversal(komsu,graph,visited)

def kontrol(node,graph,k,visited=None):
    if visited is None:
        visited = set()
    
    if node == k:
        return True
    
    if node in visited:
        return False
    
    visited.add(node)
    
    for komsu in graph[node]:
        if kontrol(komsu,graph,k,visited):
            return True
    
    return False

def dfs_yol_bul(node,graph,k,visited=None):
    if visited is None:
        visited = set()

    if node == k:
        return [node]
    
    if node in visited:
        return []
    
    visited.add(node)

    for komsu in graph[node]:
        yol = dfs_yol_bul(komsu,graph,k,visited)
        if yol:
            return [node] + yol
    
    return []

def kisi_say(node,graph,visited=None):
    if visited is None:
        visited = set()
    
    if node in visited:
        return 0
    
    toplam = 1
    visited.add(node)

    for komsu in graph[node]:
        toplam += kisi_say(komsu,graph,visited)
    
    return toplam


def component_count(graph):
    visited = set()
    count = 0

    for node in graph:
        if node not in visited:
            kisi_say(node, graph, visited)
            count += 1

    return count

def bfs_traversal(root,graph):
    q = deque()
    q.append(root)
    visited = {root}

    while q:
        node = q.popleft()
        print(node)

        for komsu in graph[node]:
            if komsu not in visited:
                visited.add(komsu)
                q.append(komsu)

def level_order(root,graph):
    q = deque()
    q.append(root)
    visited = {root}
    res = []

    while q:
        level = []

        for _ in range(len(q)):
            node = q.popleft()
            level.append(node)
            
            for komsu in graph[node]:
                if komsu not in visited:
                    visited.add(komsu)
                    q.append(komsu)
        
        res.append(level)
    
    return res

def en_kisa(root,graph,target):
    q = deque()
    q.append((root,0))
    visited = {root}

    while q:
        node, uzaklik = q.popleft()
        if node == target:
            return f'En kısa mesafe: {uzaklik}'
        
        for komsu in graph[node]:
            if komsu not in visited:
                visited.add(komsu)
                q.append((komsu,uzaklik+1))
    
    return f'Bağlantı bulunamadı'

def bfs_yol_bul(root,graph,target):
    q = deque()
    q.append(root)
    visited = {root}
    parent = {}
    final = None

    while q:
        node = q.popleft()
        if node == target:
            final = node
            break

        for komsu in graph[node]:
            if komsu not in visited:
                visited.add(komsu)
                parent[komsu] = node
                q.append(komsu)
    
    yol = []
    if final:
        konum = final
        
        while konum:
            yol.append(konum)
            konum = parent.get(konum)
        
        yol.reverse()
    
    return yol