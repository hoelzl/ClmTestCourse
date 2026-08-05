// omega omega token delta
// j2 from 'macros.j2' import header_en
// {{ header_en("Task Data Task Text Text") }}

// %% [markdown] lang="en" slide_id="caesar-encryption"
//
// ## Content Class Structure
//
// number function number class task list list pattern rule section
// text function section content rule list structure section
// function class hint list value topic number text pattern value function
// example value number function module example example rule data
//
// example section structure class hint pattern class
// number number case hint structure step text approach rule module step
// example module example module data section function list example case pattern
//
// data
// task class case class
// data

// %% [markdown] lang="en" slide_id="if-c-one-letters-z-z-then-it"
//
// text list case structure structure module rule section section list case
// step number function section
//
// - topic rule case rule data topic data step content section list value
// value task module step hint content data step data step text example section
// task pattern
// - example class hint section class topic number
// - task pattern approach text module case example module
//
// example list data module class case class value

// %% tags=["keep"]
const std::string lettersInAlphabeticalOrder{"ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"};
const std::string lettersInEncodedOrder{"DEFGHIJKLMNOPQRSTUVWXYZABC1234567890"};

// %%
#include <algorithm> // For std::find
#include <string>

char encodeChar(char c)
{
    // omega node gamma item
    char cToUpper = toupper(c);
    auto pos = lettersInAlphabeticalOrder.find(cToUpper);

    if (pos != std::string::npos)
    {
        return lettersInEncodedOrder[pos];
    }
    else
    {
        return '\0'; // Indicates character should be deleted
    }
}

// %% [markdown] lang="en" slide_id="test-your-implementation-some"
// topic structure value text rule pattern list

// %% tags=["keep"]
#include <iostream>

// %%
std::cout << encodeChar('a') << std::endl;

// %%
std::cout << encodeChar('x') << std::endl;

// %% tags=["alt"]
std::cout << encodeChar('3') << std::endl;

// %% tags=["alt"]
std::cout << std::boolalpha << (encodeChar('!') == '\0') << std::endl;

// %% [markdown] lang="en" slide_id="write-a-function"
//
// module topic list
// value step approach module value approach text structure content list module
// text example structure content topic pattern case

// %%
#include <sstream>
#include <string>

std::string encodeCaesar(const std::string& text)
{
    std::stringstream encoded;
    for (char c : text)
    {
        if (char encodedChar{encodeChar(c)}; encodedChar != '\0')
        { // Only append if character was encoded
            encoded << encodedChar;
        }
    }
    return encoded.str();
}

// %% [markdown] lang="en" slide_id="check-your-program-following"
// pattern pattern structure step case module example

// %% tags=["keep"]
std::string pangram{"Sphinx of black quartz, judge my vow!"};

// %%
std::string encodedPangram{encodeCaesar(pangram)};
std::cout << encodedPangram << std::endl;

// %% tags=["alt"]
std::string sortedPangram{encodedPangram};
std::sort(sortedPangram.begin(), sortedPangram.end());
std::cout << sortedPangram << std::endl;

// %% tags=["alt"]
sortedPangram.erase(std::unique(sortedPangram.begin(), sortedPangram.end()), sortedPangram.end());
std::cout << sortedPangram << " (length = " << sortedPangram.size() << ")" << std::endl;

// %% tags=["keep"]
std::string verlaine{"1. Les sanglots longs\n"
                     "2. Des violons\n"
                     "3. De l'automne\n"
                     "4. Blessent mon coeur\n"
                     "5. D'une langueur\n"
                     "6. Monotone.\n"
                     "\n"
                     "(Verlaine, 1866)\n"
                     "Gesendet vom BBC 1944-06-01 um Operation Overlord anzukündigen\n"
};

// %%
std::string encodedVerlaine{encodeCaesar(verlaine)};
std::cout << encodedVerlaine << std::endl;

// %% [markdown] lang="en" slide_id="now-write-functions-char"
//
// value data section list step pattern function module
// task section rule pattern example text step hint structure
// task number case class case class section task function text module content module
// case class task step data case hint hint step list step hint example

// %%
char decodeChar(char c)
{
    auto pos = lettersInEncodedOrder.find(c);
    if (pos != std::string::npos)
    {
        return lettersInAlphabeticalOrder[pos];
    }
    else
    {
        return c; // Return unchanged if not a letter or digit
    }
}

// %%
std::string decodeCaesar(const std::string& text)
{
    std::stringstream decodedText;

    for (char c : text)
    {
        decodedText << decodeChar(c);
    }
    return decodedText.str();
}

// %% [markdown] lang="en" slide_id="test-decodecaesar-pangram"
// list hint hint content text number text function class

// %%
std::string decodedPangram{decodeCaesar(encodedPangram)};
std::cout << decodedPangram << std::endl;

// %%
std::string decodedVerlaine{decodeCaesar(encodedVerlaine)};
std::cout << decodedVerlaine << std::endl;

// %% [markdown] lang="en" slide_id="decrypt-the-following-text"
// value data example hint module
// data
// data step module step topic task function
// pattern step value number step topic rule pattern
// data

// %% tags=["keep"]
std::string secretText{"SDFN PB ERA ZLWK ILYH GRCHQ OLTXRU MXJV\n"
                       "(SDQJUDP IURP QDVD'V VSDFH VKXWWOH SURJUDP)"};

// %%
std::cout << decodeCaesar(secretText) << std::endl;

// %% [markdown] lang="en" slide_id="the-functions-encodechar"
//
// section module module list rule rule value function text list data text number
// section class hint hint case structure example data content value section
// list topic task value section data rule approach section topic hint list data
// hint example class content case function task task value hint topic case
// list value topic list text structure rule text module module example structure
// example data

// %%
char rotNChars(char c, int n, bool keepNonLetters = false)
{
    char cToUpper = toupper(c);
    auto pos = lettersInAlphabeticalOrder.find(cToUpper);

    if (pos != std::string::npos)
    {
        size_t targetIndex = (pos + n) % lettersInAlphabeticalOrder.length();
        return lettersInAlphabeticalOrder[targetIndex];
    }
    else if (keepNonLetters)
    {
        return cToUpper;
    }
    else
    {
        return '\0'; // Return empty character for non-letters when not keeping them
    }
}

// %% [markdown] lang="en" slide_id="how-can-you-implement"
//
// approach approach structure class list module data task structure
// task case content

// %%
std::string encodeCaesar2(const std::string& text)
{
    std::stringstream encodedText;
    for (char c : text)
    {
        if (char encodedChar{rotNChars(c, 3)}; encodedChar != '\0')
        {
            encodedText << encodedChar;
        }
    }
    return encodedText.str();
}

// %%
std::string decodeCaesar2(const std::string& text)
{
    std::stringstream decodedText;
    for (char c : text)
    {
        decodedText << rotNChars(c, -3, true);
    }
    return decodedText.str();
}

// %% [markdown] lang="en" slide_id="test-new-functions-using"
//
// topic module data task topic rule approach class content
// task section value class list step topic hint example

// %%
std::cout << decodeCaesar2(secretText) << std::endl;

// %%
std::string encodedVerlaine2{encodeCaesar2(verlaine)};
std::cout << encodedVerlaine2 << std::endl;

// %% tags=["alt"]
std::cout << decodeCaesar2(encodedVerlaine2) << std::endl;

// %% tags=["alt"]
std::cout << decodeCaesar(encodedVerlaine2) << std::endl;

// %% [markdown] lang="en" slide_id="the-tests-may-reveal-a"
//
// step section step task
// task value number pattern value rule example function rule step
// hint structure module list case step task topic section topic hint
//
// structure list rule approach content rule example step
// pattern text structure approach rule section value class
//
// example number rule text function pattern step structure step data
// list function section class data topic number

// %%
#include <cctype> // For std::isdigit, std::toupper

// %%
char rotNCharsFixed(char c, int n, bool keepNonLetters = false)
{
    std::string letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    char cToUpper = std::toupper(c);
    auto pos = letters.find(cToUpper);

    if (pos != std::string::npos)
    {
        size_t targetIndex{(pos + n + letters.length()) % letters.length()};
        return letters[targetIndex];
    }
    else if (std::isdigit(c) || keepNonLetters)
    {
        return cToUpper;
    }
    else
    {
        return '\0'; // Return empty character for non-letters and non-digits when not
                     // block item beta
    }
}

// %%
std::string encodeCaesar2Fixed(const std::string& text)
{
    std::stringstream encodedText;
    for (char c : text)
    {
        if (char encodedChar{rotNCharsFixed(c, 3)}; encodedChar != '\0')
        {
            encodedText << encodedChar;
        }
    }
    return encodedText.str();
}

// %%
std::string decodeCaesar2Fixed(const std::string& text)
{
    std::stringstream decodedText;
    for (char c : text)
    {
        decodedText << rotNCharsFixed(c, -3, true);
    }
    return decodedText.str();
}


// %% [markdown] lang="en" slide_id="test-new-implementation"
// pattern function section class case pattern example step

// %%
std::cout << decodeCaesar2Fixed(secretText) << std::endl;

// %% [markdown] lang="en" slide_id="test-new-implementation-2"
// data task class example example structure text value number

// %%
std::string encodedVerlaine2Fixed = encodeCaesar2Fixed(verlaine);
std::cout << encodedVerlaine2Fixed << std::endl;

// %%
std::cout << decodeCaesar2Fixed(encodedVerlaine2Fixed) << std::endl;

// %%
std::cout << decodeCaesar(encodedVerlaine2Fixed) << std::endl;

// %% tags=["keep"]
#include <cassert>

// %% tags=["alt"]
assert(encodeCaesar(pangram) == encodeCaesar2Fixed(pangram));

// %% tags=["alt"]
assert(encodeCaesar(verlaine) == encodeCaesar2Fixed(verlaine));

// %% tags=["alt"]
assert(decodeCaesar(encodedVerlaine) == decodeCaesar2Fixed(encodedVerlaine));

// %% tags=["alt"]
assert(decodeCaesar(encodedVerlaine2Fixed) == decodeCaesar2Fixed(encodedVerlaine2Fixed));
