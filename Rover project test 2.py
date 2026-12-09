import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle


def check_terrain(terrain):
    """Make sure the terrain has 10 heights, each between 0 and 1."""
    if len(terrain) != 10:
        raise ValueError("Terrain must contain exactly 10 heights.")
    if min(terrain) < 0 or max(terrain) > 1:
        raise ValueError("Every height must be between 0 and 1.")


def get_terrain_from_user():
    """Keep asking until the user enters 10 valid heights."""
    while True:
        text = input("Enter 10 heights between 0 and 1, separated by commas: ")
        try:
            terrain = [float(value) for value in text.split(",")]
            check_terrain(terrain)
            return terrain
        except ValueError as error:
            print(f"Invalid input: {error} Please try again.")


def plot_terrain(ax, terrain):
    """Draw the terrain with straight lines between the points."""
    x = range(len(terrain))
    ax.fill_between(x, terrain, 0, color="lightgreen")
    ax.plot(x, terrain, color="saddlebrown", linewidth=2.5)
    ax.set_ylim(0, 1.2)
    ax.set_xlabel("Horizontal position")
    ax.set_ylabel("Terrain height")


def animate_rover(terrain):
    """Animate a rover moving left to right over the terrain."""
    fig, ax = plt.subplots(figsize=(9, 4.5))
    plot_terrain(ax, terrain)

    rover = Rectangle((0, 0), 0.4, 0.1, color="royalblue", zorder=5)
    ax.add_patch(rover)
    label = ax.text(0.02, 0.92, "", transform=ax.transAxes)

    x_path = np.linspace(0, len(terrain) - 1, 300)

    def update(i):
        x = x_path[i]
        y = np.interp(x, range(len(terrain)), terrain)   
        rover.set_xy((x - 0.2, y))                      
        label.set_text(f"Position: {x:.2f}   Terrain height: {y:.2f}")

    anim = FuncAnimation(fig, update, frames=len(x_path), interval=30)
    plt.show()


def main():
    terrain = get_terrain_from_user()
    animate_rover(terrain)


if __name__ == "__main__":
    main()