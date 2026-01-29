from __future__ import division
from __future__ import print_function

import sys
import math
import time
import queue as Q
import resource

## The Class that Represents the Puzzle
class PuzzleState(object):
    """
        The PuzzleState stores a board configuration and implements
        movement instructions to generate valid children.
    """

    def __init__(self, config, n, parent=None, action="Initial", cost=0):
        """
        :param config->List : Represents the n*n board, for e.g. [0,1,2,3,4,5,6,7,8] represents the goal state.
        :param n->int : Size of the board
        :param parent->PuzzleState
        :param action->string
        :param cost->int
        """
        if n * n != len(config) or n < 2:
            raise Exception("The length of config is not correct!")
        if set(config) != set(range(n * n)):
            raise Exception("Config contains invalid/duplicate entries : ", config)

        self.n = n
        self.cost = cost
        self.parent = parent
        self.action = action
        self.config = config
        self.children = []
        self.depth = 0

        self.blank_index = self.config.index(0)

    def display(self):
        """ Display this Puzzle state as a n*n board """
        for i in range(self.n):
            print(self.config[3 * i: 3 * (i + 1)])


    def __lt__(self, second_state):

        x = calculate_total_cost(self)
        y = calculate_total_cost(second_state)

        if x == y:
            a = 0
            b = 0

            if (self.action == "up"):
                a = 1
            elif (self.action == "down"):
                a = 2
            elif (self.action == "left"):
                a = 3
            elif (self.action == "right"):
                a = 4

            if (second_state.action == "up"):
                b = 1
            elif (second_state.action == "down"):
                b = 2
            elif (second_state.action == "left"):
                b = 3
            elif (second_state.action == "right"):
                b = 4

            if a == b:
                j = self.config
                k = second_state.config
                return j < k

            return a < b

        return x < y

    def move_up(self):
        """
        Moves the blank tile one row up.
        :return a PuzzleState with the new configuration
        """

        puzzle_state = PuzzleState(self.config.copy(), self.n, self, "up", self.cost+1)

        blank_index = puzzle_state.config.index(0)

        if blank_index >= puzzle_state.n:
            new_blank_index = blank_index - puzzle_state.n

            puzzle_state.config[blank_index], puzzle_state.config[new_blank_index] = puzzle_state.config[new_blank_index], puzzle_state.config[blank_index]

            puzzle_state.depth = self.depth + 1

            return puzzle_state

        else:
            return None

        pass

    def move_down(self):
        """
        Moves the blank tile one row down.
        :return a PuzzleState with the new configuration
        """

        puzzle_state = PuzzleState(self.config.copy(), self.n, self, "down", self.cost+1)

        blank_index = puzzle_state.config.index(0)

        if blank_index < ((puzzle_state.n * puzzle_state.n) - puzzle_state.n):

            new_blank_index = blank_index + puzzle_state.n

            puzzle_state.config[blank_index], puzzle_state.config[new_blank_index] = puzzle_state.config[new_blank_index], puzzle_state.config[blank_index]

            puzzle_state.depth = self.depth + 1

            return puzzle_state

        else:
            return None

        pass

    def move_left(self):
        """
        Moves the blank tile one column to the left.
        :return a PuzzleState with the new configuration
        """

        puzzle_state = PuzzleState(self.config.copy(), self.n, self, "left", self.cost+1)

        blank_index = puzzle_state.config.index(0)

        if blank_index % puzzle_state.n != 0:
            new_blank_index = blank_index - 1

            puzzle_state.config[blank_index], puzzle_state.config[new_blank_index] = puzzle_state.config[new_blank_index], puzzle_state.config[blank_index]

            puzzle_state.depth = self.depth + 1


            return puzzle_state

        else:
            return None

        pass

    def move_right(self):
        """
        Moves the blank tile one column to the right.
        :return a PuzzleState with the new configuration
        """

        puzzle_state = PuzzleState(self.config.copy(), self.n, self, "right", self.cost+1)

        blank_index = puzzle_state.config.index(0)

        if (blank_index % puzzle_state.n) != (puzzle_state.n - 1):
            new_blank_index = blank_index + 1

            puzzle_state.config[blank_index], puzzle_state.config[new_blank_index] = puzzle_state.config[new_blank_index], puzzle_state.config[blank_index]

            puzzle_state.depth = self.depth + 1

            return puzzle_state

        else:
            return None

        pass

    def expand(self):
        """ Generate the child nodes of this node """

        # Node has already been expanded
        if len(self.children) != 0:
            return self.children

        # Add child nodes in order of UDLR
        children = [
            self.move_up(),
            self.move_down(),
            self.move_left(),
            self.move_right()]

        # Compose self.children of all non-None children states
        self.children = [state for state in children if state is not None]
        return self.children

def writeOutput(nodes_expanded, search_depth, max_search_depth, path_to_goal, cost_of_path, running_time, max_ram_usage):
    file = open("../output.txt", "w")

    file.write("path_to_goal: ")
    file.write(str(path_to_goal))
    file.write("\n")
    file.write("cost_of_path: ")
    file.write(str(cost_of_path))
    file.write("\n")
    file.write("nodes_expanded: ")
    file.write(str(nodes_expanded))
    file.write("\n")
    file.write("search_depth: ")
    file.write(str(search_depth))
    file.write("\n")
    file.write("max_search_depth: ")
    file.write(str(max_search_depth))
    file.write("\n")
    file.write("running_time: ")
    file.write(str(running_time))
    file.write("\n")
    file.write("max_ram_usage: ")
    file.write(str(max_ram_usage))

    pass


def bfs_search(initial_state):
    """BFS search"""

    start_time = time.time()
    dfs_start_ram = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

    frontier = Q.Queue()
    frontier.put(initial_state)

    frontierSet = set()
    frontierSet.add(tuple(initial_state.config))

    explored = set()

    nodes_expanded = 0
    search_depth = 0
    max_search_depth = 0
    cost_of_path = 0
    path_to_goal = []

    while frontier != None:
        state = frontier.get()
        explored.add(tuple(state.config))
        frontierSet.remove(tuple(state.config))

        if test_goal(state.config) == True:
            end_time = time.time()
            running_time = end_time - start_time
            dfs_ram = (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss - dfs_start_ram)/(2**20)

            while (state != initial_state):
                path_to_goal.append(state.action)
                state = state.parent

            path_to_goal.reverse()

            search_depth = len(path_to_goal)
            cost_of_path = len(path_to_goal)

            writeOutput(nodes_expanded, search_depth, max_search_depth, path_to_goal, cost_of_path, running_time, dfs_ram)

            return

        children = state.expand()
        nodes_expanded += 1

        for child in children:

            if child and (tuple(child.config) not in frontierSet) and (tuple(child.config) not in explored):
                frontier.put(child)
                frontierSet.add(tuple(child.config))

                max_search_depth = max(max_search_depth, child.depth)

    return

    pass
#
#
def dfs_search(initial_state):
    """DFS search"""
    start_time = time.time()
    dfs_start_ram = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

    frontier = []
    frontier.append(initial_state)

    frontierSet = set()
    frontierSet.add(tuple(initial_state.config))

    explored = set()

    nodes_expanded = 0
    path_to_goal = []
    search_depth = 0
    cost_of_path = 0
    max_search_depth = 0

    while frontier:
        state = frontier.pop()
        explored.add(tuple(state.config))
        frontierSet.remove(tuple(state.config))

        if test_goal(state.config) == True:
            end_time = time.time()
            running_time = end_time - start_time
            dfs_ram = (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss - dfs_start_ram)/(2**20)

            while (state != initial_state):
                path_to_goal.append(state.action)
                state = state.parent

            path_to_goal.reverse()

            search_depth = len(path_to_goal)
            cost_of_path = len(path_to_goal)

            writeOutput(nodes_expanded, search_depth, max_search_depth, path_to_goal, cost_of_path, running_time, dfs_ram)

            return

        children = state.expand()
        nodes_expanded += 1

        children.reverse()

        for child in children:
            if child and (tuple(child.config) not in frontierSet) and (tuple(child.config) not in explored):
                frontier.append(child)
                frontierSet.add(tuple(child.config))

                max_search_depth = max(max_search_depth, child.depth)

    return

    pass


def A_star_search(initial_state):
    """A * search"""
    start_time = time.time()
    dfs_start_ram = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

    frontier = Q.PriorityQueue()

    in_cost = calculate_total_cost(initial_state)

    frontier.put((in_cost, initial_state))

    frontierSet = set()
    frontierSet.add(tuple(initial_state.config))

    explored = set()

    nodes_expanded = 0
    search_depth = 0
    cost_of_path = 0
    path_to_goal = []
    max_search_depth = 0

    while frontier != None:
        state_get = frontier.get()
        state = state_get[1]

        if (tuple(state.config) not in explored):
            explored.add(tuple(state.config))

        if ((tuple(state.config)) in frontierSet):
            frontierSet.remove(tuple(state.config))

        if test_goal(state.config) == True:
            end_time = time.time()
            running_time = end_time - start_time
            dfs_ram = (resource.getrusage(resource.RUSAGE_SELF).ru_maxrss - dfs_start_ram)/(2**20)

            while (state != initial_state):
                path_to_goal.append(state.action)
                state = state.parent

            path_to_goal.reverse()

            search_depth = len(path_to_goal)
            cost_of_path = len(path_to_goal)

            writeOutput(nodes_expanded, search_depth, max_search_depth, path_to_goal, cost_of_path, running_time, dfs_ram)

            return

        children = state.expand()
        nodes_expanded += 1

        for child in children:
            if child and (tuple(child.config) not in frontierSet) and (tuple(child.config) not in explored):

                child_cost = calculate_total_cost(child)

                frontier.put((child_cost, child))

                frontierSet.add(tuple(child.config))

                max_search_depth = max(max_search_depth, child.depth)

            elif (tuple(child.config) in frontierSet):
                original_cost = calculate_total_cost(child)
                original_parent = child.parent

                child.parent = state
                child_cost = calculate_total_cost(child)

                temp_frontier = Q.PriorityQueue()

                if child_cost < original_cost:
                    child.parent = state

                    while frontier != None:
                        temp = frontier.get()
                        if temp[0] == original_cost:
                            temp[0] = child_cost
                            temp_frontier.put(temp)
                        else:
                            temp_frontier.put(temp)

                    while temp_frontier:
                        new_temp = temp_frontier.get()
                        frontier.put(new_temp)

                elif child_cost > original_cost:
                    child.parent = original_parent

                max_search_depth = max(max_search_depth, child.depth)

    pass


def calculate_total_cost(state):
    """calculate the total estimated cost of a state"""

    # f(n) = g(n) + h(n)

    cost = 0

    cost = state.cost

    for i in state.config:
        x = calculate_manhattan_dist(i, state.config[i], state.n)
        cost += x

    return cost

    pass
#
#
def calculate_manhattan_dist(idx, value, n):
    """calculate the manhattan distance of a tile"""

    ### idx is the current position
    ### value is the goal position
    ### n is the size of the board

    currX = idx % n
    currY = idx//n

    goalX = value % n
    goalY= value//n

    manhattan_distance = abs((currX - goalX)) + abs((currY - goalY))

    return manhattan_distance

    pass


def test_goal(puzzle_state):
    """test the state is the goal state or not"""
    if puzzle_state == [0, 1, 2, 3, 4, 5, 6, 7, 8]:
        return True
    else:
        return False
    pass


# Main Function that reads in Input and Runs corresponding Algorithm
def main():
    search_mode = sys.argv[1].lower()
    begin_state = sys.argv[2].split(",")
    begin_state = list(map(int, begin_state))
    board_size = int(math.sqrt(len(begin_state)))
    hard_state = PuzzleState(begin_state, board_size)
    start_time = time.time()

    if search_mode == "bfs":
        bfs_search(hard_state)
    elif search_mode == "dfs":
        dfs_search(hard_state)
    elif search_mode == "ast":
        A_star_search(hard_state)
    else:
        print("Enter valid command arguments !")

    end_time = time.time()
    print("Program completed in %.3f second(s)" % (end_time - start_time))


if __name__ == '__main__':
    main()
