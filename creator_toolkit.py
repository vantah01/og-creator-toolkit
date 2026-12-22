def video_duration(scenes):
    return sum(scenes)


def main():
    print("VANTAH Creator Toolkit")
    print("Video Duration Calculator")

    durations = input(
        "Enter scene lengths in seconds, separated by commas: "
    )

    try:
        scenes = [float(x) for x in durations.split(",")]

        if any(x < 0 for x in scenes):
            print("Scene lengths cannot be negative.")
            return

        total = video_duration(scenes)
        print(f"Total video duration: {total:.1f} seconds")

    except ValueError:
        print("Please enter valid numbers.")


if __name__ == "__main__":
    main()