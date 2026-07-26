import re
import os

# Set the name of the directory containing your original JavaScript files.
SOURCE_DIRECTORY = ''

# Set the name of the directory where the modified files will be saved.
OUTPUT_DIRECTORY = SOURCE_DIRECTORY


def process_js_file(input_path, output_path):
    print(f"  Reading: '{input_path}'...")

    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"  Error reading file: {e}")
        return

    # Step 1: Remove all JavaScript comments (both single-line and multi-line)
    comment_regex = re.compile(r'/\*[\s\S]*?\*/|//.*')
    content = comment_regex.sub('', content)
    print("  - Comments removed.")

    # Step 2: Perform word replacements
    replacements = {
        'AdobeAn': 'MyProject',
        'createjs': 'mpjs',
        'cjs': 'mpjs',
        'an': 'mp',
        'lib': 'assets'
    }

    for old_word, new_word in replacements.items():
        content = content.replace(old_word, new_word)
    print("  - Words replaced successfully.")
    
    # Step 3: Clean up the now-redundant variable declaration
    var_cleanup_regex = re.compile(r'var\s+mpjs\s*,\s*MyProject\s*;')
    content = var_cleanup_regex.sub('', content)
    print("  - Redundant variable declarations cleaned up.")

    # Step 4: Remove empty lines to compact the file
    lines = content.split('\n')
    non_empty_lines = [line for line in lines if line.strip()]
    content = '\n'.join(non_empty_lines)
    print("  - Empty lines removed.")

    # Step 5: Save the processed file
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  Success! Saved to '{output_path}'")
    except Exception as e:
        print(f"  Error writing output file: {e}")

if __name__ == '__main__':
    print("-" * 40)
    print("Starting JavaScript processing script...")
    
    # Check if the source directory exists
    if not os.path.isdir(SOURCE_DIRECTORY):
        print(f"\nError: Source directory '{SOURCE_DIRECTORY}' not found.")
        print(f"Please create this directory and place your .js files inside it.")
    else:
        # Create the output directory if it doesn't exist
        os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
        print(f"Source: ./{SOURCE_DIRECTORY}")
        print(f"Output: ./{OUTPUT_DIRECTORY}")
        print("-" * 40)
        
        processed_count = 0
        # Iterate over all files in the source directory
        for filename in sorted(os.listdir(SOURCE_DIRECTORY)):
            # Process only files that end with .js and .html
            if filename.endswith('.js') or filename.endswith('.html'):
                input_file_path = os.path.join(SOURCE_DIRECTORY, filename)
                output_file_path = os.path.join(OUTPUT_DIRECTORY, filename)
                
                print(f"\nProcessing '{filename}':")
                process_js_file(input_file_path, output_file_path)
                processed_count += 1
        
        print("-" * 40)
        if processed_count == 0:
            print("No JavaScript files were found to process.")
        else:
            print(f"Automation complete. Processed {processed_count} JavaScript file(s).")
    print("-" * 40)