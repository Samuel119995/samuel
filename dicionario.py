empty_dict = {}
empty_dic = dict()

print(type(empty_dict))


data_student = {
    "id":1,
    "nome":"Samuel",
    "idade":24,
    "curso":{
        "id":708,
        "nome":"tecnico em desenvovimento de sistema"
    }
}

print(data_student["curso"]["id"])

data_student["data_nascimento"] ="1980-01-19"

print(data_student["data_nascimento"])

data_student.clear()

print(data_student)

print(data_student.values())

print(data_student.keys())

print(data_student.items())

for k,v in data_student.items():
    print(f"{k}: {v}")
    if k == 'curso':
        for key, value in v.items():
            print(f"{key}:{value}")
            