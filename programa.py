
dt: float = 0.05
simulationDuration: float = 1

numberOfSteps: int = int(simulationDuration / dt)

for i in range(numberOfSteps):
    print(i * dt, ' time has passed')
    print('currently we are executing step : ', i)