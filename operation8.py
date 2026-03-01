import os, cv2
from PIL import Image

path = "C:\\Users\\HP EliteBook\\Desktop\\JetLearn\\VSC Jetalearn Game Developer\\openCV\\JPG"
os.chdir(path)

meanWidth, meanHeight = 0,0
numOfImages = len(os.listdir("."))

files = os.listdir(".")
for i in files:
    image = Image.open(os.path.join(path, i))
    width,height = image.size
    
    meanWidth += width
    meanHeight += height
meanWidth = meanWidth//numOfImages    
meanHeight = meanHeight//numOfImages   

for file in files:
    if file.endswith(".jpg") or file.endswith(".png"):
        image = Image.open(os.path.join(path, file))
        width, height = image.size
        
        resizeImage = image.resize((meanWidth, meanHeight), Image.ANTIALIAS)
        resizeImage.save(image, "PNG", quality = 95)
        print(image.filename.split("\\")[-1], "Is resized")

def videoGenerator():
    videoName = "Holi.avi"
    #os.chdir("C:\Users\HP EliteBook\Desktop\JetLearn\VSC Jetalearn Game Developer\openCV")
    images = []
    
    for file in files:
        if file.endswith(".jpg") or file.endswith(".png"):
            images.append(file)
    print(images)        
    frame = cv2.imread(os.path.join(".", images[0]))
    height, width, layers = frame.shape
    video = cv2.VideoWriter(videoName, 0, 1, (width, height))
    
    for i in images:
        video.write(cv2.imread(os.path.join(".", i)))

    cv2.destroyAllWindows()
    video.release()

videoGenerator()    