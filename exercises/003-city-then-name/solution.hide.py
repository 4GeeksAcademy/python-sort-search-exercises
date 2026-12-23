contacts = [
    {"name": "Zoe", "city": "Lima"},
    {"name": "Eva", "city": "Quito"},
    {"name": "Ana", "city": "Lima"},
    {"name": "Bruno", "city": "Quito"},
]


def sort_contacts(contacts):
    return sorted(contacts, key=lambda contact: (contact["city"], contact["name"]))


for contact in sort_contacts(contacts):
    print(contact["city"], contact["name"])
