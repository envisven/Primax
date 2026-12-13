

from Config import Config


class Program:
    """
    Roles of this class:
    1)define simulation parameters
    2)execute simulation
    """
    def __init__(self):
        self.config = Config()
        """
        we define the simulations parameters
        """

    def run(self):
        numberOfSteps: int = int(self.config.simulationDuration / self.config.dt)

        for i in range(numberOfSteps):
            print(i * self.config.dt, ' time has passed')
            print('currently we are executing step : ', i)


if __name__ == "__main__":
    program = Program()
    program.run()