import serial
import time
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=str, default="/dev/rfcomm0", help="Serial port")
    parser.add_argument("--baud", type=int, default=9600, help="Baud rate")
    parser.add_argument(
        "--window",
        type=float,
        default=1.0,
        help="Time window in seconds for frequency count",
    )
    args = parser.parse_args()

    ser = serial.Serial(args.port, args.baud, timeout=1)
    print(f"Listening on {args.port} at {args.baud} baud")

    total_bytes = 0
    msg_count = 0
    start_time = time.time()

    try:
        while True:
            line = ser.readline()
            if line:
                total_bytes += len(line)
                msg_count += 1

            now = time.time()
            if now - start_time >= args.window:
                freq = msg_count / (now - start_time)
                print(
                    f"Received {msg_count} msgs ({freq:.2f} Hz), {total_bytes} bytes total"
                )
                start_time = now
                msg_count = 0
    except KeyboardInterrupt:
        print("\nStopped")
    finally:
        ser.close()


if __name__ == "__main__":
    main()
