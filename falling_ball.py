#note, chatgpt helped with generating portions of the code


import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#constants
g = 9.81
dt = 0.02
steps = 3000
damping = 0.995 #dependant on total friction, change to 1 if you want no energy loss and 0 if you want no energy at all

### surface function and its deivatices, change this to change to change the function, right now its at a bowl so it doesnt have an unstable equalibrium
def f(x, y):
    return 0.15 * (x**2 + y**2) + 0.8 * np.sin(x) * np.cos(y)

def dfdx(x, y):
    return 0.3 * x + 0.8 * np.cos(x) * np.cos(y)

def dfdy(x, y):
    return 0.3 * y - 0.8 * np.sin(x) * np.sin(y)


#place at the origin with a starting velocity of 0, and a z position of the function at f(0,0)

x = 0.0
y = 0.0
vx = 0.0
vy = 0.0

xs = [x]#keep track of position for plotting
ys = [y]
zs = [f(x, y)]

# ----------------------------
# Simulate motion
# ----------------------------
for _ in range(steps):
    acc_x= -g * dfdx(x, y) #accleration based on partials, and this is from the gradient of the function to find the direction of the slope and also the magnitude, and remember the gradient is fastest way to go up thus we multiply it by -g
    acc_y = -g * dfdy(x, y)

    vx += acc_x * dt #forward euler integration to estimate the velocity
    vy += acc_y * dt

    vx *= damping
    vy *= damping

    x += vx * dt #forward euler again but for position
    y += vy * dt
    z = f(x, y)

    xs.append(x) #updata position list for plotting and keeping track of the path
    ys.append(y)
    zs.append(z)

xs = np.array(xs)
ys = np.array(ys)
zs = np.array(zs)


xgrid = np.linspace(-6, 6, 150) # creaing the ticks for the axis and grid for plotting so its easier to see the balls position
ygrid = np.linspace(-6, 6, 150)
X, Y = np.meshgrid(xgrid, ygrid) #get each individual coord into a pair for the function
Z = f(X, Y)

#essentially the matplotlib code to create the visualiztion and animation
fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d') #ensure that it is a 3d plot

ax.plot_surface(X, Y, Z, alpha=0.6, rstride=2, cstride=2) #draw the surface and make it transparent based on alpha
path_line, = ax.plot([], [], [], linewidth=2) #trace it after the ball, but not plotting yet
ball, = ax.plot([], [], [], 'o', markersize=10) #plot the ball but not plotting yet

ax.set_xlim(-6, 6) #limits
ax.set_ylim(-6, 6)
ax.set_zlim(np.min(Z) - 1, np.max(Z) + 1) #limits just plugging in the x and y lims into the function

ax.set_xlabel("x") #lables
ax.set_ylabel("y")
ax.set_zlabel("z")
ax.set_title("Rolling a ball")

#actual animation code
def init():
    path_line.set_data([], [])
    path_line.set_3d_properties([]) #clear the path initially 
    ball.set_data([], [])
    ball.set_3d_properties([]) #remove the ball initially
    return path_line, ball

def update(frame):
    path_line.set_data(xs[:frame+1], ys[:frame+1]) #actually tracing the path now up to the balls position

    ball.set_data([xs[frame]], [ys[frame]]) #move the ball
    ball.set_3d_properties([zs[frame]])

    return path_line, ball

ani = FuncAnimation( #update the graph
    fig,
    update,
    frames=len(xs),
    init_func=init,
    interval=20,
    blit=False
)

plt.show()

#note, please keep in mind the ball is not actually rotating so there is no rotational energy as the ball is treated as a rigid point mass