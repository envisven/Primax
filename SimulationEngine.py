from Config import Config
from SimulationState import SimulationState


class SimulationEngine:
    """
    determines how the state of the simulation evolves over time
    """

    def __init__(self, config : Config, state : SimulationState):
        self.config = config
        self.state = state


    def step(self):
        self.state.currentStep += 1
        self.state.currentTime = self.state.currentStep * self.config.dt
