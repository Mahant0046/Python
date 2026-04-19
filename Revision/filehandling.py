import os
import shutil

# CREATION OF FILE 
def create_file():
    filename=input("Enter file name :")
    with open(filename,'w') as file:
        print(filename," created sucessfully")

# READING THE FILE CONTENT
def read_file():
    filename=input("Enter file name :")
    try:
        with open(filename,'r') as file:
            content=file.read()
            print("content of the file ",filename)
            print(content)
    except FileNotFoundError:
        print("File Not Found")

# WRITING INTO THE FILE
def write_file():
    filename=input("Enter file name :")
    with open(filename,'w') as file:
        content=input("Enter the content")
        file.write(content)
        print(f"written into the file {filename}  sucessfully")

# APPEND CONTENT TO EXISTING FILE
def append_file():
    filename=input("Enter file name :")
    try:
        with open(filename,'a') as file:
            content=input("Enter the content you want to append")
            file.write(content)
            print(filename," appended with content sucessfully")
    except FileNotFoundError:
        print("File Not Found")


def delete_file():
    filename=input("Enter file name :")
    try:
        os.remove(filename)
        print(filename," deleted sucessfully")
    except FileNotFoundError:
        print("File Not Found")
    

def rename_file():
    old_filename=input("Enter Old file name :")
    new_filename=input("Enter New file name :")
    try:
        os.rename(old_filename,new_filename)
        print("File Renamed sucessfully")
    except FileNotFoundError:
        print("File Not Found")


def copy_file():
    source=input("Enter source file name :")
    destination=input("Enter destination file name :")
    try:
        shutil.copy(source,destination)
        print("File Copied sucessfully")
    except FileNotFoundError:
        print("File Not Found")


def list_dir():
    files=os.listdir('.')
    print("Files in the directory ",files)


def pwd():
    print("Present working directory is ",os.getcwd())


def count_specific_word():
    filename=input("Enter the file name :")
    word=input("Enter the word to be count:")
    try:
        with open(filename,'r') as file:
            content=file.read()
            count=content.count(word)
            print(f"The word {word} appeared {count} times in the file")
     
    except FileNotFoundError:
        print("File not found")   


def menu():
    print("--------------MENU-----------------")
    print("1. CREATE A FILE ")
    print("2. READ A FILE ")
    print("3. WRITE INTO THE FILE ")
    print("4. APPEND A FILE ")
    print("5. DELETE A FILE")
    print("6. RENAME A FILE")
    print("7. COPY THE CONTENTS OF THE FILE")
    print("8. LIST THE FILEA OF THE CURRENT DIRECTORY")
    print("9. PRESENT WORKIG DIRECTORY")
    print("10. WORD COUNT ")
    print("11. EXIT")

    choice=int(input("Enter your choice :"))
    if(choice==1):
        create_file()
    
    elif(choice==2):
        read_file()
    
    elif(choice==3):
        write_file()
    
    elif(choice==4):
        append_file()
    
    elif(choice==5):
        delete_file()
    
    elif(choice==6):
        rename_file()
    
    elif(choice==7):
        copy_file()

    elif(choice==8):
        list_dir()
    
    elif(choice==9):
        pwd()
    
    elif(choice==10):
        count_specific_word()
    
    elif(choice==11):
        exit()
    
    else:
        print("Invalid Choice")
    menu()

# CALLING MENU
if __name__== "__main__" :
    menu()
    
    
    
    
    
    

