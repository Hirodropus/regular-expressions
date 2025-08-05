from pprint import pprint
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ
# ваш код

def norm_names(contacts):
    for contact in contacts[1:]:
        full_name = ' '.join(contact[:3]).strip().split()
        contact[0] = full_name[0] if len(full_name) > 0 else ''
        contact[1] = full_name[1] if len(full_name) > 1 else ''
        contact[2] = full_name[2] if len(full_name) > 2 else ''
    return contacts

def norm_phones(contacts):
    phone_pattern = re.compile(
        r'(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})\s*\(?(доб\.?)?\s*(\d*)\)?'
    )
    for contact in contacts[1:]:
        if len(contact) > 5 and contact[5]:
            phone = contact[5]
            match = phone_pattern.search(phone)
            if match:
                groups = match.groups()
                formatted = f'+7({groups[1]}){groups[2]}-{groups[3]}-{groups[4]}'
                if groups[5] and groups[6]:
                    formatted += f' доб.{groups[6]}'
                contact[5] = formatted
    return contacts

def duplicates(contacts):
    unique_contacts = {}
    for contact in contacts[1:]:
        key = (contact[0], contact[1])
        if key in unique_contacts:
            existing = unique_contacts[key]
            for i in range(len(contact)):
                if not existing[i] and contact[i]:
                    existing[i] = contact[i]
        else:
            unique_contacts[key] = contact.copy()
    return [contacts[0]] + list(unique_contacts.values())


if __name__ == '__main__':
    contacts_list_new = norm_names(contacts_list)
    contacts_list_new = norm_phones(contacts_list_new)
    contacts_list_new = duplicates(contacts_list_new)

    pprint(contacts_list_new)


    # TODO 2: сохраните получившиеся данные в другой файл
    # код для записи файла в формате CSV
    with open("phonebook_new.csv", "w", encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=',')
        datawriter.writerows(contacts_list_new)