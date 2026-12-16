# Latihan CI/CD - Standarisasi Coding

Repository praktikum automasi standar coding menggunakan **Ruff**, **Black**, **pytest**, **pre-commit**, dan **GitHub Actions**.

## Menjalankan Pemeriksaan Lokal
```bash
ruff check .
black --check .
pytest --cov=. --cov-fail-under=80