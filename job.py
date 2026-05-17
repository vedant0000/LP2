def job(jobs):
    jobs.sort(key=lambda x: x[2], reverse=True)
    max_deadline = max(jobs, key=lambda x: x[1])[1]
    slots = [-1] * (max_deadline + 1)
    total_profit = 0

    for job in jobs:
        for j in range(job[1], 0, -1):
            if slots[j] == -1:
                slots[j] = job[0]
                total_profit += job[2]
                break

    print("Scheduled Jobs:")
    for i in range(1, len(slots)):
        if slots[i] != -1:
            print(slots[i], end=" ")

    print("\nTotal Profit =", total_profit)

n = int(input("Enter number of jobs: "))
jobs = []
for i in range(n):

    job_id = input("Enter Job ID: ")
    deadline = int(input("Enter Deadline: "))
    profit = int(input("Enter Profit: "))
    jobs.append([job_id, deadline, profit])
    print()

job(jobs)