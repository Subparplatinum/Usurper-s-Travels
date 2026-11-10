import Armoury
import random
from HelperFunctions import allLore

#all enemies now have a NEW FIELD which dictates if theyre a light source or not
#added another new field for sprite paths

"""
Space 1 - Weapon 1
Space 2 - Weapon 2
Space 3 - Helmet
Space 4 - Breastplate
Space 5 - Leggings
Space 6 - Boots
Space 7 - Name
Space 8 - Hostility
Space 9 - Lightsource Designation
Space 10 - Sprite    
Space 11 (bosses only) - Title Card
"""

#Northern Tribes
direWolf = [Armoury.iceClaw,Armoury.iceClaw,Armoury.beastFangs,None,None,None,"Direwolf","enemy",0,None]
beserker = [Armoury.bloodyAxe,Armoury.bloodyAxe,Armoury.warMask,None,None,None,"Beserker","enemy",0,None]
kralBreeder = [Armoury.iceWhistle,None,None,Armoury.iceHide,Armoury.fur,Armoury.frostHooves,"Hunter","enemy",0,None]

#Solar Knights
swordsman = [Armoury.swordsmanStats,None,None,None,None,None,"Inquisitor","enemy",1,None]
crossbowman = [Armoury.crossbowmanStats,None,None,None,None,None,"Assassin","enemy",1,None]
solarPriest = [Armoury.solarPriestStats,None,None,None,None,None,"Solar Priest","enemy",1,None]

#Children of the Dark
darkwalker = [Armoury.darkwalkerStats,None,None,None,None,None,"Darkwalker","enemy",2,None]
pit = [Armoury.pitStats,None,None,None,None,None,"Deep Frigid Hole","enemy",2,None]
phalanxGrowth = [Armoury.phalanxGrowthStats,None,None,None,None,None,"Chitinous Sludge","enemy",0,None]
ballistaGrowth = [Armoury.BallistaGrowthStats,None,None,None,None,None,"Spiked Sludge","enemy",0,None]

#New North
peasant = [Armoury.peasantStats,None,Armoury.peasantStats2,None,None,None,"Feral Peasant","enemy",0,"feralPeasant.png"]
razorKnight = [Armoury.razorKnightStats,None,Armoury.razorKnightStats2,None,None,None,"Razor Knight","enemy",1,"razorKnight.png"]
cultist = [Armoury.cultistStats,None,None,None,None,None,"Blood Star Cultist","enemy",1,None]

#bosses (has extra field for title card)
mageKnight = [Armoury.KotFFStats,None,None,Armoury.sunAttune,None,None,"Solar Knight","enemy",1,None,allLore["mageKnight"]]
                                                                                                                 
fireball = [Armoury.fireballStats,None,Armoury.fireballExplode,None,None,Armoury.spellBoots,"Fireball","enemy",1,None]                                                                                                                                                                                                                             

winter = [Armoury.silentNight,None,None,Armoury.frostPlate,Armoury.elfLeggings,Armoury.spellBoots,"The King of Winter","enemy",1,None,allLore["winter"]]
winterguard = [Armoury.winterguard,None,None,None,None,None,"Winterguard","enemy",1,None]
friendWinterguard = [Armoury.winterguard,None,None,None,None,None,"Winterguard","ally",1,None]

mass = [Armoury.longsword,None,None,Armoury.core,Armoury.endlessGrowths,None,"Ooglesh, the Primordial Ooze","enemy",2,None,allLore["mass"]]

lethe = [Armoury.LetheStats,None,Armoury.LetheStats2,None,None,None,"Lethe, Lord of Dusk","enemy",2,None,allLore["lethe"]]

umbralDaemon = [Armoury.daemonStats,None,None,None,None,None,"Umbral Daemon","enemy",2,None]

prideDaughter = [Armoury.corruptStats,Armoury.prideStats,None,None,None,None,"Daughter of Pride","enemy",0,None,allLore["DoC"]]
slothDaughter = [None,Armoury.slothStats,None,None,None,None,"Daughter of Sloth","enemy",0,None]
envyDaughter = [Armoury.corruptStats,Armoury.envyStats,None,None,None,None,"Daughter of Envy","enemy",0,None]

glassKnight = [Armoury.glassKnightStats,None,Armoury.glassKnightStats2,Armoury.glassKnightStats3,None,None,"Glass Knight","enemy",0,None,allLore["glass"]]

warrenWarlord = [Armoury.warrenWarlordStats,None,None,None,None,None,"Warren Warlord","enemy",0,None,allLore["warren"]] # wwwip

#super bosses (has extra field for title card)                                                                  
raah = [Armoury.severingblade,None,Armoury.starScar,Armoury.raahAttire,Armoury.raahTrousers,Armoury.starWalker,"Sun-King Ra'ah","enemy",0,None,allLore["raah"]]
                                                                                                                                                     
weapons = []
helmets = []
breastplates = []
leggings = []
boots = []

def sort(equipment):
    if equipment != None:
        if equipment.equipType == "weapon":
            weapons.append(equipment)
        elif equipment.equipType == "helmet":
            helmets.append(equipment)
        elif equipment.equipType == "breastplate":
            breastplates.append(equipment)
        elif equipment.equipType == "leggings":
            leggings.append(equipment)
        elif equipment.equipType == "boots":
            boots.append(equipment)
        

                                         
for equipment in Armoury.lootTable:
    sort(equipment)

usurper = [random.choice(weapons),random.choice(weapons),random.choice(helmets),random.choice(breastplates),random.choice(leggings),random.choice(boots),"False Usurper ","enemy",0,None,allLore["usurper"],None]
                                                                                                                                                                                   
                                                                                                                                                   


#spawntables - split into the actual spawn table and the sprites for the map
solarKnights = [[swordsman,crossbowman,solarPriest],"sprites/hrocharad/","The Radiant City"]

#north = [[direWolf,beserker,kralBreeder],"sprites/north/","The North"]
newNorth = [[peasant,razorKnight,cultist],"sprites/north/","The North"]
newNorth2 = [[peasant,razorKnight,cultist,friendWinterguard],"sprites/north/","The North"]

darkness = [[darkwalker,pit],"sprites/forest/","Cave"]

#bosstables
#all enemies after the first will be ads
# I have no idea what the number in the second to last field does, but im scared to take it out so it stays in
solarBoss = [[mageKnight,swordsman,swordsman,solarPriest],"sprites/throne/","music/Radiant Thousand.mp3","Crusader Fortress",1,Armoury.mageknightLootTable]
northBoss = [[winter,winterguard,winterguard,winterguard],"sprites/north/","music/Frozen Monarch.mp3","The Starless Citadel",0,Armoury.winterLootTable]
darkBoss = [[mass,ballistaGrowth,ballistaGrowth,ballistaGrowth],"sprites/forest/","music/Creature of Darkness.mp3","Impact Site",4,Armoury.massLootTable]
darkBoss2 = [[lethe,umbralDaemon,umbralDaemon,umbralDaemon],"sprites/darkness/","music/Deluded Old Man.mp3","The Umbral Wood",5,Armoury.letheLootTable]
lifeBoss = [[prideDaughter,slothDaughter,envyDaughter],"sprites/greattree/","music/Daughter of Corruption.mp3","Cursed Great-Tree",5,Armoury.daughterLootTable]
knightBoss = [[glassKnight],"sprites/palmor/","music/Look Into My Mirror.mp3","Sinking City",5,Armoury.glassLootTable]
warrenBoss = [[warrenWarlord],"sprites/hrocharad/","music/Warren Warlord.mp3","Festering Tunnels",5,Armoury.warrenLootTable] #L: I too am not touching the second to last field

#superbosstables
mageSuperBoss = [[raah],"sprites/throne/","music/Starslayer.mp3","Ra'ah's Inner Sanctum",6,None]
usurperSuperBoss = [[usurper,razorKnight],"sprites/throne/","music/Usurper's Travels.mp3","Ra'ah's Inner Sanctum",6,None]

#all spawntables
spawnTables = [solarKnights,solarKnights,darkness,darkness,newNorth,newNorth2]

FullBossTables = [solarBoss,darkBoss,northBoss,darkBoss2,lifeBoss,knightBoss,warrenBoss]
bossTables = FullBossTables

superBossTables = [mageSuperBoss,usurperSuperBoss]


#debug
#bossTables = [darkBoss,darkBoss,darkBoss]
#spawnTables = [newNorth2]
#superBossTables = [usurperSuperBoss]