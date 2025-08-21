import matplotlib.pyplot as plt
import sys
import subprocess

categories = ["ab", "as"]
alpha = [0.7, 0.75, 0.8, 0.84, 0.88, 0.92, 0.96]
alpha_index = [70, 75, 80, 84, 88, 92, 96]

sols = {"ab": {}, "as": {}, "full": {}}

time = {"ab": {}, "as": {}, "full": {}}

start = [0, 0, 255]
end = [255, 0, 0]

n_a = len(alpha)
color_arrays = []
for i in range(n_a + 1):
    arr = []
    for j in range(3):
        arr.append(int(start[j]*(n_a-i)/(n_a) + end[j]*(i)/(n_a)))
    color_arrays.append(arr)
colors = ['#%02x%02x%02x' %(a[0], a[1], a[2]) for a in color_arrays]

def str_to_index(alpha_str):
    return int(float(alpha_str)*100)

def read_file(name, dir):
    category = name.split(".")[0].split("-")[0]
    a = 0
    if category != "full":
        a = str_to_index(name.split("-")[1].strip(".txt"))
    
    file_sols = []

    with open(f"{dir}/{name}") as file:
        for line in file.readlines():
            if "[" in line:
                line_sols = line.split("[")[1].split("]")[0].split(",")
                for i in range(2):
                    line_sols[i] = int(line_sols[i])
                file_sols.append((line_sols[0], line_sols[1]))
            else:
                file_time = line.split(":")[2].split(" ")[0]
                time[category][a] = float(file_time)
    
    sols[category][a] = file_sols

if len(sys.argv) < 2:
    print("Uso: python compare.py [DIRECTORIO]")
    sys.exit()

dir = sys.argv[1]
subprocess.run(["mkdir", f"{dir}/img"])

read_file("full.txt", dir)

x_min = min(sols["full"][0], key=lambda item: item[0])[0]
x_max = max(sols["full"][0], key=lambda item: item[0])[0]
y_min = min(sols["full"][0], key=lambda item: item[1])[1]
y_max = max(sols["full"][0], key=lambda item: item[1])[1]


for cat in categories:
    for a in alpha_index:
        if a % 10 == 0:
            a = a // 10
        read_file(f"{cat}-0.{a}.txt", dir)

plot_cats = []
for i in range(n_a + 1):
    plot_cats.append([])

for sol in sols["full"][0]:
    found = False
    for i, a in enumerate(alpha_index):
        if sol in sols["as"][a]:
            found = True
            plot_cats[i].append(sol)
            break
    
    if not found:
        plot_cats[-1].append(sol)

for i in range(n_a, -1, -1):
    x, y = zip(*plot_cats[i])
    plt.scatter(x, y, c=colors[i], s=10)

plt.savefig(f"{dir}/img/as-heat.png")

for a in alpha_index:
    plt.clf()
    xa = []
    ya = []
    xs = []
    ys = []

    for sol in sols["as"][a]:
        if sol in sols["ab"][a]:
            xa.append(sol[0])
            ya.append(sol[1])
        else:
            xs.append(sol[0])
            ys.append(sol[1])
    
    print(a, len(xa), len(xs))
    plt.scatter(xa, ya, c="blue", s=10)
    plt.scatter(xs, ys, c="red", s=10)
    plt.xlim(x_min, x_max)
    plt.ylim(y_min, y_max)
    plt.savefig(f"{dir}/img/comp-{a}.png")
