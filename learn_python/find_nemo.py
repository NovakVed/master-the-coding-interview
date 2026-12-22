nemo = ["nemo"]


## bad example on purpose
def find_nemo(arr: list[str]):
    for i, item in enumerate(arr):
        if arr[i] == "nemo":
            print("Found nemo!")


find_nemo(nemo)
