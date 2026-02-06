
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

password = "testpassword"
hashed = pwd_context.hash(password)
print(f"Hashed: {hashed}")

is_correct = pwd_context.verify(password, hashed)
print(f"Is Correct: {is_correct}")

# Test with a wrong password
is_wrong = pwd_context.verify("wrongpassword", hashed)
print(f"Is Wrong Correct: {is_wrong}")
