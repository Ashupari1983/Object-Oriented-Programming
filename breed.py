class breed:

    species = 'Dogs'

    def __init__(self,name,size):
        self.name = name
        self.size = size

Breed_1 = breed('Golden Retrivers','Large')
Breed_2 = breed('Shih Tzus','Small')
Breed_3 = breed('Shiba Inus','Medium')

print('Golden Retrivers, Shih Tzus and Shiba Inus are {}'.format(Breed_1.species))

print("\n"+Breed_1.name,'are',Breed_1.size,Breed_1.species)
print(Breed_2.name,'are',Breed_2.size,Breed_2.species)
print('{} are {} {}'.format(Breed_3.name,Breed_3.size,Breed_3.species))