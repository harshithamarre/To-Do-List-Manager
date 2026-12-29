tasks = []


def add_task(task):

    tasks.append({"title": task, "done": False})


def view_tasks():

    for number, task in enumerate(tasks, start=1):

        status = "Done" if task["done"] else "Pending"

        print(f"{number}. {task['title']} - {status}")


def delete_task(number):

    if 1 <= number <= len(tasks):

        tasks.pop(number - 1)


if __name__ == "__main__":

    add_task("Complete Git practical")

    view_tasks()

