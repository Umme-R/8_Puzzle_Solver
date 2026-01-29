# from __future__ import division
# from __future__ import print_function
#
# import sys
# import math
# import time
# import queue as Q
#
#
# #### SKELETON CODE ####
# ## The Class that Represents the Puzzle
# class PuzzleState(object):
#     """
#         The PuzzleState stores a board configuration and implements
#         movement instructions to generate valid children.
#     """
#     def __init__(self, config, n, parent=None, action="Initial", cost=0):
#         """
#         :param config->List : Represents the n*n board, for e.g. [0,1,2,3,4,5,6,7,8] represents the goal state.
#         :param n->int : Size of the board
#         :param parent->PuzzleState
#         :param action->string
#         :param cost->int
#         """
#         if n*n != len(config) or n < 2:
#             raise Exception("The length of config is not correct!")
#         if set(config) != set(range(n*n)):
#             raise Exception("Config contains invalid/duplicate entries : ", config)
#
#         self.n        = n
#         self.cost     = cost
#         self.parent   = parent
#         self.action   = action
#         self.config   = config
#         self.children = []
#
#         # Get the index and (row, col) of empty block
#         self.blank_index = self.config.index(0)
#
#     def display(self):
#         """ Display this Puzzle state as a n*n board """
#         for i in range(self.n):
#             print(self.config[3*i : 3*(i+1)])
#
# def move_up(self):
#     """
#     Moves the blank tile one row up.
#     :return a PuzzleState with the new configuration
#     """
#     # CODE BASED ON N SIZED BOARD
#
#     # find where the blank space is in the list
#     # [2,3,1,
#     #  0,4,5,
#     #  6,7,8]
#
#     blank_index = self.index(0)
#
#     if blank_index >= 3:
#         new_blank_index = blank_index - 3
#
#         self[blank_index], self[new_blank_index] = self[new_blank_index], self[blank_index]
#
#         # swap the values instead of pop and insert (use temp)
#         # replace the balnk and not move over the entire list
#
#         ##update cost within this function
#
#         ##create a new puzzle state if moved and return that
#         ##what the list looks like after the move
#
#         return self
#
#     else:
#         print("not possible")
#
#     # blank_index = self.index(0)
#     # new_blank_index = blank_index - 3
#     #
#     # self.pop(blank_index)
#     # self.insert(new_blank_index, 0)
#     #
#     # return self
#     pass
#
# # def test(self):
# #     puzzle_state = [3, 4, 7, 6, 0, 1, 2, 8, 5]
# #
# #     print(puzzle_state)
# #     print(puzzle_state.move_up())
#
# def move_down(self):
#     """
#     Moves the blank tile one row down.
#     :return a PuzzleState with the new configuration
#     """
#
#     blank_index = self.index(0)
#
#     if blank_index < ((3 * 3) - 3):
#         new_blank_index = blank_index + 3
#         self[blank_index], self[new_blank_index] = self[new_blank_index], self[blank_index]
#
#         return self
#
#     else:
#         print("not possible")
#
#     # blank_index = self.index(0)
#     # new_blank_index = blank_index + 3
#     #
#     # self.pop(blank_index)
#     # self.insert(new_blank_index, 0)
#     #
#     # return self
#     pass
#
# def move_left(self):
#     """
#     Moves the blank tile one column to the left.
#     :return a PuzzleState with the new configuration
#     """
#
#     # [2,3,1,
#     #  0,4,5,
#     #  6,7,8]
#
#     blank_index = self.index(0)
#
#     if blank_index % 3 != 0:
#         new_blank_index = blank_index - 1
#
#         self[blank_index], self[new_blank_index] = self[new_blank_index], self[blank_index]
#
#     else:
#         print("not possible")
#
#     return self
#
#     # blank_index = self.index(0)
#     # new_blank_index = blank_index - 1
#     #
#     # self.pop(blank_index)
#     # self.insert(new_blank_index, 0)
#     #
#     # return self
#     pass
#
# def move_right(self):
#     """
#     Moves the blank tile one column to the right.
#     :return a PuzzleState with the new configuration
#     """
#
#     blank_index = self.index(0)
#
#     x = 3 - 1
#
#     if (blank_index % 3) != (3 - 1):
#         new_blank_index = blank_index + 1
#
#         self[blank_index], self[new_blank_index] = self[new_blank_index], self[blank_index]
#
#     else:
#         print("not possible")
#
#     return self
#
#     # blank_index = self.index(0)
#     # new_blank_index = blank_index + 1
#     #
#     # self.pop(blank_index)
#     # self.insert(new_blank_index, 0)
#     #
#     # return self
#     pass
#
#
# puzzle_state = [3, 2, 6, 4, 1, 8, 0, 5, 7]
#
# for i in range(3):
#     print(puzzle_state[3 * i: 3 * (i + 1)])
#
# print("///////////////////////////")
#
# move_right(puzzle_state)
#
# for i in range(3):
#     print(puzzle_state[3 * i: 3 * (i + 1)])
#
# # print(move_up(puzzle_state))
#
# # puzzle_state = [0] * 9
# #
# # print(puzzle_state)
#
# my_list = [89,1,2,6,303,4034]
# print(my_list)
# del my_list[0]
#
# print(my_list)
#
#
#
# def dfs_search(initial_state):
#     """DFS search"""
#     ### STUDENT CODE GOES HERE ###
#
#     frontier = []
#     frontier.append(initial_state)
#     frontierSet = set()
#     frontierSet.add(initial_state)
#     explored = set()
#
#     print("frontier")
#     print(frontier)
#
#     print("frontier length")
#     print(len(frontier))
#
#     nodes_expanded = 0
#
#     while frontier:
#         print("entered")
#         state = frontier.pop()
#         frontierSet.remove(state)
#
#         print("state.config: ")
#         print(state.config)
#         print("state")
#         print(state)
#
#         children = state.expand()
#         explored.add(state)
#         nodes_expanded += 1
#         print("nodes_expanded")
#         print(nodes_expanded)
#
#         print(children)
#
#
#         if test_goal(state.config) == True:
#             print("Nodes_expanded: ")
#             print(nodes_expanded)
#             print("successfully completed")
#             return
#
#         # children.reverse()
#
#         for child in children:
#             if (child not in frontierSet) or (child not in explored):
#                 print("child.config")
#                 print(child.config)
#
#                 frontier.append(child)
#                 frontierSet.add(child)
#
#                 print(child.config)
#                 print("direction of child")
#                 print(child.action)
#
#     print("not done")
#     return
#
#     pass
#
#
#
#
# def bfs_search(initial_state):
#     """BFS search"""
#     ### STUDENT CODE GOES HERE ###
#
#     # print(Q.Queue(initial_state))
#
#     ##create frontier and set of explored states
#     # frontier = Q.Queue(initial_state)
#     frontier = Q.Queue()
#     frontier.put(initial_state)
#
#     frontierSet = set()
#     frontierSet.add(initial_state)
#
#     explored = set()
#
#
#     nodes_expanded = 0
#     search_depth = 0
#     ## search depth calculated with final path
#     max_search_depth = 0
#
#     while frontier != None:
#         ##remove the state from the frontier set also
#         print("entered")
#
#         state = frontier.get()
#         print("state.config: ")
#         print(state.config)
#         print("state")
#         print(state)
#         # # frontierSet.remove(state.config)
#         frontierSet.remove(state)
#
#         children = state.expand()
#         print("expand done")
#         print(children)
#         nodes_expanded += 1
#         explored.add(state)
#
#         # frontierSet.remove(state)
#
#         print("expand complete")
#
#         if test_goal(state.config) == True:
#             print("Nodes_expanded: ")
#             print(nodes_expanded)
#             print("max_search depth: ")
#             print(max_search_depth)
#             print("search_depth")
#             print(search_depth)
#             print("successfully completed")
#             return
#
#         #get the neighbors in ULDR order and add to frontier if not already in frontier or in explored set
#         for child in children:
#             print("child.config")
#             print(child.config)
#
#             if (child not in frontierSet) or (child not in explored):
#                 print(child.config)
#                 print("direction of child")
#                 print(child.action)
#                 frontier.put(child)
#                 # frontierSet.add(child.config)
#                 frontierSet.add(child)
#                 # child.parent = state
#                 # max_depth =
#
#         max_search_depth += 1
#
#         # path_to_goal = []
#
#     #max_depth: use self.cost
#
#
#     print("not done")
#     return
#
#     pass

#
# def bfs_search(initial_state):
#     """BFS search"""
#     ### STUDENT CODE GOES HERE ###
#
#     # print(Q.Queue(initial_state))
#
#     ##create frontier and set of explored states
#     # frontier = Q.Queue(initial_state)
#     frontier = Q.Queue()
#     frontier.put(initial_state)
#
#     frontierSet = set()
#     frontierSet.add(initial_state)
#
#     explored = set()
#
#
#     nodes_expanded = 0
#     search_depth = 0
#     ## search depth calculated with final path
#     max_search_depth = 0
#     path_to_goal = []
#
#     # max_search_depth = initial_state.cost
#     #path_to_goal = []
#     # cost_of_path = 0
#     # cost_of_path = path_to_goal.len()
#
#     #frontier set has all nodes visited
#
#     #if the frontier is not empty, then dequeue from the head of the queue
#     #the item dequeued from the queue is added to the explored set
#
#     #### fix the below line
#     while frontier != None:
#         ##remove the state from the frontier set also
#         print("entered")
#
#         state = frontier.get()
#         explored.add(state)
#         print("state.config: ")
#         print(state.config)
#         print("state")
#         print(state)
#         # # frontierSet.remove(state.config)
#         frontierSet.remove(state)
#         # nodes_expanded += 1
#
#
#         if test_goal(state.config) == True:
#             print("Nodes_expanded: ")
#             print(nodes_expanded)
#             print("max_search depth: ")
#             print(max_search_depth)
#             print("search_depth")
#             print(search_depth)
#             print("successfully completed")
#
#             while (state != initial_state):
#                 # print("parent")
#                 # print(state.parent)
#                 # print("direction")
#                 # print(state.action)
#                 path_to_goal.append(state.action)
#
#                 state = state.parent
#
#             path_to_goal.reverse()
#             print(path_to_goal)
#
#             search_depth = len(path_to_goal)
#
#             print("search_depth")
#             print(search_depth)
#
#             return
#
#         # nodes_expanded += 1
#         children = state.expand()
#         print("expand done")
#         # print(children)
#         nodes_expanded += 1
#
#         print("node expanded")
#         print(state.config)
#         #add the state's config
#         # explored.add(state.config)
#         # explored.add(state)
#
#         #get the neighbors in ULDR order and add to frontier if not already in frontier or in explored set
#         for child in children:
#             # print("child.config")
#             # print(child.config)
#             ######### child is a PuzzleState and child.config is a list
#             # print("children[0]")
#             # print(children[0])
#             # ######### children[0] is a puzzle state
#             # print("children[0].config")
#             # print(children[0].config)
#             ######## children[0].config is the config of the child state at index one
#             # return
#             # if (child.config not in frontierSet) or (child.config not in explored):
#             if child and (child not in frontierSet) or (child not in explored):
#                 # print(child.config)
#                 # print("direction of child")
#                 # print(child.action)
#                 ####################### Initialize puzzle state with childs info and put that into frontier
#                 frontier.put(child)
#                 # frontierSet.add(child.config)
#                 frontierSet.add(child)
#
#         max_search_depth += 1
#
#         # path_to_goal = []
#
#     #max_depth: use self.cost
#
#
#     print("not done")
#     return
#
#     pass
#
#
# def dfs_search(initial_state):
#     """DFS search"""
#     ### STUDENT CODE GOES HERE ###
#
#     frontier = []
#     frontier.append(initial_state)
#
#     frontierSet = set()
#     frontierSet.add(initial_state)
#
#     explored = set()
#
#     print("frontier")
#     print(frontier)
#
#     print("frontier length")
#     print(len(frontier))
#
#     nodes_expanded = 0
#     path_to_goal = []
#     search_depth = 0
#
#     while frontier:
#         print("entered")
#         state = frontier.pop()
#         frontierSet.remove(state)
#
#         print("state.config: ")
#         print(state.config)
#         print("state")
#         print(state)
#
#         if test_goal(state.config) == True:
#             print("Nodes_expanded: ")
#             print(nodes_expanded)
#             print("successfully completed")
#
#             while (state != initial_state):
#                 # print("parent")
#                 # print(state.parent)
#                 # print("direction")
#                 # print(state.action)
#                 path_to_goal.append(state.action)
#
#                 state = state.parent
#
#             path_to_goal.reverse()
#             print(path_to_goal)
#
#             search_depth = len(path_to_goal)
#             print("search_depth")
#             print(search_depth)
#             return
#
#         children = state.expand()
#         explored.add(tuple(state.config))
#         nodes_expanded += 1
#         print("nodes_expanded")
#         print(nodes_expanded)
#
#         children.reverse()
#
#         for child in children:
#             if child and (child not in frontierSet) and (tuple(child.config) not in explored):
#                 print("child.config")
#                 print(child.config)
#
#                 frontier.append(child)
#                 frontierSet.add(child)
#
#                 print(child.config)
#                 print("direction of child")
#                 print(child.action)
#
#     print("not done")
#     return
#
#     pass
#
#
# def dfs_search(initial_state):
#     """DFS search"""
#     ### STUDENT CODE GOES HERE ###
#
#     frontier = []
#     frontier.append(initial_state)
#
#     frontierSet = set()
#     frontierSet.add(initial_state)
#
#     explored = set()
#
#     print("frontier")
#     print(frontier)
#
#     print("frontier length")
#     print(len(frontier))
#
#     nodes_expanded = 0
#     path_to_goal = []
#     search_depth = 0
#
#     while frontier:
#         print("entered")
#         state = frontier.pop()
#         frontierSet.remove(state)
#
#         print("state.config: ")
#         print(state.config)
#         print("state")
#         print(state)
#
#         if test_goal(state.config) == True:
#             print("Nodes_expanded: ")
#             print(nodes_expanded)
#             print("successfully completed")
#
#             while (state != initial_state):
#                 # print("parent")
#                 # print(state.parent)
#                 # print("direction")
#                 # print(state.action)
#                 path_to_goal.append(state.action)
#
#                 state = state.parent
#
#             path_to_goal.reverse()
#             print(path_to_goal)
#
#             search_depth = len(path_to_goal)
#             print("search_depth")
#             print(search_depth)
#             return
#
#         children = state.expand()
#         explored.add(tuple(state.config))
#         nodes_expanded += 1
#         print("nodes_expanded")
#         print(nodes_expanded)
#
#         children.reverse()
#
#         for child in children:
#             if child and (child not in frontierSet) and (tuple(child.config) not in explored):
#                 print("child.config")
#                 print(child.config)
#
#                 frontier.append(child)
#                 frontierSet.add(child)
#
#                 print(child.config)
#                 print("direction of child")
#                 print(child.action)
#
#     print("not done")
#     return
#
#     pass
#
#
#
# def bfs_search(initial_state):
#     """BFS search"""
#     ### STUDENT CODE GOES HERE ###
#
#     # print(Q.Queue(initial_state))
#
#     ##create frontier and set of explored states
#     # frontier = Q.Queue(initial_state)
#     frontier = Q.Queue()
#     frontier.put(initial_state)
#
#     frontierSet = set()
#     frontierSet.add(tuple(initial_state.config))
#
#     explored = set()
#
#
#     nodes_expanded = 0
#     search_depth = 0
#     ## search depth calculated with final path
#     max_search_depth = 0
#     path_to_goal = []
#
#     # max_search_depth = initial_state.cost
#     #path_to_goal = []
#     # cost_of_path = 0
#     # cost_of_path = path_to_goal.len()
#
#     #frontier set has all nodes visited
#
#     #if the frontier is not empty, then dequeue from the head of the queue
#     #the item dequeued from the queue is added to the explored set
#
#     #### fix the below line
#     while frontier != None:
#         ##remove the state from the frontier set also
#         print("entered")
#
#         state = frontier.get()
#         explored.add(tuple(state.config))
#         print("state.config: ")
#         print(state.config)
#         print("state")
#         print(state)
#         # # frontierSet.remove(state)
#         frontierSet.remove(tuple(state.config))
#         # frontierSet.remove(tuple(state.config))
#         # nodes_expanded += 1
#
#
#         if test_goal(state.config) == True:
#             print("Nodes_expanded: ")
#             print(nodes_expanded)
#             print("max_search depth: ")
#             print(max_search_depth)
#
#             while (state != initial_state):
#                 # print("parent")
#                 # print(state.parent)
#                 # print("direction")
#                 # print(state.action)
#                 path_to_goal.append(state.action)
#
#                 state = state.parent
#
#             path_to_goal.reverse()
#             print(path_to_goal)
#
#             search_depth = len(path_to_goal)
#
#             print("search_depth")
#             print(search_depth)
#
#             return
#
#         # nodes_expanded += 1
#         children = state.expand()
#         print("expand done")
#         # print(children)
#         nodes_expanded += 1
#
#         print("node expanded")
#         print(state.config)
#         #add the state's config
#         # explored.add(state.config)
#         # explored.add(state)
#
#         #get the neighbors in ULDR order and add to frontier if not already in frontier or in explored set
#         for child in children:
#             # print("child.config")
#             # print(child.config)
#             ######### child is a PuzzleState and child.config is a list
#             # print("children[0]")
#             # print(children[0])
#             # ######### children[0] is a puzzle state
#             # print("children[0].config")
#             # print(children[0].config)
#             ######## children[0].config is the config of the child state at index one
#             # return
#             # if (child.config not in frontierSet) or (child.config not in explored):
#             if child and (tuple(child.config) not in frontierSet) and (tuple(child.config) not in explored):
#                 # print(child.config)
#                 # print("direction of child")
#                 # print(child.action)
#                 ####################### Initialize puzzle state with childs info and put that into frontier
#                 frontier.put(child)
#                 # frontierSet.add(child)
#                 # frontierSet.add(child.config)
#                 frontierSet.add(tuple(child.config))
#
#         max_search_depth += 1
#
#         # path_to_goal = []
#
#     #max_depth: use self.cost
#
#
#     print("not done")
#     return
#
#     pass



# from __future__ import division
# from __future__ import print_function
#
# import sys
# import math
# import time
# import queue as Q
#
# frontier = Q.PriorityQueue()
#
# frontier.put([1,3,2])
# frontier.put([1,2,3])
# frontier.put([1,2])
# frontier.put([3])
# frontier.put([4,3])
#
# state= frontier.get()
# print(state)

##sort by keys
# frontierDict = {'[1,2,3]': 4, '[3,2,1]': 2, '[2,1,3]': 5, '[2,3,1]': 1}
# print("original Dict")
# print(frontierDict)
#
# sorted_keys = list(frontierDict.keys())
# sorted_keys.sort()
#
# sortedDict = {i: frontierDict[i] for i in sorted_keys}
#
# frontierDict = sortedDict
#
# print("sorted Dict")
# print(frontierDict)

# frontierDict = {'[1,2,3]': 4, '[3,2,1]': 2, '[2,1,3]': 5, '[2,3,1]': 1}
# print("original Dict")
# print(frontierDict)
#
# sorted_values = {k: v for k, v in sorted(frontierDict.items(), key=lambda item: item[1])}
# frontierDict = sorted_values
#
# print("sorted Dict")
# print(frontierDict)

x = 2//3
y = 5//3

print(x)
print(y)

