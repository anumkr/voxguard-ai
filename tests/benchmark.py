
import time
from src.main import audit_call

sample = {
    "call_id": "BENCHMARK",
    "conversation": [
        {
            "speaker": "agent",
            "text": "I can help you with your account."
        }
    ]
}

iterations = 10000

start = time.perf_counter()

for _ in range(iterations):
    audit_call(sample)

elapsed = time.perf_counter() - start

print("Total calls:", iterations)
print("Total time:", round(elapsed, 4), "seconds")
print("Calls per second:", round(iterations / elapsed, 2))
print("Average latency:", round(elapsed / iterations * 1000, 4), "ms")
