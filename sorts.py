import matplotlib.pyplot as plt
import matplotlib.animation as animation

def bubble_sort_animation(data):
    n = len(data)
    fig, ax = plt.subplots()
    ax.bar(range(len(data)), data, color='b')
    plt.title("Bubble Sort")

    def update_fig(i):
        for j in range(n-i-1):
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]
                ax.clear()
                ax.bar(range(len(data)), data, color='b')
                plt.title("Bubble Sort")

    ani = animation.FuncAnimation(fig, update_fig, range(n-1), repeat=False)
    plt.show()

def selection_sort_animation(data):
    n = len(data)
    fig, ax = plt.subplots()
    ax.bar(range(len(data)), data, color='g')
    plt.title("Selection Sort")

    def update_fig(i):
        min_idx = i
        for j in range(i+1, n):
            if data[j] < data[min_idx]:
                min_idx = j
        data[i], data[min_idx] = data[min_idx], data[i]
        ax.clear()
        ax.bar(range(len(data)), data, color='g')
        plt.title("Selection Sort")

    ani = animation.FuncAnimation(fig, update_fig, range(n-1), repeat=False)
    plt.show()

def insertion_sort_animation(data):
    fig, ax = plt.subplots()
    ax.bar(range(len(data)), data, color='r')
    plt.title("Insertion Sort")

    def update_fig(i):
        if i == 0:
            return
        j = i
        while j > 0 and data[j] < data[j-1]:
            data[j], data[j-1] = data[j-1], data[j]
            j -= 1
        ax.clear()
        ax.bar(range(len(data)), data, color='r')
        plt.title("Insertion Sort")

    ani = animation.FuncAnimation(fig, update_fig, range(1, len(data)), repeat=False)
    plt.show()

# Get user input for the list of numbers
user_input = input("Enter a list of numbers separated by spaces: ")
data = [int(x) for x in user_input.split()]

# Get user input for which sorting algorithm to animate
sort_choice = input("Enter the sorting algorithm (bubble/selection/insertion): ")

if sort_choice == "bubble":
    bubble_sort_animation(data.copy())
elif sort_choice == "selection":
    selection_sort_animation(data.copy())
elif sort_choice == "insertion":
    insertion_sort_animation(data.copy())
else:
    print("Invalid input. Please enter 'bubble', 'selection', or 'insertion'.")
plt.show()
