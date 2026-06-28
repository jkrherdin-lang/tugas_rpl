from django.contrib import admin

from .models import Admin as AppAdmin, Kelas, Siswa, Absensi, Guru, Verifikasi

admin.site.register(AppAdmin) 
admin.site.register(Kelas)
admin.site.register(Siswa)
admin.site.register(Absensi)
admin.site.register(Guru)
admin.site.register(Verifikasi)