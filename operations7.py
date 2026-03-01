import os

path = r"C:\Users\HP EliteBook\Desktop\JetLearn\VSC Jetalearn Game Developer\openCV"

os.chdir(path)

print("Current Directory:", os.getcwd())
files = os.listdir()

for file in files:
    if "." in file:
        extension = file.split(".")[-1].upper()

        if not os.path.exists(extension):
            os.mkdir(extension)
        os.rename(file, extension + "/" + file)

print("Files organized successfully!")