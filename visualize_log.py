import matplotlib.pyplot as plt

# Read and parse the sandbox log file
data = [float(line.split('|')[1].split()[1]) for line in open('sandbox_log.txt') if 'Memory' in line]

# Create the plot
plt.plot(data, marker='o')
plt.xlabel('Time (s)')
plt.ylabel('Memory (MB)')
plt.title('Sandbox Memory Usage Over Time')
plt.grid(True)

# Save the plot
plt.savefig('memory_usage_graph.png', dpi=150, bbox_inches='tight')
print(f"Graph saved as 'memory_usage_graph.png'")
print(f"Total data points: {len(data)}")
print(f"Average memory usage: {sum(data)/len(data):.2f} MB")
print(f"Peak memory usage: {max(data):.2f} MB")

# Also display if possible
plt.show()
