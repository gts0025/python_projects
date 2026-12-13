
import numpy as np
import matplotlib.pyplot as plt
import copy

plt.style.use("dark_background")

# ==========================================
# DATASET
# ==========================================

x = np.random.random([100, 3])

x[:, 2] = (
    np.sqrt((x[:, 0] - 0.5)**2 + (x[:, 1] - 0.5)**2) > 0.3
) * 1


# ==========================================
# AGENT
# ==========================================

class Agent:
    def __init__(self, inshape, n):
        self.inshape = inshape
        self.n = n

        self.hidden = np.random.randn(inshape, n)
        self.hiddeBias = np.random.randn(n) * 0.1

        self.out = np.random.randn(n)
        self.outBias = np.random.randn() * 0.1

    def srun(self, input): # single dot classification
        temp = np.clip(
            input @ self.hidden + self.hiddeBias,
            0,
            None
        )

        output = np.clip(
            temp @ self.out + self.outBias,
            0,
            1
        )

        return output

    def brun(self, input): # batch run
        temp = np.clip(
            input @ self.hidden + self.hiddeBias,
            0,
            None
        )

        output = np.clip(
            temp @ self.out + self.outBias,
            0,
            1
        )
        return output


    def mutate(self, LR):
        self.hidden += np.random.randn(*self.hidden.shape) * LR
        self.hiddeBias += np.random.randn(*self.hiddeBias.shape) * LR

        self.out += np.random.randn(*self.out.shape) * LR
        self.outBias += np.random.randn() * LR


# ==========================================
# EVALUATION
# ==========================================

def evaluate(agent):
    predictions = agent.brun(x[:,:2])


    return 1 - np.mean((predictions - x[:, 2])**2)


# ==========================================
# VISUALIZATION
# ==========================================

grid = np.linspace(0, 1, 100)
gx, gy = np.meshgrid(grid, grid)

points = np.column_stack((gx.ravel(), gy.ravel()))


# ==========================================
# TRAINING
# ==========================================

agent = Agent(2, 100)
score = evaluate(agent)

GENERATIONS = 10000
PLOT_EVERY = 100
LEARNING_RATE = 0.01

plt.ion()
fig, ax = plt.subplots(figsize=(7, 7))

for generation in range(GENERATIONS):

    agentc = copy.deepcopy(agent)
    agentc.mutate(LEARNING_RATE)

    scorec = evaluate(agentc)

    if scorec > score or (
        np.random.random() < (scorec / score) * 0.1
    ):
        agent = agentc
        score = scorec

    if generation % PLOT_EVERY == 0:
        print(generation, score)

        predictions = agent.brun(points).reshape(gx.shape)

        ax.clear()

        ax.contourf(
            gx, gy, predictions,
            levels=np.linspace(0, 1, 10),
            cmap="inferno",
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

  
    
print("\nHIDDEN WEIGHTS:")
print(agent.hidden)

print("\nHIDDEN BIASES:")
print(agent.hiddeBias)

print("\nOUTPUT WEIGHTS:")
print(agent.out)

print("\nOUTPUT BIAS:")
print(agent.outBias)

plt.ioff()
plt.show()
