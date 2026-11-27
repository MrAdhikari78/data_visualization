import matplotlib.pyplot as plt
from random_walk import RandomWalk

plt.style.use("classic")

while True:
    rw = RandomWalk(50_000)
    rw.fill_walk()

    fig, ax = plt.subplots(figsize=(15, 9), dpi=100)
    point_numbers = range(rw.num_points)
    ax.scatter(
        rw.x_values,
        rw.y_values,
        c=point_numbers,
        cmap=plt.cm.Blues,
        edgecolors="none",
        s=1,
    )
    ax.scatter(0, 0, c="green", edgecolors="none", s=100)

    '''Plotting specific milestone points in the random walk. Uncomment the following lines to visualize them.'''
    # ax.scatter(rw.x_values[5000], rw.y_values[5000], c="blue", edgecolors="none", s=100)
    # ax.scatter(rw.x_values[10000], rw.y_values[10000], c="purple", edgecolors="none", s=100)
    # ax.scatter(rw.x_values[20000], rw.y_values[20000], c="yellow", edgecolors="none", s=100)
    # ax.scatter(rw.x_values[40000], rw.y_values[40000], c="orange", edgecolors="none", s=100)
    ax.scatter(
        rw.x_values[-1],
        rw.y_values[-1],
        c="red",
        edgecolors="none",
        s=100,
    )
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    plt.show()
    plt.close(fig)

    keep_running = input("Make another walk? (y/n): ")
    if keep_running.lower() == "n":
        break
