# Test Number 1: Add a New Human

## Case 1: Valid Input

**Inputs:**

- First Name (string): `Bobby`
- Last Name (string): `Lee`
- Age (string): `57`

**Output:**

```text
Human added successfully!
Name:      Bobby Lee
Age:       57
ID:        7666
Email:     bobby.lee7666@marsmission.com
Password:  h9$S2Q!$
Pod:       Pod B - 4
Note:      Is a published author.
```

## Case 2: Invalid First Name

**Input:**

- First Name (string): `211` or a symbol

**Output:**

```text
Invalid name. Please use letters only.
(Prompt) First Name
```

## Case 3: Invalid Age

**Input:**

- Age (string): `0`, a letter, a symbol, or a negative number such as `-1`, `-2`, `-3`, or `-4`

**Output:**

```text
Invalid age. Please enter a valid number.
(Prompt) Age:
```

# Test Number 2: Search for a Human

## Case 1: Existing Last Name

**Input:**

- Last Name (string): `Snow`

**Output:**

```text
Snow, John | Pod: Pod A - 1
Notes: Claims to have seen a UFO once.
```

## Case 2: Unrecognized Last Name

**Input:**

- Last Name (string): a name that does not exist, or letters and symbols

**Output:**

```text
No humans found with that last name.
```

# Test Number 3: Admin Report

## Case 1: Incorrect Password

**Input:**

- Password (string): wrong password

**Output:**

```text
Incorrect password. Access denied.
```

## Case 2: Correct Password

**Input:**

- Password (string): `Mars2026`

**Output:**

The report is displayed in columns:

- ID
- First Name
- Last Name
- Email
- Password
