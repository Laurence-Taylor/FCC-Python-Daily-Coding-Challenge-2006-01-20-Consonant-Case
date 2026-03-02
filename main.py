def to_consonant_case(s):
    # declare a set of vowels
    vowels_set = set('aeiouAEIOU')
    # declase a set of consonants
    consonant_set = set('qwrtypsdfghjklzxcvbnmQWRTYPSDFGHJKLZXCVBNM')
    # init variable new_s to return in empty string
    new_s = ''
    # iterate over each character
    for char in s:
        # if character a vowel
        if char in vowels_set: new_s += char.lower()
        # if character a consonant
        elif char in consonant_set: new_s += char.upper()
        # if character a dash 
        elif char == '-': new_s += '_'
        # other cases
        else: new_s += char

    return new_s

if __name__ == '__main__':
    print(to_consonant_case("helloworld"))
    print('---------')
    print(to_consonant_case("HELLOWORLD"))
    print('---------')
    print(to_consonant_case("_hElLO-WOrlD-"))
    print('---------')
    print(to_consonant_case("_~-generic_~-variable_~-name_~-here-~_"))