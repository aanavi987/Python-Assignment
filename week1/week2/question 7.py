"""
Program: Character Frequency Counter in a Sentence

"""


# FUNCTION DEFINITION


def key_value(sentence):
    """
    This function counts frequency of each character in a sentence.

    Parameter:
        sentence (str): Input sentence

    Returns:
        dict: Character frequency dictionary (excluding spaces)
    """

    # Dictionary to store character counts
    result = {}

    # Loop through each character in sentence
    for char in sentence:

        # Ignore spaces
        if char != " ":

            if char in result:
                result[char] += 1  # increase count
            else:
                result[char] = 1   # initialize count

    return result



# INPUT SECTION


sentence = input("Enter the sentence: ")


# OUTPUT SECTION


print("\nCharacter Frequency:")
print(key_value(sentence))