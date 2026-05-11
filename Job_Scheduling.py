# Job Scheduling using Greedy Algorithm

# List of jobs
# Format:
# (Job ID, Deadline, Profit)

jobs = [
    ('J1', 2, 100),
    ('J2', 1, 50),
    ('J3', 2, 10),
    ('J4', 1, 20)
]

# Sort jobs based on profit in descending order
jobs.sort(key=lambda x: x[2], reverse=True)

# Find maximum deadline
max_deadline = max(job[1] for job in jobs)

# Create slots for jobs
slots = [None] * max_deadline

# Store total profit
total_profit = 0

# Traverse all jobs
for job in jobs:

    # Extract job details
    job_id = job[0]
    deadline = job[1]
    profit = job[2]

    # Check slots from deadline-1 to 0
    for i in range(deadline - 1, -1, -1):

        # If slot is empty
        if slots[i] is None:

            # Assign job to slot
            slots[i] = job_id

            # Add profit
            total_profit += profit

            # Stop checking further
            break


# Display scheduled jobs
print("Selected Jobs:")

for job in slots:
    print(job)

# Display total profit
print("Total Profit:", total_profit)