import configparser, re
import pypdf
import os
import mysql.connector
from mysql.connector import Error

chapter_name = input("Enter the chapter name: ")
def connect_mysql(data=[]):
    try:
        # Load config
        config = configparser.ConfigParser()
        config.read('config.ini')
        db = config['mysql']

        # Connect
        connection = mysql.connector.connect(
            host = db['host'],
            port = int(db['port']),
            user = db['user'],
            password = db['password'],
            database = db['database']
        )

        if connection.is_connected():
            print("Connected to MySQL database")
            cursor = connection.cursor()
            # cursor.execute("SELECT DATABASE();")
            # record = cursor.fetchone()
            # print("Connected to database:", record)
            insert_query = '''
            INSERT INTO mcq_questions(subject_name, chapter_name, question_text)
            VALUES(%s, %s, %s)
            '''
            data_to_insert = [
                ("Chemistry", chapter_name, q) for q in data
            ]
            cursor.executemany(insert_query, data_to_insert)
            connection.commit()
            print(f"{cursor.rowcount} records inserted successfully")

            cursor.close()
            connection.close()
    except Error as e:
        print("Error while connecting to MySQL:", e)
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection closed")

def read_pdf():
    full_content = ''
    pdf_path =r'C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise6\content\Chemistry Questions.pdf'


    # Take care of case where PDF file is not present in a sub-folder
    if not os.path.exists(pdf_path):
        print(f"Error: pdf file not found at {pdf_path}")
    else:
        print("PDF file loaded successfully")
        try:

            with open(pdf_path, mode='rb') as pdf_file:
                pdf_reader = pypdf.PdfReader(pdf_file)
                for page_no in range(len(pdf_reader.pages)):
                    each_page_content = pdf_reader.pages[page_no].extract_text()
                    # print(each_page_content)
                    print(repr(each_page_content) + "\n\n-- End of Page --\n\n")
                    full_content += each_page_content


        except Exception as e:
            print(f"An error occurred: {e}")
    return full_content


def extract_chapter_questions(full_pdf_content):
    part = full_pdf_content.split(chapter_name)[1]
    chapter_content = part.split("Chapter")[0]
    print(part)
    print(len(part))
    print(type(part))
    print(chapter_content)
    regex = ''
    config = configparser.ConfigParser()
    # Take care of case where no configuration file is available
    if not os.path.exists('config.ini'):
        print(f"Error: config file not found at path: {os.getcwd()}")
    else:
        config.read('config.ini')
        print(f"config file loaded successfully")

    # Take care of the case where configuration file does not have the regular expression
    key1 = 'pattern'
    key2 = 'question_pattern'
    try:
        pattern = config[key1][key2]
        regex = re.compile(pattern, re.MULTILINE)
        print(f"the required pattern is {pattern}")
    except KeyError as e:
        print(f"Error: cannot find the key:{e}")
        exit()
    except Exception as e:
        print(f"Error occurred: {e}")

    match = regex.findall(chapter_content)
    if match:
        print("Found matching patterns in the page.")
        print(match)
    else:
        print(f"No corresponding match found in chapter: {chapter_name}")

    return match


def main_fn():
    full_pdf_content = read_pdf()
    print("\n\nExtracted List\n\n")
    questions_list = extract_chapter_questions(full_pdf_content)
    connect_mysql(questions_list)

main_fn()




        #
        # Writing content to an output file
        #
        # os.makedirs(os.path.dirname(file_path), exist_ok=True)
        # # Write extracted text to output file
        # with open(file_path, "w", encoding="utf-8") as f:
        #     f.write(full_content)
        #
        # print(f"Full content written to {file_path}")
        # connect_mysql()















