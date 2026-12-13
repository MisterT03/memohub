import os
from cryptography.fernet import Fernet
from django.db import models
from django.contrib.auth.models import User
from pathlib import Path

def get_fernet():
    key_file = Path(__file__).resolve().parent.parent / "encryption.key"
    key = key_file.read_bytes().strip()
    return Fernet(key)


class EncryptedTextField(models.TextField):
    def get_prep_value(self, value):
        value = super().get_prep_value(value)

        if value is None:
            return value

        encrypted = get_fernet().encrypt(value.encode())
        return encrypted.decode()

    def from_db_value(self, value, expression, connection):
        if value is None:
            return value

        decrypted = get_fernet().decrypt(value.encode())
        return decrypted.decode()


class Note(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)

    # VULNERABLE:
    content = models.TextField()

    # FIX:
    #content = EncryptedTextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
