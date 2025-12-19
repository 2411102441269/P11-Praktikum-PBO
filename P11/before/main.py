from validator_manager import ValidatorManager

student = {
    "sks": 20,
    "matkul_lulus": ["Algoritma", "Basis Data"]
}

course = {
    "sks": 3,
    "prasyarat": "Algoritma"
}

validator = ValidatorManager()
print(validator.validate(student, course))
