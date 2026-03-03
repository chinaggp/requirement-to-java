
import sys
import os

try:
    import openpyxl
except ImportError:
    print("Error: Library 'openpyxl' is required. Please install it via 'pip install openpyxl'.")
    sys.exit(1)

def extract_xlsx(path):
    if not os.path.exists(path):
        return f"Error: File {path} not found."
    
    try:
        wb = openpyxl.load_workbook(path, data_only=True)
        results = []
        for sheet_name in wb.sheetnames:
            sheet = wb[sheet_name]
            results.append(f"--- Sheet: {sheet_name} ---")
            for row in sheet.iter_rows(values_only=True):
                # 过滤全空行
                if any(row):
                    results.append("\t".join([str(cell) if cell is not None else "" for cell in row]))
        return "\n".join(results)
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_xlsx.py <xlsx_path>")
        sys.exit(1)
    
    path = sys.argv[1]
    print(extract_xlsx(path))
