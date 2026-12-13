**MemoHub**

Dependencies:
```pip install django cryptography```

Set the DJANGO_SECRET_KEY environment variable before starting the application. 
```python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"```

Copy the key and execute:
```$env:DJANGO_SECRET_KEY = "key"```

Then run the database migrations and start the development server:

```python manage.py migrate```
```python manage.py runserver```
