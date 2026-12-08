# list - mutable and ordered
students = ['Alice', 'Bob', 'Charlie']
students.append('Diana')
students.sort()    # alphabetical in-place
print(students[0]) # Alice

# Slicing
nums = [0, 1, 2, 3, 4, 5]
print(nums[1:4])   # [1, 2, 3]
print(nums[::-1])  # [5, 4, 3, 2, 1, 0]

# List comprehension
# range(start, stop, step)
squares = [x**2 for x in range(6,1, -1)]
print(squares)     # [1, 4, 9, 16, 25]

# Tuples — immutable (unpacking)
coords = (40.7128, -74.0060)
lat, lon = coords
print(f'Lat: {lat}, Lon: {lon}')
