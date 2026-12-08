import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Define input and output variables
temp = ctrl.Antecedent(np.arange(0, 51, 1), 'temperature')
humidity = ctrl.Antecedent(np.arange(0, 101, 1), 'humidity')
fan = ctrl.Consequent(np.arange(0, 101, 1), 'fan')

# Membership functions
temp['low'] = fuzz.trimf(temp.universe, [0, 0, 25])
temp['medium'] = fuzz.trimf(temp.universe, [15, 25, 40])
temp['high'] = fuzz.trimf(temp.universe, [30, 50, 50])

humidity['low'] = fuzz.trimf(humidity.universe, [0, 0, 50])
humidity['medium'] = fuzz.trimf(humidity.universe, [25, 50, 75])
humidity['high'] = fuzz.trimf(humidity.universe, [50, 100, 100])

fan['slow'] = fuzz.trimf(fan.universe, [0, 0, 50])
fan['medium'] = fuzz.trimf(fan.universe, [25, 50, 75])
fan['fast'] = fuzz.trimf(fan.universe, [50, 100, 100])

# Fuzzy rules
r1 = ctrl.Rule(temp['low'] & humidity['low'], fan['slow'])
r2 = ctrl.Rule(temp['medium'] & humidity['medium'], fan['medium'])
r3 = ctrl.Rule(temp['high'], fan['fast'])
r4 = ctrl.Rule(humidity['high'] & temp['medium'], fan['fast'])

# Create controller
system = ctrl.ControlSystem([r1, r2, r3, r4])
simulation = ctrl.ControlSystemSimulation(system)

# Get input
simulation.input['temperature'] = float(input("Enter temperature: "))
simulation.input['humidity'] = float(input("Enter humidity: "))

# Calculate output
simulation.compute()

print("Fan Speed:", round(simulation.output['fan'], 2), "%")

# Visualization
temp.view()
humidity.view()
fan.view(sim=simulation)
plt.show()
