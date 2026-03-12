import configparser, re

import pypdf
import os

full_content = ''
pdf_path =r'C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise4\content\Chemistry Questions.pdf'
file_path = r"C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise4\output.txt"
regex = ''

config = configparser.ConfigParser()
#Take care of case where no configuration file is available
if not os.path.exists('config.ini'):
    print(f"Error: config file not found at path: {os.getcwd()}")
else:
    config.read('config.ini')
    print(f"config file loaded successfully")

# Take care of the case where configuration file does not have the regular expression
key1 = 'pattern'
key2 = 'answer_pattern'
try:
    pattern = config[key1][key2]
    regex = re.compile(pattern, re.MULTILINE)
    print(f"the required pattern is {pattern}")
except KeyError as e:
    print(f"Error: cannot find the key:{e}")
    exit()
except Exception as e:
    print(f"Error occurred: {e}")

# Take care of case where PDF file is not present in a sub-folder
if not os.path.exists(pdf_path):
    print(f"Error: pdf file not found at {pdf_path}")
else:
    print("PDF file loaded successfully")
    try:
        page_number = int(input("Enter the page number to be read:"))
        with open(pdf_path, mode='rb') as pdf_file:
            pdf_reader = pypdf.PdfReader(pdf_file)
            each_page_content = pdf_reader.pages[page_number-1].extract_text()
            # print(each_page_content)
            print(repr(each_page_content))
            match = regex.findall(each_page_content)
            if match:
                print("Found matching patterns in the page.")
                full_content = "".join(match)
            else:
                print(f"No corresponding match found in page {page_number}")


        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        # Write extracted text to output file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(full_content)

        print(f"Full content written to {file_path}")

    except Exception as e:
        print(f"An error occurred: {e}")








