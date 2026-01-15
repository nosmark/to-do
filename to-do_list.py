import csv
import os

while True:
    opt = int(input("choose option:\n 1 - create task\n 2 - remove task\n 3 - see all tasks\n 4 - exit\n"))

    if opt == 1:
        num = input("enter num of task: ")
        task = input("enter your task: ")
        with open("tasks.csv", 'a', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=["num", "task"])
            if os.path.getsize("tasks.csv") == 0:
                writer.writeheader()
            writer.writerow({"num": num, "task": task})

    elif opt == 2:

        def num_remover(r_num):
            tasks = []

            with open("tasks.csv", "r", newline='') as file:
                reader = csv.DictReader(file)
                for r in reader:
                    if int(r["num"]) != int(r_num):
                        tasks.append(r["task"])

            with open("tasks.csv", "w", newline='') as file:
                writer = csv.DictWriter(file, fieldnames=["num", "task"])
                writer.writeheader()

                for index, task_text in enumerate(tasks, start=1):
                    writer.writerow({"num": index, "task": task_text})

        num_remover(input("enter num of task to remove: "))

    elif opt == 3:
        num_tasks = []
        with open("tasks.csv", "r", newline='') as r_f:
            reader = csv.DictReader(r_f)
            for n_t in reader:
                num_tasks.append({"num": n_t["num"], "task": n_t["task"]})

        for result in num_tasks:
            print(result["num"], result["task"])
        
    elif opt == 4:
        break
    else:
        print("\nno such option!\n")