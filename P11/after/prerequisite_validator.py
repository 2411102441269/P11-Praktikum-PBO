from validator_interface import ValidatorInterface

class PrerequisiteValidator(ValidatorInterface):
    def validate(self, student, course):
        if course['prasyarat'] not in student['matkul_lulus']:
            return "Gagal: Prasyarat belum terpenuhi"
        return None
