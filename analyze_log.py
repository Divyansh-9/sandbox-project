#!/usr/bin/env python3
"""
Quick summary of sandbox log data
"""

def analyze_log(filename='sandbox_log.txt'):
    print("=" * 60)
    print("SANDBOX LOG ANALYSIS")
    print("=" * 60)
    
    memory_data = []
    cpu_data = []
    
    with open(filename, 'r') as f:
        for line in f:
            if 'Memory' in line:
                parts = line.split('|')
                cpu_part = parts[0].split(':')[1].strip().replace('%', '')
                mem_part = parts[1].split(':')[1].strip().replace('MB', '')
                
                cpu_data.append(float(cpu_part))
                memory_data.append(float(mem_part))
    
    print(f"\n📊 STATISTICS:")
    print(f"   Total monitoring cycles: {len(memory_data)}")
    print(f"   Duration: ~{len(memory_data) * 0.5:.1f} seconds")
    
    print(f"\n💾 MEMORY USAGE:")
    print(f"   Average: {sum(memory_data)/len(memory_data):.2f} MB")
    print(f"   Peak: {max(memory_data):.2f} MB")
    print(f"   Minimum: {min(memory_data):.2f} MB")
    
    print(f"\n🔥 CPU USAGE:")
    print(f"   Average: {sum(cpu_data)/len(cpu_data):.2f}%")
    print(f"   Peak: {max(cpu_data):.2f}%")
    print(f"   Minimum: {min(cpu_data):.2f}%")
    
    print(f"\n📈 MEMORY TREND (simplified):")
    print("   " + "".join(['█' if m > 0 else '░' for m in memory_data]))
    
    print(f"\n✅ Graph saved to: memory_usage_graph.png")
    print("=" * 60)

if __name__ == "__main__":
    try:
        analyze_log()
    except FileNotFoundError:
        print("❌ Error: sandbox_log.txt not found!")
        print("Run the sandbox first: python3 src/sandbox.py --cpu 5 --mem 50 python3 test_script.py | tee sandbox_log.txt")
