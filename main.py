from machine import Pin

led = Pin(0, Pin.OUT)
led.value(0)

print("hello from raspberry pi pico")

while True:
    cmd = input("Enter command (on/off): ").strip().lower()
    if cmd == "on":
        led.value(1)
        print("LED is ON")
    elif cmd == "off":
        led.value(0)
        print("LED is OFF")
    else:
        print("Unknown command. Type 'on' or 'off'.")