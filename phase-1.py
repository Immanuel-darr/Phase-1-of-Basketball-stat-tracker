#this is my first ever project as a complete beginner, Today I'm going to create a basketball stat tracker, hope i do well.
print("Offical stat tracker of East Road High School Men's Basketball")
layups = 2
three_pointer = 3
brandon_FGM = 4
brandon_FGA = 7
brandon_3PA = 2
brandon_3PM = 2
brandon_assist = 4
brandon_rebound = 3
brandon_block = 1
brandon_steal = 2
brandon_2PTA = (brandon_FGA - brandon_3PA)
brandon_score_from_three_pointer = (three_pointer * brandon_3PM)
brandon_2PM= (brandon_FGM - brandon_3PM)
brandon_score_from_layups = (brandon_2PM * layups)
brandon_FGP = (brandon_FGM / brandon_FGA)
print(f""" Brandon Norwitzi : statline = {brandon_score_from_three_pointer + brandon_score_from_layups} PTS, {brandon_assist} AST, {brandon_rebound} REB, {brandon_block} BLK, 
{brandon_steal} STL. Advanced statlines : FG = [{brandon_FGM} / {brandon_FGA}], FGA = {brandon_FGA}, FGM = {brandon_FGM}, FG% = {brandon_FGP}%, 3PA = {brandon_3PA},
 3PM = {brandon_3PM},
SCOUT REPORT: "Brandon has showned his ability of being a great supporting piece for the 1st string from the bench, and able to be the brain for the 2nd string. Has 
the ability to translate easy buckets and score at his own will at an efficient rate, while also showing his hustle and iq throughout the game. Needs significant improvement
on his physical ability, defensive ability, and can sometimes force right which hints a weaker left hand. "THE ESPN SCOUTING DEPARTMENT".  """)
