

from Config import Config
from SimulationState import SimulationState
from SimulationEngine import SimulationEngine
from World import World


class Program:
    """
    Roles of this class:
    1)define simulation parameters
    2)execute simulation
    """

    def __init__(self):

        self.config = Config()

        """we define the simulations parameters"""
        self.state = SimulationState(world=World(self.config.worldWidth, self.config.worldHeight))
        self.engine = SimulationEngine(self.config, self.state)

    def run(self):
        numberOfSteps: int = int(self.config.simulationDuration / self.config.dt)

        for i in range(numberOfSteps):
            self.engine.step()

            print(self.state.currentTime, "time has passed")
            print("Completed steps:", self.state.currentStep)

if __name__ == "__main__":
    program = Program()
    program.run()