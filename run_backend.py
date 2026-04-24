from backend import get_backend

print("Starting sandbox...")

# 1. Setup Backend
backend = get_backend()
print("Sandbox created")

# 2. Resilient Execution
# The LangChain wrapper usually uses .execute(), 
# but the raw SDK uses .process.exec(). This handles both.
print("Testing execution...")

try:
    if hasattr(backend, "execute"):
        # This is the standard LangChain-Daytona wrapper method
        result = backend.execute("echo 'LangChain Wrapper Working'")
    else:
        # Fallback to the raw Daytona SDK if the wrapper is bypassed
        result = backend._sandbox.process.exec("echo 'Raw SDK Working'")
    
    print("\nExecution result:")
    # Result objects usually have an .output or .stdout attribute
    if hasattr(result, "output"):
        print(result.output)
    elif hasattr(result, "stdout"):
        print(result.stdout)
    else:
        print(result)

except Exception as e:
    print(f"Execution failed: {e}")