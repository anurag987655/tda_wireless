import h5py

filename = "w27.mat"

def inspect(name, obj):
    if isinstance(obj, h5py.Dataset):
        print(f"\nVariable: {name}")
        print(f"  Shape: {obj.shape}")
        print(f"  Data type: {obj.dtype}")
        print(f"  Elements: {obj.size:,}")
        print(f"  Chunks: {obj.chunks}")
    else:
        print(f"\nGroup: {name}")

with h5py.File(filename, "r") as f:
    print("Top-level variables:")
    for key in f.keys():
        print(" ", key)

    print("\nFull structure:")
    f.visititems(inspect)
