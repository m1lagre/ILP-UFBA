from datetime import datetime

def today():
    today = datetime.now()
    return today

def date_format (date):
    try:
        date_format = datetime.strptime(date, "%d-%m-%Y")
        return date_format
    except:
        raise Exception("Invalid input")
    
def verify_due(date_ref):
    due_date = date_format(date= date_ref)
    if today() > due_date: return True
    else: return False
    
