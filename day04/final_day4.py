title = input("Введите название проекта: ")
author = input("Введите имя автора: ")
group = input("Введите группу: ")
members = int(input("Введите количество участников: "))
status = input("Введите статус проекта: ")


technologies = ["Python", "Git", "NumPy"]


project = {
    'title': title,
    'author': author,
    'group': group,
    'members': members,
    'status': status,
    'technologies': technologies
}



print("\n--- Вывод данных ---")

print(f"Название проекта: {project['title']}")


print(f"Автор проекта: {project['author']}")


print(f"Количество участников: {project['members']}")


print(f"Полный список технологий: {project['technologies']}")


first_tech = project['technologies'][0]
last_tech = project['technologies'][-1]
print(f"Первая технология: {first_tech}")
print(f"Последняя технология: {last_tech}")


tech_count = len(project['technologies'])
print(f"Количество технологий в проекте: {tech_count}")


new_tech = input("\nВведите еще одну технологию для добавления: ")
project['technologies'].append(new_tech)
print(f"Обновленный список технологий: {project['technologies']}")

search_tech = input("\nВведите название технологии для проверки: ")
if search_tech in project['technologies']:
    print(f"Да, технология '{search_tech}' есть в списке проекта.")
else:
    print(f"Нет, технологии '{search_tech}' нет в списке проекта.")

new_status = input("\nВведите новый статус проекта: ")
project['status'] = new_status

print("\n--- Итоговый словарь project ---")
print(project)
