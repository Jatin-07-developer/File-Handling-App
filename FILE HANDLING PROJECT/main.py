from pathlib import Path
import os


def createfile():
    try: 
        name = input("Please enter file name : ")
        path = Path(name)
        if not path.exists():
            with open(path,"w") as fs:
                data = input("What you want to write : ")
                fs.write(data)
            print("File created successfully")

        else:
            print("Error file name already exist") 
    except Exception as err:
        print(f"an error occureed as {err}")


def readfile():
    try:
        name = input("Please enter file name : ")
        path = Path(name)
        if path.exists():
            with open(path,"r") as fs:
                content = fs.read()
                print(f"Your file content is : {content}")

        else:
            print("Error no such file exists")
    except Exception as err:
        print(f"An error occured as {err}")           


def updatefile():
    try: 
        name = input("Enter your file name : ")
        path = Path(name)

        if path.exists():
            print("Operations")
            print("1. Renaming the file")
            print("2. Appending the content")
            print("3. Overwritting the file")

            choice = int(input("Enter your choice : "))

            if choice == 1:
                newname = input("Tell your new file name : ")
                new_path = Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                else:
                    print("File already exists")   

            elif choice == 2:
                with open(path,"a") as fs:
                    data = input("What you want to append : ")
                    fs.write(" \n"+data)
                print("Successfully appended")

            elif choice == 3:
                with open(path,"w") as fs:
                    data = input("What you want to overwrite : ")
                    fs.write(" \n"+data)
                print("Successfully overwritten")   

    except Exception as err:
        print(f"An error occured as {err}")                         
       

def deletefile():
    try:
        name = input("Enter your file name : ")
        path = Path(name)

        if path.exists():
            path.unlink()
            print("File is deleted")

        else:
            print("Error no such file exists")    

    except Exception as err:
        print(f"An error occured as {err}")


print("PRESS 1 FOR CREATING A FILE")
print("PRESS 2 FOR READING A FILE")
print("PRESS 1 FOR UPDATING A FILE")
print("PRESS 1 FOR DELETING A FILE")

a = int(input("\nTell your response : "))

if a == 1:
    createfile()
if a == 2:
    readfile()
if a == 3:
    updatefile()
if a == 4:
    deletefile()