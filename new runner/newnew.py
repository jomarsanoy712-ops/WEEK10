import serial
import threading
import time

PORT = "COM1"
baud = "9600"

ser = serial.Serial(PORT, baud, timeout=1)
time.sleep(2)

def send(message):
    ser.write((message + '\'').encode())
    print("Sent: " + message)

def receive():
    if ser.in_waiting > 0:
        data = ser.readline().decode('utf-8').strip()
        if data:
            print(f"Received: {data}")
            return data
    else:
        return None

def received_continuous():
    while running:
        received_data = receive()
        time.sleep(0.1)

running = True
receiver_thread = threading.Thread(target=received_continuous(), daemon=True)
receiver_thread.start()

while True:

    message = input("Enter your message: ")

    if message:
        send(message)




############ dec 12
print(os.getcwd())
print(os.listdir(os.getcwd()))
#os.makedirs(os.getcwd() + "/new folder")
#os.makedirs(os.path.join(os.getcwd(),"new folder 2"))
print(os.path.abspath(__file__))
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
print(BASE_PATH)

with open("ill be vanished.py", 'w', newline='') as file:
    print("created file")
time.sleep(10)

pathdir = ""
for rooot, dirs, files in os.walk(BASE_PATH):
    for file in files:
        print(file)
        if file == "ill be vanished.py":
            print(os.path.join(rooot, file))
            pathdir = os.path.join(rooot, file)
            os.remove(pathdir)
            break
