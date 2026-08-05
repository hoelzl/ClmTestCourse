// omega omega token delta
// j2 from 'macros.j2' import header_de
// {{ header_de("Schritt Ansatz Text Fall Inhalt") }}

// %% [markdown] lang="de" slide_id="caesar-encryption"
//
// ## Inhalt Beispiel Modul
//
// muster hinweis fall struktur aufgabe schritt daten modul aufgabe inhalt regel
// liste zahl hinweis modul klasse fall wert struktur abschnitt schritt inhalt
// klasse abschnitt regel regel hinweis struktur struktur beispiel liste hinweis
// klasse funktion text hinweis funktion wert inhalt modul beispiel
//
// regel hinweis ansatz modul thema hinweis thema zahl hinweis regel liste
// funktion aufgabe aufgabe abschnitt abschnitt beispiel muster ansatz liste
// zahl modul thema funktion modul text text wert funktion struktur hinweis
//
// daten
// aufgabe klasse fall
// daten

// %% [markdown] lang="de" slide_id="if-c-one-letters-z-z-then-it"
//
// abschnitt daten regel text inhalt wert struktur zahl daten hinweis wert daten
// aufgabe abschnitt schritt abschnitt
//
// - text beispiel daten inhalt hinweis liste text zahl ansatz muster funktion muster
// abschnitt funktion abschnitt zahl hinweis struktur regel
// thema daten beispiel modul zahl inhalt
// - abschnitt schritt muster thema ansatz abschnitt modul inhalt
// - klasse klasse ansatz zahl daten struktur liste regel struktur
//
// ansatz beispiel modul regel beispiel zahl abschnitt aufgabe schritt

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

// %% [markdown] lang="de" slide_id="test-your-implementation-some"
// fall daten schritt struktur struktur text klasse inhalt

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

// %% [markdown] lang="de" slide_id="write-a-function"
//
// muster schritt wert regel zahl
// inhalt beispiel liste abschnitt regel ansatz aufgabe daten wert fall
// regel text regel modul zahl thema text thema daten schritt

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

// %% [markdown] lang="de" slide_id="check-your-program-following"
// modul beispiel regel hinweis daten muster zahl daten struktur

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

// %% [markdown] lang="de" slide_id="now-write-functions-char"
//
// text muster inhalt modul schritt beispiel daten hinweis
// thema thema struktur beispiel regel hinweis daten thema
// ansatz aufgabe modul liste beispiel fall regel text liste daten ansatz liste
// thema zahl daten modul zahl fall wert hinweis hinweis aufgabe abschnitt fall
// inhalt fall struktur fall klasse daten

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

// %% [markdown] lang="de" slide_id="test-decodecaesar-pangram"
// abschnitt text inhalt muster daten hinweis abschnitt klasse

// %%
std::string decodedPangram{decodeCaesar(encodedPangram)};
std::cout << decodedPangram << std::endl;

// %%
std::string decodedVerlaine{decodeCaesar(encodedVerlaine)};
std::cout << decodedVerlaine << std::endl;

// %% [markdown] lang="de" slide_id="decrypt-the-following-text"
// inhalt hinweis struktur fall beispiel
// daten
// daten schritt modul schritt thema aufgabe
// muster schritt wert zahl schritt thema regel
// daten

// %% tags=["keep"]
std::string secretText{"SDFN PB ERA ZLWK ILYH GRCHQ OLTXRU MXJV\n"
                       "(SDQJUDP IURP QDVD'V VSDFH VKXWWOH SURJUDP)"};

// %%
std::cout << decodeCaesar(secretText) << std::endl;

// %% [markdown] lang="de" slide_id="the-functions-encodechar"
//
// liste muster modul modul hinweis ansatz inhalt beispiel wert hinweis abschnitt
// funktion liste fall wert inhalt schritt text beispiel struktur aufgabe klasse
// modul modul wert thema text schritt abschnitt muster regel daten muster zahl
// zahl daten abschnitt ansatz funktion funktion ansatz ansatz struktur hinweis
// hinweis aufgabe ansatz inhalt fall liste thema text daten schritt struktur
// ansatz modul fall ansatz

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

// %% [markdown] lang="de" slide_id="how-can-you-implement"
//
// abschnitt zahl fall text abschnitt wert fall inhalt wert fall
// wert struktur thema modul liste beispiel aufgabe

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

// %% [markdown] lang="de" slide_id="test-new-functions-using"
//
// text modul fall thema thema abschnitt thema zahl muster schritt regel
// funktion abschnitt muster zahl liste funktion abschnitt

// %%
std::cout << decodeCaesar2(secretText) << std::endl;

// %%
std::string encodedVerlaine2{encodeCaesar2(verlaine)};
std::cout << encodedVerlaine2 << std::endl;

// %% tags=["alt"]
std::cout << decodeCaesar2(encodedVerlaine2) << std::endl;

// %% tags=["alt"]
std::cout << decodeCaesar(encodedVerlaine2) << std::endl;

// %% [markdown] lang="de" slide_id="the-tests-may-reveal-a"
//
// abschnitt beispiel thema thema schritt aufgabe
// abschnitt inhalt fall modul schritt beispiel funktion klasse aufgabe ansatz
// funktion inhalt funktion wert abschnitt hinweis wert klasse funktion hinweis
// funktion zahl schritt liste ansatz muster abschnitt
//
// liste hinweis text liste thema abschnitt regel inhalt
// ansatz inhalt thema inhalt text hinweis liste zahl liste struktur
//
// fall inhalt liste hinweis liste muster aufgabe daten zahl muster text text
// daten klasse funktion abschnitt text inhalt modul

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


// %% [markdown] lang="de" slide_id="test-new-implementation"
// funktion hinweis wert modul beispiel struktur hinweis text struktur inhalt

// %%
std::cout << decodeCaesar2Fixed(secretText) << std::endl;

// %% [markdown] lang="de" slide_id="test-new-implementation-2"
// wert aufgabe hinweis beispiel wert beispiel daten aufgabe fall funktion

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
