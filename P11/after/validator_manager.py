class ValidatorManager:
    def __init__(self, validators):
        self.validators = validators

    def validate(self, student, course):
        for validator in self.validators:
            result = validator.validate(student, course)
            if result is not None:
                return result
        return "Registrasi berhasil"
