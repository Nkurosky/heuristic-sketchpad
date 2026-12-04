#smoke test 
from arc_agi import Arcade, OperationMode
from arcengine import GameAction
import numpy as np

arc = Arcade(operation_mode=OperationMode.OFFLINE) #offline means it only uses the game in envrionment_files -- no internet
env = arc.make("ls20")
obs = env.reset() #starts the game and hands back teh first obseration: what agent sees before its first move

#prints the information for a step
print("state:", obs.state)
print("levels completed:", obs.levels_completed)
print("win levels:", obs.win_levels)
print("available actions:", obs.available_actions) #action 1 is up, action 2 is down, action 3 left, action 4 right
print("number of frames:", len(obs.frame)) #a list, and when printed here it held one grid, but it can carry more. 
print("frame shape:", obs.frame[0].shape)
print("Action space:", env.action_space)

before = obs.frame[-1].copy() #[-1] means the last item in a list, so this is the last grid in response. Copy makes an indepnednet copy.
#neecded because if the game updated that grid in place, before would change too and u'd see 0 change
obs = env.step(GameAction.ACTION1) #makes the move and returns the new observation. reusing the name obs means it now holds the newest one
after = obs.frame[-1] 

changed = before != after #comapres the two grids cell by cell. True whenever a cell changed
print("Cells changed:", changed.sum())
print("State:", obs.state, "| levels completed:", obs.levels_completed)
print("where:", np.argwhere(changed))