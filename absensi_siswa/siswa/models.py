from django.db import models

class Admin(models.Model):
    # id_admin otomatis dibuat oleh Django sebagai primary key (PK)
    nama = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.nama


class Kelas(models.Model):
    # Relasi 1 ke N dari Admin (Satu Admin mengelola banyak Kelas)
    id_admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    nama_kelas = models.CharField(max_length=100)
    tingkat = models.CharField(max_length=50)
    wali_kelas = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.tingkat} - {self.nama_kelas}"


class Siswa(models.Model):
    # id_siswa otomatis dibuat oleh Django sebagai primary key (PK)
    nama = models.CharField(max_length=255)
    nis = models.CharField(max_length=50, unique=True)
    jenis_kelamin = models.CharField(max_length=20)
    alamat = models.TextField()

    def __str__(self):
        return f"{self.nis} - {self.nama}"


class Absensi(models.Model):
    # Relasi N ke 1 dari Siswa dan Kelas
    id_siswa = models.ForeignKey(Siswa, on_delete=models.CASCADE)
    id_kelas = models.ForeignKey(Kelas, on_delete=models.CASCADE)
    tanggal = models.DateField()
    status_hadir = models.CharField(max_length=50)
    keterangan = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Absen {self.id_siswa.nama} ({self.tanggal})"


class Guru(models.Model):
    # id_guru otomatis dibuat oleh Django sebagai primary key (PK)
    nama = models.CharField(max_length=255)
    mata_pelajaran = models.CharField(max_length=150)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.nama


class Verifikasi(models.Model):
    # Relasi 1 ke 1 dari Absensi dan N ke 1 dari Guru
    id_absensi = models.ForeignKey(Absensi, on_delete=models.CASCADE)
    id_guru = models.ForeignKey(Guru, on_delete=models.CASCADE)
    waktu_verifikasi = models.DateTimeField()
    status_verifikasi = models.CharField(max_length=50)

    def __str__(self):
        return f"Verifikasi #{self.id} oleh {self.id_guru.nama}"