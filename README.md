# Accuknox Django Signals & Rectangle Project

This project answers three fundamental Django Signals questions and implements a custom iterable `Rectangle` class using a proper Django project structure.

## Setup Instructions

Ensure Django is installed, then run the database migrations and execute the demonstration commands:

```bash
# 1. Install Django
pip install django

# 2. Run Database Migrations
python manage.py migrate

# 3. Run the Signals Demonstrations (Q1, Q2, Q3)
python manage.py run_signal_demos

# 4. Run the Rectangle Iteration Demonstration
python manage.py run_rectangle_demo
```

---

## Key Concepts & Answers

### Q1 Answer — SYNCHRONOUS
Django signals are **synchronous by default**. The `post_save` signal blocks the caller until all handlers finish executing.
- **Proof:** Introducing a 2-second sleep inside the signal handler causes a corresponding 2-second delay in the caller before `MyModel.objects.create()` or `save()` returns.

### Q2 Answer — SAME THREAD
Django signals run in the **same thread** as the caller.
- **Proof:** Using `threading.get_ident()` yields identical thread ID values in both the caller context and inside the signal handler.

### Q3 Answer — SAME TRANSACTION
Django signals run inside the **same database transaction** as the caller.
- **Proof:** Raising an exception inside the signal handler rolls back the entire database save transaction (even though the handler executes after the model has conceptually been "saved" in memory). The count of the saved object query after the exception is handled is `0`.

### Rectangle Iteration Answer
The custom `Rectangle` class implements the `__iter__` method as a Python generator using `yield`.
- **Behavior:** The first iteration yields `{'length': value}` and the second iteration yields `{'width': value}`.
