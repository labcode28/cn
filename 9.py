9. Write a program for frame sorting techniques used in buffers
Procedure:
1.Start the program.
2.Ask user how many frames they want.
3.For each frame:
 •Give it a random sequence number (like packet order in transmission).
 •Take input for the frame data (contents).
 •Store both (seq_no + info) together.
4.Sort the frames by their sequence numbers (so they are in correct order).
5.Print the frames in order (sequence number + contents).
import random

# Define the Frame class
class Frame:
    def __init__(self, seq_no, info):
        self.seq_no = seq_no
        self.info = info


# Sort function to sort frames by sequence number
def sort_frames(frames):
    n = len(frames)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            if frames[j].seq_no > frames[j + 1].seq_no:
                frames[j], frames[j + 1] = frames[j + 1], frames[j]
                swapped = True

        if not swapped:
            break  # If no swaps were made, the list is sorted


# Main function
def main():
    # Input: Number of frames
    n = int(input("Enter the number of frames: "))

    # Generate random sequence numbers and input frame contents
    frames = []

    for i in range(n):
        seq_no = random.randint(1, 100)
        info = input(f"Enter the frame contents for sequence number {seq_no}: ")
        frames.append(Frame(seq_no, info))

    # Sort frames by sequence number
    sort_frames(frames)

    # Output: Display frames in sorted order
    print("\nThe frames in sequence are:")

    for frame in frames:
        print(f"Sequence Number: {frame.seq_no}, Frame Contents: {frame.info}")


if __name__ == "__main__":
    main()
