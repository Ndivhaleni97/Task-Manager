tasks = []
completed_tasks = []


def add_task(tasks_list):
    tasks_name = input('Enter the task name: ').strip()

    if tasks_name != "":
        tasks_list.append(tasks_name)

        print('Task is added to the list')
    else:
        print('Task name should not be empty.')

def view_tasks(tasks_list):
    if len(tasks_list) == 0:
        print('Your task list is empty.')
    else:
        for task in tasks_list:
            print(f"- {task}")

def remove_task(tasks_list, completed_list):
    if len(tasks_list) == 0:
        print('Your task list is empty.')
    else:
        view_tasks(tasks_list)
        task_to_remove = input('Enter task to remove: ').strip()

    if task_to_remove in tasks_list:
        tasks_list.remove(task_to_remove)
        completed_list.append(task_to_remove)
        print('Task marked as completed!')
    else:
        print('Task not found')

def sort_tasks(tasks_list):
    if len(tasks_list) == 0:
        print('Your task list is empty.')
    else:
        tasks_list.sort()
        print('Tasks sorted alphabetically.')

def search_task(tasks_list):
    if len(tasks_list) == 0:
        print('Your task list is empty.')
    else:
        search_name = input('Enter task to search: ').strip()
    if search_name in tasks_list:
        position = tasks_list.index(search_name) + 1
        print(f"Task found at position: {position}")
    else:
        print('Task not found.')  

def main():
    while True:
        print('1.Add task, 2.View tasks, 3.Remove task, 4.Sort tasks, 5.Search tasks, 6.View completed tasks, 7. Exit')
        choice = input('Choose an option (1-7): ').strip()

        if choice == '1': add_task(tasks) 
        elif choice == '2': view_tasks(tasks)
        elif choice == '3': remove_task(tasks, completed_tasks)
        elif choice == '4': sort_tasks(tasks)
        elif choice == '5': search_task(tasks)
        elif choice == '6': view_tasks(completed_tasks)
        elif choice == '7': 
            print('Goodbye!') 
            break 
    else:
        print('Invalid choice, Please enter a number from 1 to 7')

main() 