
import numpy as np
import matplotlib.pyplot as plt
plt.style.use("dark_background")
import copy

##np.random.seed(44)


# ==========================================
# DATASET
# ==========================================

x = np.random.random([100, 3])

x[:, 2] = (
    np.sqrt((x[:, 0] - 0.5)**2 + (x[:, 1] - 0.5)**2) > 0.3
) * 1


# ==========================================
# NEURON
# ==========================================

class Neuron:
    def __init__(self, x, c = 0):
        self.wheights = np.random.randn(x)
        self.bias = np.random.randn()*0.1
        self.final = 0

    def run(self, data):
        total = np.sum(self.wheights * data)
        total+=self.bias
        return max(total,0)

    def mutate(self, LR):
        self.wheights += np.random.randn(*self.wheights.shape) * LR
        self.bias += np.random.randn() * LR


# ==========================================
# AGENT
# ==========================================

class Agent:
    def __init__(self, inshape, n):
        self.hidden = []
        for i in range(n):
            self.hidden.append(Neuron(inshape))

        self.out = Neuron(n)
        self.out.final=1

    def run(self, input):
        temp = []

        for i in self.hidden:
            temp.append(i.run(input))

        return self.out.run(np.array(temp))

    def mutate(self, LR):
        self.hidden[np.random.randint(0, len(self.hidden))].mutate(LR)
        self.out.mutate(LR)


# ==========================================
# EVALUATION
# ==========================================

def evaluate(agent):
    score = 0

    for i in range(x.shape[0]):
        score += np.clip(1 - (agent.run(x[i, :2]) - x[i, 2])**2, 0, 1)

    return score / x.shape[0]


# ==========================================
# VISUALIZATION GRID
# ==========================================

grid = np.linspace(0, 1, 10)
gx, gy = np.meshgrid(grid, grid)

points = np.column_stack((gx.ravel(), gy.ravel()))


# ==========================================
# TRAINING
# ==========================================

agent = Agent(2, 30)

  

score = evaluate(agent)

GENERATIONS = 1000
PLOT_EVERY = 1
LEARNING_RATE = 0.01

plt.ion()

fig, ax = plt.subplots(figsize=(7, 7))

for generation in range(GENERATIONS):

    # Create mutated copy
    agentc = copy.deepcopy(agent)
    agentc.mutate(LEARNING_RATE)

    # Evaluate candidate
    scorec = evaluate(agentc)

    # Accept better candidates or probabilistically
    # accept worse ones
    if scorec > score or ( np.random.random() < (scorec/score)*0.3 ):
        agent = agentc
        score = scorec

  

    

    # Update visualization
    if generation % PLOT_EVERY == 0:

        predictions = np.array([
            agent.run(p) for p in points
        ]).reshape(gx.shape)

        ax.clear()

        ax.contour(
            gx, gy, predictions,
            levels=np.linspace(0, 1, 11),
            cmap="coolwarm",
            vmin=0,
            vmax=1
        )

        ax.scatter(
            x[:, 0], x[:, 1],
            c=x[:, 2],
            cmap="coolwarm",
            edgecolors="black",
            s=25
        )


        ax.set_title(
            f"Generation: {generation} | Score: {score:.4f}"
        )

        plt.pause(0.01)

    print(generation, score)


# ==========================================
# FINISH
# ==========================================

plt.ioff()
plt.show()

