import RPi.GPIO as GPIO
import os
import time
import sys

from isodate import duration

try:
    import RPi.GPIO as GPIO

    LED_RED = pick_a_pin_num1
    LED_BLUE = pick_a_pin_num2
    LED_GREEN = pick_a_pin_num3
    LED_WHITE = pick_a_pin_num4
    LED_YELLOW = pick_a_pin_num5
    FAN = pick_a_pin_num6
    SENSOR = pick_a_pin_num7

    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    led_pins = [LED_RED, LED_BLUE, LED_GREEN, LED_WHITE, LED_YELLOW]
    for pin in led_pins:
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)

    GPIO_AVAILABLE = True
    print("GPIO succesfully initialized")

except ImportError:
    GPIO_AVAILABLE = False
    print("GPIO unavailable")
    LED_RED, LED_BLUE, LED_GREEN, LED_WHITE, LED_YELLOW = pick_a_pin_num1, pick_a_pin_num2, pick_a_pin_num3, pick_a_pin_num4, pick_a_pin_num5

def turn_leds_off():
    if GPIO_AVAILABLE:
        for pin in [LED_RED, LED_BLUE, LED_GREEN, LED_WHITE, LED_YELLOW]:
            GPIO.output(pin, GPIO.LOW)
    print(f"LEDS TURNED OFF")

def blink_led(pin, duration = 0.5, blinks = 3):
    if GPIO_AVAILABLE:
        for _ in range(blinks):
            GPIO.output(pin, GPIO.HIGH)
            time.sleep(duration)
            GPIO.output(pin, GPIO.LOW)
            time.sleep(0.2)
    else:
        print(f"LED {pin} blinking {blinks} times")

def light_led(pin, state = True):
    if GPIO_AVAILABLE:
        GPIO.output(pin, state)
    else:
        status = "ON" if state else "OFF"
        print(f"LED {pin} is {status}")

def set_normal_state():
    if GPIO_AVAILABLE:
        for pin in [LED_RED, LED_BLUE, LED_GREEN, LED_WHITE, LED_YELLOW]:
            GPIO.output(pin, GPIO.LOW)
        GPIO.output(LED_GREEN, GPIO.HIGH)
    else:
        print("System in normal state (for now...)")

def FAN_METHOD():
    if GPIO_AVAILABLE:
        GPIO.output(LED_GREEN, GPIO.LOW)

    try:
        signal = temp_sensor()  

        too_hot = (signal is True) or (signal == "TOO_HOT")
        if too_hot:
            print(f"Temp sensor signal received: {signal} (too hot)")

            if GPIO_AVAILABLE:
                GPIO.output(FAN_PIN, GPIO.HIGH) 

                start_time = time.time()
                while time.time() - start_time < 3:
                    GPIO.output(LED_RED, GPIO.HIGH)
                    time.sleep(0.3)
                    GPIO.output(LED_RED, GPIO.LOW)
                    time.sleep(0.3)
            else:
                print("FAN_PIN ON (simulated)")
                print("LED_RED flashing for 3 seconds")

            return "Over-temperature signal detected"

        print(f"Temp sensor signal received: {signal} (normal)")
        return "No over-temperature signal"

    finally:
        set_normal_state()

def TEMP_SENSOR():
    if GPIO_AVAILABLE:
        return bool(GPIO.input(SENSOR))

    print("temp_sensor(): GPIO unavailable (simulated False)")
    return False

def fan_on_10_seconds():
    print("Fan ON for 10 sec")
    if GPIO_AVAILABLE:
        GPIO.output(FAN_PIN, GPIO.HIGH)
        time.sleep(10)
        GPIO.output(FAN_PIN, GPIO.LOW)
    else:
        time.sleep(10)
        print("Fan OFF")
    return "Fan cycle finished"

def print_sensor_values(interval=0.5):
    stop_event = threading.Event()

    def wait_for_stop():
        while not stop_event.is_set():
            try:
                user_text = input().strip()
            except (EOFError, KeyboardInterrupt):
                stop_event.set()
                return
            if user_text.upper() == "STOP":
                stop_event.set()

    print('Type "STOP" and press Enter to end the current test')

    input_thread = threading.Thread(target=wait_for_stop, daemon=True)
    input_thread.start()

    while not stop_event.is_set():
        value = temp_sensor()
        print(f"Current Temp: {value}")
        time.sleep(interval)

    return "Sensor readout stopped"

def led_pin_test(duration=2.0):
    print("LED TEST")
    if GPIO_AVAILABLE:
        GPIO.output(LED_GREEN, GPIO.LOW)
        for pin in [LED_RED, LED_BLUE, LED_WHITE, LED_YELLOW]:
            GPIO.output(pin, GPIO.HIGH)
        time.sleep(duration)
        for pin in [LED_RED, LED_BLUE, LED_WHITE, LED_YELLOW]:
            GPIO.output(pin, GPIO.LOW)
    set_normal_state()
    return "LED test complete"

def menu():
    print("\n" + "="*50)
    print("        T E S T  M E N U")
    print("="*50)
    print("1. FAN TEST")
    print("2. SENSOR TEST")
    print("3. BASIC LED TEST")
    print("4. Exit Program")
    print("=" * 50)

def get_userchoice():
    while True:
        try:
            choice = input("\nEnter the feature you would like to test: ").strip()
            if not choice:

                print("Please enter a VALID number.")
                continue

            choice_number = int(choice)
            if 1 <= choice_number <= 4:
                return choice_number
            else:
                print("Please enter a VALID number.")

        except ValueError:
            print("Please enter a VALID number.")

def main():
    print(f"TESTING DEMO")

    set_normal_state()

    while True:
        menu()
        choice = get_userchoice()

        if choice == 1:
            print("Fan ON (turn off in 10 seconds)")
            test_message = 

        elif choice == 2:
            print("Live feed of temp values from sensor (hopefully)")
            test_message = 

        elif choice == 3:
            print("Basic LED test")
            test_message = 

        elif choice == 4:
            print("EXITING PROGRAM")
            break

        input(f"\nPress Enter to Continue...")

def clean_mane():
    if GPIO_AVAILABLE:
        turn_leds_off()
        GPIO.cleanup()

if __name__ == "__main__":
        try:
            main()
        finally:
            clean_mane()
