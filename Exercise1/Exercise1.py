import pypdf
import os

full_content = ''
pdf_path =r'C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise1\content\Chemistry Questions.pdf'
file_path = r"C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise1\output.txt"

if not os.path.exists(pdf_path):
    print(f"Error: pdf file not found at {pdf_path}")
else:
    try:
        with open(pdf_path, mode='rb') as pdf_file:
            pdf_reader = pypdf.PdfReader(pdf_file)
            for each_page in range(len(pdf_reader.pages)):
                each_page_content = pdf_reader.pages[each_page].extract_text()
                if each_page_content:
                    #print(each_page_content)
                    full_content = full_content + each_page_content + "\n--- End of Page ---\n\n"

        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        # Write extracted text to output file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(full_content)

        print(f"Full content written to {file_path}")

    except Exception as e:
        print(f"An error occured: {e}")







