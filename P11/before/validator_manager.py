class ValidatorManager:
    def validate(self, student, course):
        if student['sks'] + course['sks'] > 24:
            return "Gagal: SKS melebihi batas"

        if course['prasyarat'] not in student['matkul_lulus']:
            return "Gagal: Prasyarat belum terpenuhi"

        return "Registrasi berhasil"
