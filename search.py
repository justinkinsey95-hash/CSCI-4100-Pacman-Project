# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
#
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

from abc import abstractmethod
from typing import Optional

import util
from util import PriorityQueue


class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    @abstractmethod
    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    @abstractmethod
    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    @abstractmethod
    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    @abstractmethod
    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions

    s = Directions.SOUTH
    w = Directions.WEST
    return [s, s, w, s, w, w, s, w]




def depthFirstSearch(problem: SearchProblem) -> Optional[list]:
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"

    # state = coordinate of where pacman is
    # successor = where pacman could go next + action + step cost
    # node = tuple of current coordinate + list of actions to get to the node from start

    # create containers
    fringe = util.Stack() # holds node as a tuple; node has state (tuple coords) and path actions as a list
    visited = set()       # holds connected state paths

    # create start state and push it
    node = (problem.getStartState(), [])
    fringe.push(node)

    # this Stack implementation needs the isEmpty() method
    while not fringe.isEmpty():
        # pop start state, goal test, add to visited
        front = fringe.pop()  # tuple(coords, path[])  state = [0]   path =[1]

        # check visited
        if front[0] in visited:
            continue

        if problem.isGoalState(front[0]):
            return front[1]
        visited.add(front[0])

        # get children from popped node (front)
        children = problem.getSuccessors(front[0])

        # add children to fringe (maybe these should be added in specific order?)
        for child in children:
            complete_path = front[1] + [child[1]]
            fringe.push((child[0],complete_path))

    return None


def breadthFirstSearch(problem: SearchProblem) -> Optional[list]:
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    # Queue() for the fringe
    # push, pop, and is of type list
    # queue ensures each layer is searched before starting the next layer

    # state = coordinate of where pacman is
    # successor = where pacman could go next + action + step cost
    # node = tuple of current coordinate + list of actions to get to the node from start

    # create containers
    fringe = util.Queue()  # holds node as a tuple; node has state (tuple coords) and path actions as a list
    visited = set()  # holds connected state paths

    # create start state and push it
    node = (problem.getStartState(), [])
    fringe.push(node)

    # fringe is a queue
    while not fringe.isEmpty():
        # pop start state, goal test, add to visited
        front = fringe.pop()  # tuple(coords, path[])  state = [0]   path =[1]

        # check visited
        if front[0] in visited:
            continue

        if problem.isGoalState(front[0]):
            return front[1]
        visited.add(front[0])

        # get children from popped node (front)
        children = problem.getSuccessors(front[0])

        # add children to fringe (maybe these should be added in specific order?)
        for child in children:
            complete_path = front[1] + [child[1]]
            fringe.push((child[0], complete_path))

    return None

def uniformCostSearch(problem: SearchProblem) -> Optional[list]:
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    # agents and cost functions provided
    # priorityQueue for the fringe
    # push, pop, and "update"
    # update will handle updating the fringe for me so maybe call it after each insert
    # cost = front[2]
    # this algorithm required updated the node object creation to include cost

    # create containers and get first node from start state
    fringe = PriorityQueue()
    visited = set()
    node = (problem.getStartState(), [], 0)

    # push start state to begin search
    fringe.push(node, node[2])

    while not fringe.isEmpty():
        front = fringe.pop()   # state = front[0]     path = front[1]
        if front[0] in visited: # skip visited nodes
            continue

        # check for goal state
        if problem.isGoalState(front[0]):
            return front[1] # list of actions from start -> goal state

        # add to visited
        visited.add(front[0])

        # get children to add to fringe
        children = problem.getSuccessors(front[0])
        for child in children:
            # cost = child[2]
            # node = (coords, [path[]], cost int)
            complete_path = front[1] + [child[1]]
            updated_cost = front[2] + child[2]
            reconstrcuted_child_node = (child[0], complete_path, updated_cost)
            fringe.push(reconstrcuted_child_node, updated_cost)

    return None


def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0


def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> Optional[list]:
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    # A* takes a heuristic argument
    # heuristics take 2 arguments: the current state and the searchproblem
    # f(n) = g(n) + h(n)
    # priority = new_cumulative_cost + heuristic(child[0], problem)
    # only when the goal is dequeued is when it stops.
    # create function to pass to newer queue data structure
    # A* heuristic is passed from the terminal command; code should be for generic "heuristic"

    # calculates the f(n) value for A* that order the heap in the background
    def personalHeuristic(node):
        g = node[2]
        h = heuristic(node[0], problem) #
        return g + h

    # create containers
    fringe = util.PriorityQueueWithFunction(personalHeuristic)
    visited = set()

    # create first node
    node = (problem.getStartState(), [], 0)

    # push initial node to queue (heap underneath)
    fringe.push(node)


    while not fringe.isEmpty():
        front = fringe.pop()

        # check for visited state
        if front[0] in visited:
            continue

        # check for goal state immediately
        if problem.isGoalState(front[0]):
            return front[1]  # list of actions from start -> goal state

        # add to visited
        visited.add(front[0])

        # get children
        children = problem.getSuccessors(front[0])
        for child in children:
            # need to pass personalHeuristic when push()
            complete_path = front[1] + [child[1]]
            updated_cost = front[2] + child[2]
            reconstructed_child_node = (child[0], complete_path, updated_cost)
            fringe.push(reconstructed_child_node)

    return None



# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
