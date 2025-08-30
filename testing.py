# Manually type the path with raw string
import os

# Test basic path access
test_path = r'C:\Users\shash\OneDrive\Documents\computer_vison\Faces\train\Ben Affleck'
print(f"Path exists: {os.path.exists(test_path)}")

# Check parent directory
parent_dir = r'C:\Users\shash\OneDrive\Documents\computer_vison\Faces\train'
print(f"Parent directory exists: {os.path.exists(parent_dir)}")
print(f"Contents of parent: {os.listdir(parent_dir)}")