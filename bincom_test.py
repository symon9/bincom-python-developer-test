import re
import random
import os
import statistics
from collections import Counter
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# 1. Parse HTML and Extract Colors
def get_colors_from_html(file_path):
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Regex to find the list of colors in the table cells
    color_data = []
    matches = re.findall(r'<td>([A-Z, \n]+)</td>', content)
    
    for match in matches:
        if ',' in match: # It's a list of colors
            colors = [c.strip() for c in match.split(',')]
            color_data.extend(colors)
            
    return color_data

def clean_data(colors):
    cleaned = []
    for color in colors:
        c = color.upper()
        if c == 'BLEW':
            cleaned.append('BLUE')
        elif c == 'ARSH': # Assuming typo for ASH
            cleaned.append('ASH') 
        elif c: # Filter empty strings
            cleaned.append(c)
    return cleaned

# 2. Analysis Functions
def analyze_colors(colors):
    counts = Counter(colors)
    total_count = len(colors)
    unique_colors = list(counts.keys())
    
    print(f"Total Colors: {total_count}")
    print(f"Unique Colors: {len(unique_colors)}")
    print(f"Frequencies: {counts}\n")

    # 1. Mean Color
    # Interpretation: The color(s) with the frequency closest to the average frequency
    mean_freq = total_count / len(unique_colors)
    
    # Find the minimum difference between any frequency and the mean
    min_diff = min(abs(freq - mean_freq) for freq in counts.values())
    
    # Find all colors that have this minimum difference
    mean_colors = [color for color, freq in counts.items() if abs(freq - mean_freq) == min_diff]
    
    print(f"1. Mean Color (Freq closest to mean {mean_freq:.2f}): {', '.join(mean_colors)} (Diff: {min_diff:.2f})")

    # 2. Most Worn (Mode)
    # Handle ties for mode
    max_freq = max(counts.values())
    mode_colors = [color for color, freq in counts.items() if freq == max_freq]
    print(f"2. Most Worn Color: {', '.join(mode_colors)} (Freq: {max_freq})")

    # 3. Median Color
    sorted_colors = sorted(colors)
    median_index = len(sorted_colors) // 2
    median_color = sorted_colors[median_index]
    print(f"3. Median Color: {median_color}")

    # 4. Variance of Colors (Bonus)
    frequencies = list(counts.values())
    variance = statistics.variance(frequencies)
    print(f"4. Variance of Frequencies: {variance:.2f}")

    # 5. Probability of Red (Bonus)
    prob_red = counts.get('RED', 0) / total_count
    print(f"5. Probability of Red: {prob_red:.4f}")

    return counts

# 6. Save to Database (Postgres with SQLite fallback)
def save_to_database(counts):
    print("\n6. Saving to Database...")
    
    db_name = os.getenv('DB_NAME', 'bincom_test')
    db_user = os.getenv('DB_USER', 'postgres')
    db_pass = os.getenv('DB_PASS', 'password')
    db_host = os.getenv('DB_HOST', 'localhost')
    
    # Try Postgres first
    try:
        import psycopg2
        conn = psycopg2.connect(dbname=db_name, user=db_user, password=db_pass, host=db_host)
        print("   Connected to PostgreSQL.")
        cur = conn.cursor()
        
        cur.execute("CREATE TABLE IF NOT EXISTS color_frequencies (color VARCHAR(50), frequency INT)")
        cur.execute("DELETE FROM color_frequencies") # Clear old data
        
        for color, freq in counts.items():
            cur.execute("INSERT INTO color_frequencies (color, frequency) VALUES (%s, %s)", (color, freq))
            
        conn.commit()
        cur.close()
        conn.close()
        print("   Successfully saved to PostgreSQL database.")
        return

    except Exception as e:
        print(f"   Could not connect to PostgreSQL: {e}")
        print("   Falling back to SQLite...")

    # Fallback to SQLite
    try:
        import sqlite3
        db_file = 'bincom_test.db'
        conn = sqlite3.connect(db_file)
        print(f"   Connected to SQLite ({db_file}).")
        cur = conn.cursor()
        
        cur.execute("CREATE TABLE IF NOT EXISTS color_frequencies (color TEXT, frequency INTEGER)")
        cur.execute("DELETE FROM color_frequencies") # Clear old data
        
        for color, freq in counts.items():
            cur.execute("INSERT INTO color_frequencies (color, frequency) VALUES (?, ?)", (color, freq))
            
        conn.commit()
        cur.close()
        conn.close()
        print("   Successfully saved to SQLite database.")
        
    except Exception as e:
        print(f"   Error saving to SQLite: {e}")

# 7. Recursive Search (Bonus)
def recursive_search(arr, target, low, high):
    if low > high:
        return -1
    
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return recursive_search(arr, target, low, mid - 1)
    else:
        return recursive_search(arr, target, mid + 1, high)

# 8. Random 4-digit binary to base 10
def generate_and_convert():
    binary_str = "".join([str(random.randint(0, 1)) for _ in range(4)])
    decimal_val = int(binary_str, 2)
    print(f"\n8. Generated Binary: {binary_str}, Decimal: {decimal_val}")

# 9. Sum first 50 Fibonacci
def sum_fibonacci(n=50):
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    
    total_sum = sum(fib[:n])
    print(f"9. Sum of first {n} Fibonacci numbers: {total_sum}")

def main():
    file_path = 'python_class_question.html'
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    raw_colors = get_colors_from_html(file_path)
    colors = clean_data(raw_colors)
    
    counts = analyze_colors(colors)
    
    save_to_database(counts)
    
    # Test Recursive Search
    print("\n7. Recursive Search:")
    # Interactive mode check
    user_input = os.getenv('INTERACTIVE_MODE')
    
    if user_input == 'true':
        try:
            nums_str = input("   Enter a list of numbers separated by space (or press Enter for random): ")
            if nums_str.strip():
                sample_list = sorted([int(x) for x in nums_str.split()])
            else:
                sample_list = sorted([random.randint(1, 100) for _ in range(10)])
            
            print(f"   List: {sample_list}")
            target_str = input("   Enter number to search: ")
            target = int(target_str)
            index = recursive_search(sample_list, target, 0, len(sample_list)-1)
            print(f"   Found at index: {index}")
        except ValueError:
            print("   Invalid input.")
    else:
        # Auto mode
        sample_list = sorted([random.randint(1, 100) for _ in range(10)])
        target = sample_list[random.randint(0, 9)]
        print(f"   List: {sample_list}")
        print(f"   Searching for: {target}")
        index = recursive_search(sample_list, target, 0, len(sample_list)-1)
        print(f"   Found at index: {index}")
    
    generate_and_convert()
    
    sum_fibonacci()

if __name__ == "__main__":
    main()
