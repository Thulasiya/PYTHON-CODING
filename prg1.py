def reverse_string(text):
    return text[::-1]
def count_words(text):
    words=text.split()
    print("SPLITED TEXT:",words)
    return len(words)
print("FLOW CONTROL,FUNCTIONS AND STRING MANIPULATIONS")
input_text=input("ENTER A SENTENCE :")
if input_text.startswith("hello"):
    print("GREETING :hello!")
elif input_text.startswith("goodbye"):
    print("GREETING :goodbye!")
else:
    print("CUSTOMER MESSAGE:",input_text)
reverse_string=reverse_string(input_text)
print("REVERSE STRING :",reverse_string)
words_count=count_words(input_text)
print("WORDS COUNT :",words_count)
