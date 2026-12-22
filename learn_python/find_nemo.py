import time

nemo = ["nemo"]
everyone = ["dory", "bruce", "marlin", "nemo", "gill", "bloat"]
large = ["nemo"] * 100000


## bad example on purpose
def find_nemo(arr: list[str]):
    start = time.perf_counter()
    for i in arr:
        if i == "nemo":
            print("Found nemo!")
    elapsed = time.perf_counter() - start
    print(f"{elapsed * 1000:.2f} ms")


find_nemo(large)
