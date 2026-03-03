import sys
import os
from markitdown import MarkItDown

def convert_to_md(input_file, output_file=None):
    if not output_file:
        base, _ = os.path.splitext(input_file)
        output_file = f"{base}.md"
    
    md = MarkItDown()
    try:
        result = md.convert(input_file)
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result.text_content)
        print(f"Successfully converted {input_file} to {output_file} (UTF-8)")
    except Exception as e:
        print(f"Error during conversion: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python markitdown_convert.py <input_docx> [output_md]")
        sys.exit(1)
    
    input_docx = sys.argv[1]
    output_md = sys.argv[2] if len(sys.argv) > 2 else None
    convert_to_md(input_docx, output_md)
