# For writing exception handling code we will write all the exception handling code in this file and we will import this file in other files where we want to handle exception
import sys
import logging

# sys Lib: Provides access to some variables used or maintained by the Python interpreter

# OWn Custom Exception class which will be used to handle exception in our project
def error_message_detail(error, error_detail: sys):
    _, _, exc_tb = error_detail.exc_info() # Gets all the information which file exception occured and which line number exception occured
    file_name = exc_tb.tb_frame.f_code.co_filename # Gets the file name where exception occured
    error_message = "Error occured in python script name [{0}] line number [{1}] error message [{2}]".format(
        file_name, exc_tb.tb_lineno, str(error))
    return error_message

class CustomException(Exception):
    def __init__(self, error_message, error_detail: sys):
        super().__init__(error_message)
        self.error_message = error_message_detail(error_message, error_detail=error_detail)

    def __str__(self):
        return self.error_message