import configparser, re
import pypdf
import os
import mysql.connector
from mysql.connector import Error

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
                ("Chemistry", "Chapter 1: Basic concepts of chemistry", q) for q in data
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
    pdf_path =r'C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise5\content\Chemistry Questions.pdf'
    regex = ''
    config = configparser.ConfigParser()
    # Take care of case where no configuration file is available
    if not os.path.exists('config.ini'):
        print(f"Error: config file not found at path: {os.getcwd()}")
    else:
        config.read('config.ini')
        print(f"config file loaded successfully")

    file_path = r"C:\Users\sivap\PycharmProjects\GenAIPythonExercises\Exercise5\output.txt"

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

    # Take care of case where PDF file is not present in a sub-folder
    if not os.path.exists(pdf_path):
        print(f"Error: pdf file not found at {pdf_path}")
    else:
        print("PDF file loaded successfully")
        try:
            page_number = int(input("Enter the page number to be read:"))
            with open(pdf_path, mode='rb') as pdf_file:
                pdf_reader = pypdf.PdfReader(pdf_file)
                each_page_content = pdf_reader.pages[page_number - 1].extract_text()
                # print(each_page_content)
                print(repr(each_page_content))
                match = regex.findall(each_page_content)
                if match:
                    print("Found matching patterns in the page.")
                    print(match)
                else:
                    print(f"No corresponding match found in page {page_number}")
        except Exception as e:
            print(f"An error occurred: {e}")
    return match

def main_fn():
    content_list = read_pdf()
    connect_mysql(content_list)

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















