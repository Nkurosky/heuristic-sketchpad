import random

from arc_agi import Arcade, OperationMode  
from arcengine import GameState #imports the named game states

arc = Arcade(operation_mode=OperationMode.OFFLINE)
env = arc.make("ls20")
obs = env.reset()

MAX_STEPS = 200 #step cap: one attempt gets 200 for now
game_overs = 0 #counter
most_levels = 0 #counter

for step in range(MAX_STEPS): #repeats the indented block below up to 200 times, with step counting 0,1,2,3...n
    action = random.choice(env.action_space) #picks one action at random. 
    obs = env.step(action)
    most_levels = max(most_levels, obs.levels_completed) #keeps the highest level count seen so far
    # = assigns a value; two compare. == asks if these are equal, just a notation note.
    
    if obs.state == GameState.WIN:
        break #leaves early if you win
    if obs.state == GameState.GAME_OVER:
        game_overs += 1
        obs = env.reset()
        
print("steps taken", step + 1)
print("most levels completed:", most_levels)
print("game overs:", game_overs)

#prediction is that this will use all 200 steps, over multipel attempts it would be reasonable to see it win every so often by chance
#but it will always have to use a plethora of moves to do so 