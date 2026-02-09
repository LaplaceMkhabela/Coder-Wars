def baker(recipe,avail):
    return min(map(lambda x:avail.get(x,0)//recipe[x],recipe))


recipe = {"flour": 500,
            "sugar": 200,
            "eggs": 1}
 
available = {
            "flour": 1200,
            "sugar": 0,
            "eggs": 5}

print(baker(recipe,available))