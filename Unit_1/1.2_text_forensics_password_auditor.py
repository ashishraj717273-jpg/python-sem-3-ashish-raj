# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 1
# Question    : 1.2

paragraph = ""
while paragraph == "":
    paragraph = input("Enter a multi-word paragraph: ").strip()
    if paragraph == "":
        print("Paragraph cannot be empty. Please try again.")

password = ""
while password == "":
    password = input("Enter a candidate password: ")
    if password == "":
        print("Password cannot be empty. Please try again.")

words = tuple(paragraph.split())
word_count = len(words)

sentence_count = 0
index = 0
while index < len(paragraph):
    character = paragraph[index]
    if character == "." or character == "!" or character == "?":
        if index + 1 == len(paragraph) or paragraph[index + 1].isspace():
            sentence_count += 1
        while index + 1 < len(paragraph) and paragraph[index + 1] in ".!?":
            index += 1
    index += 1

uppercase_count = 0
lowercase_count = 0
digit_count = 0
space_count = 0
special_count = 0
for character in paragraph:
    if character.isupper():
        uppercase_count += 1
    elif character.islower():
        lowercase_count += 1
    elif character.isdigit():
        digit_count += 1
    elif character.isspace():
        space_count += 1
    else:
        special_count += 1

palindrome_words = ""
reversed_words = ""
for word in words:
    cleaned_word = word.strip(".,;:!?\"'()[]{}")
    if len(cleaned_word) > 1 and cleaned_word.lower() == cleaned_word.lower()[::-1]:
        if palindrome_words != "":
            palindrome_words = palindrome_words + ", "
        palindrome_words = palindrome_words + cleaned_word
    reversed_words = reversed_words + word[::-1] + " "
reversed_words = reversed_words.strip()

masked_words = ""
email_count = 0
phone_count = 0
word_position = 0
while word_position < len(words):
    token = words[word_position]
    prefix = ""
    suffix = ""
    core = token
    while core != "" and not core[0].isalnum() and core[0] != "+":
        prefix = prefix + core[0]
        core = core[1:]
    while core != "" and not core[-1].isalnum():
        suffix = core[-1] + suffix
        core = core[:-1]

    if (core.startswith("+") and core[1:].isdigit()) or (core.isdigit() and len(core) >= 4):
        digits = core[1:] if core.startswith("+") else core
        group_tokens = token
        group_prefix = prefix
        group_suffix = suffix
        next_position = word_position + 1
        while group_suffix == "" and next_position < len(words):
            following = words[next_position]
            following_prefix = ""
            following_suffix = ""
            following_core = following
            while following_core != "" and not following_core[0].isalnum():
                following_prefix = following_prefix + following_core[0]
                following_core = following_core[1:]
            while following_core != "" and not following_core[-1].isalnum():
                following_suffix = following_core[-1] + following_suffix
                following_core = following_core[:-1]
            if following_prefix == "" and following_core.isdigit():
                digits = digits + following_core
                group_tokens = group_tokens + " " + following
                group_suffix = following_suffix
                next_position += 1
            else:
                break
        if len(digits) >= 7:
            masked_words = (
                masked_words
                + group_prefix
                + "*" * (len(digits) - 4)
                + digits[-4:]
                + group_suffix
                + " "
            )
            phone_count += 1
        else:
            masked_words = masked_words + group_tokens + " "
        word_position = next_position
        continue

    if "@" in core and "." in core[core.find("@") + 1:]:
        at_position = core.find("@")
        local_part = core[:at_position]
        domain_part = core[at_position + 1:]
        dot_position = domain_part.rfind(".")
        domain_name = domain_part[:dot_position]
        extension = domain_part[dot_position + 1:]
        if len(local_part) > 2:
            masked_local = local_part[0] + "*" * (len(local_part) - 2) + local_part[-1]
        else:
            masked_local = "*" * len(local_part)
        if len(domain_name) > 2:
            masked_domain = domain_name[0] + "*" * (len(domain_name) - 2) + domain_name[-1]
        else:
            masked_domain = "*" * len(domain_name)
        masked_words = (
            masked_words
            + prefix
            + masked_local
            + "@"
            + masked_domain
            + "."
            + extension
            + suffix
            + " "
        )
        email_count += 1
        word_position += 1
        continue

    masked_words = masked_words + token + " "
    word_position += 1

masked_words = masked_words.strip()

if len(password) > 4:
    password_preview = password[:2] + "*" * (len(password) - 4) + password[-2:]
else:
    password_preview = "*" * len(password)

has_uppercase = False
has_lowercase = False
has_digit = False
has_symbol = False
has_space = False
for character in password:
    if character.isupper():
        has_uppercase = True
    elif character.islower():
        has_lowercase = True
    elif character.isdigit():
        has_digit = True
    elif character.isspace():
        has_space = True
    else:
        has_symbol = True

rule_length = len(password) >= 10
rule_mixed_case = has_uppercase and has_lowercase
rule_digit = has_digit
rule_symbol = has_symbol
rule_no_spaces = not has_space

score = 0
if rule_length:
    score += 1
if rule_mixed_case:
    score += 1
if rule_digit:
    score += 1
if rule_symbol:
    score += 1
if rule_no_spaces:
    score += 1

if score == 5:
    strength = "Very Strong"
elif score == 4:
    strength = "Strong"
elif score == 3:
    strength = "Moderate"
elif score == 2:
    strength = "Weak"
else:
    strength = "Very Weak"

print()
print("=" * 78)
print("TEXT FORENSICS & PASSWORD POLICY REPORT".center(78))
print("=" * 78)
print("\n[1] TEXT SUMMARY")
print(f"  Word count      : {word_count}")
print(f"  Sentence count  : {sentence_count}")
print(f"  Total characters: {len(paragraph)}")
print("\n[2] CHARACTER BREAKDOWN")
print(f"  {'Uppercase letters':<20}: {uppercase_count}")
print(f"  {'Lowercase letters':<20}: {lowercase_count}")
print(f"  {'Digits':<20}: {digit_count}")
print(f"  {'Spaces':<20}: {space_count}")
print(f"  {'Special symbols':<20}: {special_count}")
print("\n[3] PALINDROME WORDS")
if palindrome_words != "":
    print("  " + palindrome_words)
else:
    print("  No palindrome words found.")
print("\n[4] REVERSED WORDS")
print("  " + reversed_words)
print("\n[5] MASKED PREVIEW")
print("  " + masked_words)
print(f"  Emails masked: {email_count}, phone numbers masked: {phone_count}")
print(f"  Password preview: {password_preview}")
print("\n[6] PASSWORD POLICY AUDIT")
print(f"  1. [{'PASS' if rule_length else 'FAIL'}] Length is at least 10 characters")
print(f"  2. [{'PASS' if rule_mixed_case else 'FAIL'}] Contains both uppercase and lowercase letters")
print(f"  3. [{'PASS' if rule_digit else 'FAIL'}] Contains at least one digit")
print(f"  4. [{'PASS' if rule_symbol else 'FAIL'}] Contains at least one special symbol")
print(f"  5. [{'PASS' if rule_no_spaces else 'FAIL'}] Contains no spaces")
print(f"\n  Strength score: {score}/5 - {strength}")
print("=" * 78)
