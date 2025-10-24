mon={'Jan':31,'Feb':28,'Mar':31,'Apr':30,'May':31,'Jun':30,'Jul':31,'Aug':31,'Sept':30,'Oct':31,'Nov':30,'Dec':31, }
name = input("Choose a month: ")
for i in mon:
    if i == name:
        print("The number of days in", name,"are", mon.get(name))