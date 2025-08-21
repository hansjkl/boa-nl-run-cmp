import subprocess
import sys

alpha = [0.7, 0.75, 0.8, 0.84, 0.88, 0.92, 0.96]

if len(sys.argv) < 4:
    print("Uso: python run.py [NOMBRE MAPA] [NODO INICIO] [NODO FIN]")
    sys.exit()

map_name = sys.argv[1]
start_node = sys.argv[2]
goal_node = sys.argv[3]

dir_name = f"{map_name}-{start_node}-{goal_node}"

subprocess.run(["mkdir", dir_name])
with open(f"{dir_name}/full.txt", "w") as output_file: 
    subprocess.run(
        ["./boa",
         f"Maps/{map_name}-road-d.txt",
         f"{start_node}",
         f"{goal_node}"],
        stdout=output_file)

for a in alpha:
    with open(f"{dir_name}/ab-{a}.txt", "w") as output_file:
        subprocess.run(
            ["./boa-ab",
             f"Maps/{map_name}-road-d.txt",
             f"{start_node}",
             f"{goal_node}", 
             f"{a}"],
            stdout=output_file)
    with open(f"{dir_name}/as-{a}.txt", "w") as output_file:
        subprocess.run(
            ["./boa-sqrt",
             f"Maps/{map_name}-road-d.txt",
             f"{start_node}",
             f"{goal_node}",
             f"{a}"],
             stdout=output_file)

