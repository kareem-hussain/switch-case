def _switch(status):
    match status:
        case 100:
            return "ok"
        case 200:
            return "error"
        case _:
            return"unknown status"
print(_switch(100))             
    
        
        
