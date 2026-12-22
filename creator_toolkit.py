
import math


def video_duration(scenes):
    return sum(scenes)


def main():
    print("VANTAH Creator Toolkit")
    print("Video Duration Calculator")

    try:
        raw = input("Scene lengths in seconds, separated by commas: ")
        scenes = [float(x) for x in raw.split(",")]
        target = float(input("Target length in seconds: "))

        if any(not math.isfinite(x) or x < 0 for x in scenes):
            print("Scene lengths must be finite, non-negative numbers.")
            return

        if not math.isfinite(target) or target <= 0:
            print("Target length must be a positive, finite number.")
            return

        total = video_duration(scenes)
        difference = target - total

        print(f"Total video duration: {total:.1f} seconds")

        if difference > 0:
            print(f"Time remaining: {difference:.1f} seconds")
        elif difference < 0:
            print(f"Over target by: {-difference:.1f} seconds")
        else:
            print("Right on target!")

    except ValueError:
        print("Please enter valid numbers.")


if __name__ == "__main__":
    main()