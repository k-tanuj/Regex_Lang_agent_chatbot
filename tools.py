from langchain.tools import tool

@tool
def calculator(expression:str) -> str:
    """Perform mathematical calculations."""
    try:
        result = str(eval(expression))
    except:
        return "Invalid Expression"
    

@tool
def word_counter(text:str) -> str:
    """Count number of words in the given text."""
    return f"Total Words: {str(len(text.split()))}"