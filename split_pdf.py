import os
from pypdf import PdfReader, PdfWriter

def split_pdf(input_path, output_prefix):
    reader = PdfReader(input_path)
    total_pages = len(reader.pages)
    split_point = 49
    
    print(f"Total pages: {total_pages}")
    print(f"Splitting at page: {split_point}")

    # Part 1
    writer1 = PdfWriter()
    for i in range(split_point):
        writer1.add_page(reader.pages[i])
    
    output1 = f"{output_prefix}_part1.pdf"
    with open(output1, "wb") as f:
        writer1.write(f)
    
    size1 = os.path.getsize(output1) / (1024 * 1024)
    print(f"Created {output1}: {size1:.2f} MB")

    # Part 2
    writer2 = PdfWriter()
    for i in range(split_point, total_pages):
        writer2.add_page(reader.pages[i])
    
    output2 = f"{output_prefix}_part2.pdf"
    with open(output2, "wb") as f:
        writer2.write(f)
        
    size2 = os.path.getsize(output2) / (1024 * 1024)
    print(f"Created {output2}: {size2:.2f} MB")

if __name__ == "__main__":
    input_pdf = "Hijama (Cupping Therapy)_1308.pdf"
    output_prefix = "Hijama_Cupping_Therapy"
    split_pdf(input_pdf, output_prefix)
