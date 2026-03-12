import configparser, re
from abc import ABC, abstractmethod

import pypdf
import os
import mysql.connector
from mysql.connector import Error


class DbConnection:

    def __init__(self, chapter_name, question_text, question_type, table_name = None):
        self.chapter_name = chapter_name
        self.question_text = question_text
        self.question_type = question_type

        if self.question_type.upper() == 'SUB':
            self.table_name = 'sub_questions'
        elif self.question_type.upper() == 'MCQ':
            self.table_name = 'mcq_questions'
        else:
            self.table_name = 'tf_questions'

    def connect_mysql(self):
        try:
            # Load config
            config = configparser.ConfigParser()
            config.read('config.ini')
            db = config['mysql']

            # Connect
            connection = mysql.connector.connect(
                host=db['host'],
                port=int(db['port']),
                user=db['user'],
                password=db['password'],
                database=db['database']
            )

            if connection.is_connected():
                print("Connected to MySQL database")
                cursor = connection.cursor()
                # cursor.execute("SELECT DATABASE();")
                # record = cursor.fetchone()
                # print("Connected to database:", record)

                insert_query = 'INSERT INTO ' + self.table_name + ('(subject_name, chapter_name, question_text, question_type) '
                                                                   'VALUES(%s, %s, %s, %s)')

                data_to_insert = ('Chemistry', self.chapter_name, self.question_text, self.question_type)

                cursor.execute(insert_query, data_to_insert)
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
# Create an abc class for SubjectiveQuestions
# Create an abc class for True/False Questions
# Create an abc class for multiple answer questions
# Create a class that inherits SubjectiveQuestions Class
    # Implement the subjectiveQuestions methods
# Create a class that inherits T/F Questions Class
    # Implement the tFQuestions methods
# Create a class that inherits multiple answer questions
    # Implement the multipleChoiceQuestions methods
class ISubjectiveQuestions(ABC):
    @abstractmethod
    def question(self):
        pass

class ITFQuestions(ABC):
    @abstractmethod
    def question(self):
        pass

class IMCQ(ABC):
    @abstractmethod
    def question(self):
        pass

    @abstractmethod
    def choices(self):
        pass

class SubjectiveQuestions(ISubjectiveQuestions):

    q = ''
    question_type = 'SUB'
    chptr = ''

    def __init__(self):
        self.question()

    def question(self):
        self.chptr = input("Enter the chapter name: ")
        self.q = input("Enter your Subjective type question:")

class MultipleChoiceQuestions(IMCQ):

    q = ''
    question_type = 'MCQ'
    chptr = ''

    def __init__(self):
        self.question()

    def question(self):
        self.chptr = input("Enter the chapter name: ")
        self.q = input("Enter your Objective MCQ type question:")

    def choices(self):
        pass

class TrueFalseQuestions(ITFQuestions):

    q = ''
    question_type = 'TFQ'
    chptr = ''

    def __init__(self):
        self.question()

    def question(self):
        self.chptr = input("Enter the chapter name: ")
        self.q = input("Enter your True/False type question:")

    def choices(self):
        pass

class Main:
    qn = ''
    chapter = ''

    def __init__(self):
        self.qn_type = input('Enter your question type(SUB, MCQ, TFQ): ')


        if self.qn_type.upper() == 'SUB':
            sq_class = SubjectiveQuestions()

            self.qn_type = sq_class.question_type
            self.chapter = sq_class.chptr
            self.qn = sq_class.q

            print('Question Type: ' + self.qn_type)
            print('Chapter: ' + self.chapter)
            print('Question: ' + self.qn)
            # Insert into database
            db_insert = DbConnection(chapter_name=self.chapter, question_text=self.qn, question_type=self.qn_type)
            db_insert.connect_mysql()
        elif self.qn_type.upper() == 'MCQ':
            mq_class = MultipleChoiceQuestions()

            self.qn_type = mq_class.question_type
            self.chapter = mq_class.chptr
            self.qn      = mq_class.q

            print('Question Type: ' + self.qn_type)
            print('Chapter: ' + self.chapter)
            print('Question: ' + self.qn)
            # Insert into database
            db_insert = DbConnection(chapter_name=self.chapter, question_text=self.qn, question_type=self.qn_type)
            db_insert.connect_mysql()
        else:
            tf_class = TrueFalseQuestions()

            self.qn_type = tf_class.question_type
            self.chapter = tf_class.chptr
            self.qn      = tf_class.q

            print('Question Type: ' + self.qn_type)
            print('Chapter: ' + self.chapter)
            print('Question: ' + self.qn)
            # Insert into database
            db_insert = DbConnection(chapter_name=self.chapter, question_text=self.qn, question_type=self.qn_type)
            db_insert.connect_mysql()



# SUB
# Chapter 1: Basic concepts of Chemistry
# What is Avogadro's number?

if __name__ == '__main__':
    Main()