import pypdf
import os

folder_list = ['one', 'two', 'three']

for folder in folder_list:
    pdf_file_path = fr'C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise2\content\{folder}\Chemistry Questions.pdf'
    #print(pdf_file_path)
    output_file_path = fr"C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise2\content\{folder}\output.txt"
    full_content = ''

    if not os.path.exists(pdf_file_path):
        print(f"Error: pdf file not found at {pdf_file_path}")
    else:
        try:
            with open(pdf_file_path, 'rb') as pdf_file:
                pdf_reader = pypdf.PdfReader(pdf_file)
                for page in range(len(pdf_reader.pages)):
                    each_page_content = pdf_reader.pages[page].extract_text()
                    if each_page_content.split():
                        full_content += each_page_content
                    else:
                        print(f"Error: no content in page: {page}")

            os.makedirs(os.path.dirname(output_file_path), exist_ok=True)
            # Write extracted text into output.txt
            with open(output_file_path, 'w', encoding='utf-8') as file:
                file.write(full_content)
                print("Full content written to Output.txt file")
        except Exception as e:
            print(f"Error Occurred: {e}")
