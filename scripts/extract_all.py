
import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def extract_docx_text(docx_path):
    """提取 Docx 的所有文本，包含表格内容"""
    try:
        if not os.path.exists(docx_path):
            return f"Error: File {docx_path} not found."
            
        with zipfile.ZipFile(docx_path, 'r') as zip_ref:
            with zip_ref.open('word/document.xml') as f:
                root = ET.fromstring(f.read())
                ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
                
                texts = []
                # 遍历所有节点以保留顺序，处理段落(p)和表格(tr/tc)
                for elem in root.iter():
                    if elem.tag.endswith('}p'):
                        p_text = "".join([t.text for t in elem.findall('.//w:t', ns) if t.text])
                        if p_text:
                            texts.append(p_text)
                    # 表格单元格单独换行或标记
                    elif elem.tag.endswith('}tc'):
                         pass # Paragraphs inside tc are already covered
                return "\n".join(texts)
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_all.py <docx_path>")
        sys.exit(1)
    
    path = sys.argv[1]
    print(extract_docx_text(path))
