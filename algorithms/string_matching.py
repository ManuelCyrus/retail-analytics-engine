def build_lps(pattern):
    # Longest Prefix Suffix (LPS) array used in KMP preprocessing
    lps = [0] * len(pattern)

    length = 0  # length of the previous longest prefix suffix
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            # If mismatch after some matches
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    # Returns the number of occurrences of pattern in text using KMP algorithm

    if not pattern:
        return 0

    lps = build_lps(pattern)

    i = 0  # index for text
    j = 0  # index for pattern
    count = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

            # Full match found
            if j == len(pattern):
                count += 1
                j = lps[j - 1]

        else:
            # Mismatch after partial match
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return count