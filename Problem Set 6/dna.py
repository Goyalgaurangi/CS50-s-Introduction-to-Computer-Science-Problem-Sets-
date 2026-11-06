
import csv
import sys


def main():

    # Check for command-line usage
    if len(sys.argv) != 3:
        print("Usage: python dna.py database.csv sequence.txt")
        sys.exit(1)

    # Read database file into a variable
    with open(sys.argv[1], "r") as file:
        reader = csv.DictReader(file)

        # Store all people in a list
        database = list(reader)

        # Get STR names from the first row (excluding name)
        strs = reader.fieldnames[1:]

    # Read DNA sequence file into a variable
    with open(sys.argv[2], "r") as file:
        sequence = file.read()

    # Find longest match of each STR in DNA sequence
    counts = {}

    for s in strs:
        counts[s] = longest_match(sequence, s)

    # Check database for matching profiles
    for person in database:

        match = True

        # Compare each STR count
        for s in strs:

            if int(person[s]) != counts[s]:
                match = False
                break

        # If all STR counts match
        if match:
            print(person["name"])
            return

    # If no person matches
    print("No match")


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for consecutive STR matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match
            else:
                break

        # Update longest run
        longest_run = max(longest_run, count)

    # Return longest run found
    return longest_run


# Run main function
main()
