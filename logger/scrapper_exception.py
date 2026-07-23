import sys,os


def get_error_details(error,
                      error_details:sys):
    
    _,_,error_traceback = error_details.exc_info()
    #_________________________________
    #BUILD CALL STACK
    #_________________________________
    call_stack = []
    
    while error_traceback:
        error_frame = error_traceback.tb_frame
    
        file_name = os.path.basename(error_frame.f_code.co_filename)
        
        function_name = error_frame.f_code.co_name
        
        line_number = error_traceback.tb_lineno
        
        call_stack.append(
            f"""
            FILE     : {file_name}
            FUNCTION : {function_name}
            LINE     : {line_number}
            """
        )
        error_traceback = (error_traceback.tb_next)
        
        
    call_stack_message =(
        "\n↓\n".join(call_stack)
    )
    
#________________________________________________________
#FINAL ERROR MESSAGE
#________________________________________________________

        
    
    error_message = (
        f"\n"
        f"EXCEPTION TYPE : {type(error).__name__}\n" 
        f"ERROR MESSAGE : {error}\n\n"
        f"CALL STACK\n\n"
        f"{call_stack_message}\n")
        
        
    
    return error_message



class ScraperException(Exception):
    def __init__(
        self, error,error_details:sys):
        
        self.error_message = get_error_details(
            error,
            error_details
        )
        
        
        super().__init__(self.error_message)
    def __str__(self):
        return self.error_message