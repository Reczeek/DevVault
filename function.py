import sys

projects = {}

def show_menu():
    print(f'=== DevVault ===')
    print(f'1. Dodaj projekt')
    print(f'2. Zobacz projekty')
    print(f'3. Edytuj projekt')
    print(f'4. Usuń projekt')
    print(f'5. Wyjdź')

def get_choice(ile):
    while True: 
        try:
            choice = int(input())
            if 0 < choice <= ile:
                return choice
            else:
                raise ValueError
        except ValueError:
            print(f'Podaj poprawne dane!')

def validate_project_name(projects, name, choice=None):
    name = name.strip()
    if len(name) == 0 or len(name) > 50:
        raise ValueError("Niepoprawna długość nazwy")
    if name in projects:
        if choice is not None and name == list(projects.keys())[choice - 1]:
            return name
        raise ValueError("Nazwa jest zajęta")
    return name

def validate_name():
    while True:
        try:
            name = input()
            if len(name) == 0 or len(name) > 50:
                raise ValueError("Niepoprawna długość nazwy")
            return name
        except:
            print("Napotkano błąd")

def add_project(projects):
    while True:
        try:
            name = input()
            name = validate_project_name(projects, name)
            projects[name] = []
            print(f'Dodano projekt!')
            break
        except ValueError:
            print('Niepoprawne dane lub zajęta nazwa!')

def show_projects(projects):
    if len(projects) == 0:
        print(f'Brak projektów')
        return None
    else:
        for i, name in enumerate(projects.keys(), start=1):
            print(f'{i}. {name}')

def delete_project(projects):
    wynik = show_projects(projects)
    if wynik == None:
        return
    choice = get_choice(len(projects))
    name = list(projects.keys())[choice - 1]
    projects.pop(name)
    print(f'Usunięto projekt!')

def edit_project(projects):
    show_projects(projects)
    if len(projects) == 0:
        return
    choice = get_choice(len(projects))
    while True:
        try:
            name = input()
            name = validate_project_name(projects, name, choice)
            old_name = list(projects.keys())[choice - 1]
            tasks = projects.pop(old_name)
            projects[name] = tasks
            print('Nazwa zmieniona!')
            return
        except ValueError:
            print('Niepoprawne dane lub zajęta nazwa!')

def add_task(projects):
    if show_projects(projects) == None:
        return
    choice = get_choice(len(projects))
    task = validate_name()
    project = list(projects.keys())[choice - 1]
    d =  {"name": task, "status": "TODO"}
    projects[project].append(d)

def show_tasks(projects):
    show_projects(projects)
    project = list(projects.keys())[choice - 1]
    choice = get_choice(len(projects))
    if len(projects[project]) == 0:
        print(f'Brak zadań!')
    else:
        for i, dane in enumerate(projects[project], start=1):
            print(f'{i}. {dane["name"]} --> {dane["status"]}')

def menu_choice(choice, projects):
    if choice == 1:
        add_project(projects)
    elif choice == 2:
        show_projects(projects)
    elif choice == 3:
        edit_project(projects)
    elif choice == 4:
        delete_project(projects)
    elif choice == 5:
        add_task(projects)
    elif choice == 6:
        show_tasks(projects)
    else:
        sys.exit()

def main():
    while True:
        show_menu()
        choice = get_choice(7)
        menu_choice(choice, projects)