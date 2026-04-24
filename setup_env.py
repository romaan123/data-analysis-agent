from backend import get_backend

backend = get_backend()

print("Installing packages in sandbox...")

result = backend.execute(
    "pip install pandas matplotlib seaborn"
)

print(result)