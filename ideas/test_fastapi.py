try:
    import fastapi
    print(f"FastAPI is installed, version {fastapi.__version__}")
except ImportError:
    print("FastAPI is NOT installed. Run: python -m pip install 'fastapi[standard]'")   
    