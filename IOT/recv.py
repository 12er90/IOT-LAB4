import socket
import RPi.GPIO as GPIO
from gpiozero import LED
LED_PIN = 11
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)

# Receiver IP and port
host = "0.0.0.0" # listen to any available connections
port = 7001
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((host, port))
s.listen(1) # try to figure out the meaning of number 1
print("Waiting for connection....")
conn, addr = s.accept()
print("Connected by", addr)

try:
    while True:
        command = conn.recv(1024).decode()

        if command == "on":
            GPIO.output(LED_PIN, GPIO.HIGH)
            res = "on"
            print("on")
        elif command == "off":
            GPIO.output(LED_PIN, GPIO.LOW)
            res = "off"
            print("off")
        else:
            res = "invalid"
            print("Invalid command")

        conn.send(res.encode())

except KeyboardInterrupt:
    print("\nExisting...")
    GPIO.cleanup()
    s.close()
finally:
    GPIO.cleanup()
    s.close()