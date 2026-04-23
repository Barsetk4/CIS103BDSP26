def main():
    thetext = """Python was conceived in the late 1980's by Netherlands programmer Guido Van Rossum and rolled out in 1991. Developing the language was a hobby project for Van Rossum to keep him occupied over Christmas, though he soon began implementing the language at his employer Centrum Wiskunde & Informatica (CWI). The name of the language was inspired by Monty Python's Flying Circus, and today users of this code often work in references to Monty Python. Python is one of the most popular programming languages in the world. As a scripting language that can automate a complex series of tasks, Python is used on the back end of many web applications, games, and digital and animated special effects. Sites like YouTube and Instagram are among some of the titans that rely on this language to support both front-end and back-end functionality.
"""

    print(thetext)

    print("\nOriginal length of the text:", len(thetext))

    cleaned_text = thetext.strip()
    print("Length after removing leading/trailing spaces:", len(cleaned_text))

    # Case-insensitive count of "the"
    count_the = cleaned_text.lower().count('the')
    print("Number of times 'the' appears:", count_the)

    # Check for words (case-insensitive)
    if 'little' in cleaned_text.lower():
        print("The word 'little' was found in the text.")
    else:
        print("The word 'little' was NOT found in the text.")

    if 'titan' in cleaned_text.lower():
        print("The word 'titan' was found in the text.")
    else:
        print("The word 'titan' was NOT found in the text.")

    # Find substring position
    position = cleaned_text.lower().find('appl')

    if position != -1:
        print("The substring 'appl' starts at position:", position, "(0-based index)")
    else:
        print("The substring 'appl' was NOT found in the text.")

    # Replace Python -> PYTHON
    text2 = cleaned_text.replace("Python", "PYTHON")

    print("\nModified text (after replacement):\n")
    print(text2)


if __name__ == "__main__":
    main()
