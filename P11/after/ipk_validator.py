from validator_interface import ValidatorInterface

class IpkValidator(ValidatorInterface):
    def validate(self, student, course):
        if student['ipk'] < 3.0:
            return "Gagal: IPK tidak memenuhi syarat"
        return None
