
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


def run_fuzzy_system(temperature):

    temp = ctrl.Antecedent(
        np.arange(0, 41, 1), "temperature"
    )

    fan = ctrl.Consequent(
        np.arange(0, 101, 1), "fan_speed"
    )

    # Membership functions
    temp["low"] = fuzz.trimf(temp.universe, [0, 0, 20])
    temp["medium"] = fuzz.trimf(temp.universe, [10, 20, 30])
    temp["high"] = fuzz.trimf(temp.universe, [20, 40, 40])

    fan["slow"] = fuzz.trimf(fan.universe, [0, 0, 50])
    fan["normal"] = fuzz.trimf(fan.universe, [25, 50, 75])
    fan["fast"] = fuzz.trimf(fan.universe, [50, 100, 100])

    # Fuzzy rules
    rule1 = ctrl.Rule(temp["low"], fan["slow"])
    rule2 = ctrl.Rule(temp["medium"], fan["normal"])
    rule3 = ctrl.Rule(temp["high"], fan["fast"])

    system = ctrl.ControlSystem([
        rule1, rule2, rule3
    ])

    simulation = ctrl.ControlSystemSimulation(system)

    simulation.input["temperature"] = temperature
    simulation.compute()

    speed = simulation.output["fan_speed"]

    print("\nFUZZY DECISION SYSTEM")
    print("Temperature:", temperature)
    print("Recommended Fan Speed:", round(speed, 2), "%")

    if speed < 35:
        print("Decision: Slow")
    elif speed < 65:
        print("Decision: Normal")
    else:
        print("Decision: Fast")

    temp.view()
    fan.view(sim=simulation)

    import matplotlib.pyplot as plt
    plt.show()


def fuzzy_set_operations():

    A = np.array([0.2, 0.5, 0.8])
    B = np.array([0.6, 0.4, 0.3])

    print("\nFUZZY SET OPERATIONS")

    print("Set A:", A)
    print("Set B:", B)

    print("Union:", np.maximum(A, B))
    print("Intersection:", np.minimum(A, B))
    print("Complement of A:", 1 - A)

    print(
        "Aggregation:",
        (np.maximum(A, B) + np.minimum(A, B)) / 2
    )


if __name__ == "__main__":

    try:
        temperature = float(
            input("Enter temperature (0-40): ")
        )

        if not 0 <= temperature <= 40:
            print("Temperature must be between 0 and 40.")
        else:
            fuzzy_set_operations()
            run_fuzzy_system(temperature)

    except ValueError:
        print("Please enter a valid number.")
