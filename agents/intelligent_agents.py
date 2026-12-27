
import random


class SimpleReflexAgent:

    def act(self, location, environment):
        if environment[location] == "Dirty":
            return "Clean"

        return "Move"


class GoalBasedAgent:

    def __init__(self):
        self.goal = "All rooms clean"

    def act(self, environment):
        for room, condition in environment.items():
            if condition == "Dirty":
                return f"Move to {room} and Clean"

        return "Goal Achieved: All rooms are clean"


class LearningAgent:

    def __init__(self):
        self.knowledge = {
            "Clean": 0,
            "Dirty": 0
        }

    def act(self, location, environment):
        condition = environment[location]

        self.knowledge[condition] += 1

        if condition == "Dirty":
            return "Clean"

        return "Move"

    def show_learning(self):
        print("Agent Knowledge:", self.knowledge)


def run_agents():

    environment = {
        "A": "Dirty",
        "B": "Clean",
        "C": "Dirty",
        "D": "Clean"
    }

    print("Initial Environment:", environment)

    reflex = SimpleReflexAgent()
    goal_agent = GoalBasedAgent()
    learning = LearningAgent()

    print("\n--- Simple Reflex Agent ---")

    for room in environment:
        action = reflex.act(room, environment)
        print(room, ":", action)

        if action == "Clean":
            environment[room] = "Clean"

    print("\n--- Goal Based Agent ---")

    print(goal_agent.act(environment))

    print("\n--- Learning Agent ---")

    for room in environment:
        action = learning.act(room, environment)
        print(room, ":", action)

    learning.show_learning()

    print("\nFinal Environment:", environment)


if __name__ == "__main__":
    run_agents()
