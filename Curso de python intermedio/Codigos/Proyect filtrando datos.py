DATA = [
    {
        'name': 'Juan',
        'age': 27,
        'organization': 'Platzi',
        'position': 'Technical Coach',
        'language': 'python',
    },
    {
        'name': 'Angie',
        'age': 26,
        'organization': 'Globant',
        'position': 'UX Designer',
        'language': 'javascript',
    },
    {
        'name': 'Camilo',
        'age': 19,
        'organization': 'Platzi',
        'position': 'Associate',
        'language': 'ruby',
    },
    {
        'name': 'Gabriela',
        'age': 20,
        'organization': 'Platzi',
        'position': 'Associate',
        'language': 'javascript',
    },
    {
        'name': 'Isabella',
        'age': 22,
        'organization': 'Platzi',
        'position': 'QA Manager',
        'language': 'java',
    },
    {
        'name': 'Karol',
        'age': 23,
        'organization': 'Everis',
        'position': 'Backend Developer',
        'language': 'python',
    },
    {
        'name': 'Laura',
        'age': 24,
        'organization': 'Rappi',
        'position': 'Support',
        'language': '',
    },
    {
        'name': 'David',
        'age': 17,
        'organization': '',
        'position': 'Student',
        'language': 'go',
    },
    {
        'name': 'Pablo',
        'age': 32,
        'organization': 'Master',
        'position': 'Human Resources Manager',
        'language': 'python',
    },
    {
        'name': 'Lorena',
        'age': 56,
        'organization': 'Python Organization',
        'position': 'Language Maker',
        'language': 'python',
    },
]


def run():
    all_python_devs =[worker["name"] for worker in DATA if worker["language"] == "python"]
    for worker in all_python_devs:
       print(worker)


    all_platzi_workers = [worker["name"] for worker in DATA if worker["organization"] == "Platzi"]
    for worker in all_platzi_workers:
        print(worker)


    adults = list(filter(lambda worker: worker["age"] > 18, DATA))
    adults = list(map(lambda worker: worker["name"], adults))
    for worker in adults:
        print(worker)
    
    # Otra manera de hacerlo
    for worker in adults:
        print(worker["name"], " = ", worker["age"])
        

    old_people = list(map(lambda worker: worker | {"old": worker["age"] > 50}, DATA))
    for worker in old_people:
        print(worker)


if __name__ == "__main__":
    run()