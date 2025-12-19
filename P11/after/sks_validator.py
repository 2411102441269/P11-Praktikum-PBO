from validator_interface import ValidatorInterface

class SksValidator(ValidatorInterface):
    def validate(self, student, course):
        if student['sks'] + course['sks'] > 24:
            return "Gagal: SKS melebihi batas"
        return None
