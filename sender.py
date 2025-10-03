import serial
import time
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=str, default="/dev/ttyUSB0", help="Serial port")
    parser.add_argument("--baud", type=int, default=9600, help="Baud rate")
    parser.add_argument(
        "--msg", type=str, default="Hello HC-05", help="Message to send"
    )
    parser.add_argument(
        "--hz", type=float, default=5.0, help="Send frequency (times per second)"
    )
    args = parser.parse_args()

    interval = 1.0 / args.hz

    ser = serial.Serial(args.port, args.baud, timeout=1)
    print(
        f"Sending '{args.msg}' to {args.port} at {args.baud} baud, {args.hz} times/sec"
    )

    try:
        while True:
            msg = args.msg + "\n"
            ser.write(msg.encode("utf-8"))
            print(f"Sent: {msg.strip()}")
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nStopped")
    finally:
        ser.close()


if __name__ == "__main__":
    main()
