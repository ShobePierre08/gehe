# Height of the tree
height = 100

# Loop to print the tree
for i in range(height):
    # Print spaces
    print(' ' * (height - i - 1), end='')
    # Print stars
    print('*' * (2 * i + 1))

# Print the trunk
for i in range(2):
    print(' ' * (height - 1) + '|')
