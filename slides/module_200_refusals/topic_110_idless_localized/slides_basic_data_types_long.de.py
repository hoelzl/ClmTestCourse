# j2 from 'macros.j2' import header_de
# {{ header_de("Muster Wert Struktur Aufgabe") }}

# %% [markdown] lang="de" tags=["slide"] slide_id="numbers-and-arithmetic"
#
# fall abschnitt aufgabe

# %%
17 + 4

# %%
1.5 + 7.4

# %%
1 + 2 * 3

# %% tags=["subslide"] slide_id="type"
type(1)

# %%
type(1.0)

# %%
type("1")

# %% tags=["subslide"] slide_id="big-integer-arithmetic"
10000000000000000000000000000000000000000000000000 + 1

# %%
type(10000000000000000000000000000000000000000000000000)

# %% [markdown] lang="de" tags=["subslide"] slide_id="strings"
#
# ## Struktur Fall

# %%
"Hello, world!"

# %% lang="de" tags=["subslide"] slide_id="fmt-off"
# regel fall
'Das ist ein Text'
# regel beispiel

# %%
str(1 + 2)

# %% tags=["subslide"] slide_id="string-concatenation"
"1" + "2"

# %% lang="de" slide_id="some-text"
"""Ein Text,
der über mehrere Zeilen geht."""

# %% lang="de" slide_id="literal-strings-can"
"Benachbarte " "Stringliterale " "werden zusammengefügt"

# %% [markdown] lang="de" tags=["subslide"] slide_id="displaying-values-print"
#
# ## Klasse Wert Funktion Thema Schritt Ansatz Daten
#
# fall daten daten abschnitt ansatz modul hinweis struktur hinweis text
#
# klasse daten fall abschnitt wert muster thema thema liste ansatz text muster
# struktur

# %%
print(123)

# %%
print("Hello, world!")

# %% lang="de"
print("Der Wert von 1 + 1 ist", 1 + 1, ".")

# %% lang="de"
print("Der Wert von 1 + 1 ist", 1 + 1, ".", sep="")

# %%
print("a", end=", ")
print("b", end=", ")
print("c")

# %% [markdown] lang="de" tags=["subslide"] slide_id="variables"
#
# ### Regel Wert

# %%
answer = 42

# %%
my_value = answer + 2

# %% [markdown] lang="de" tags=["slide"] slide_id="variables-2"
#
# ## Regel Wert
#
# ansatz zahl klasse wert hinweis text inhalt text daten wert modul zahl modul
#
# abschnitt thema schritt
# - funktion ansatz inhalt aufgabe zahl daten wert fall wert abschnitt
# - schritt struktur regel klasse daten klasse daten abschnitt
#
# thema abschnitt abschnitt liste fall zahl regel hinweis
# muster modul beispiel muster funktion thema daten aufgabe
# wert regel daten klasse

# %% [markdown] lang="de" tags=["subslide"] slide_id="types"
#
# ## Modul

# %%
type(123)

# %%
type("Foo")

# %%
answer = 42
print(type(answer))
answer = "Hallo!"
print(type(answer))

# %% [markdown] lang="de" tags=["subslide"] slide_id="predefined-functions"
#
# ### Schritt Daten Struktur Struktur

# %%
print("Hello, world!")

# %%
int("123")

# %%
int(3.8)

# %%
round(4.4)

# %%
round(4.6)

# %% tags=["keep"]
print(round(0.5), round(1.5), round(2.5), round(3.5))

# %% [markdown] lang="de" tags=["slide", "workshop"] slide_id="mini-workshop-built-functions"
#
# ## Thema Inhalt Ansatz Muster Schritt Wert
#
# wert klasse hinweis modul liste beispiel muster thema wert modul wert zahl liste struktur
# wert funktion abschnitt inhalt text abschnitt klasse abschnitt text modul klasse liste
# klasse regel funktion
# wert daten zahl regel beispiel fall muster aufgabe thema klasse wert regel funktion
# thema struktur hinweis zahl klasse

# %% [markdown] lang="de" tags=["subslide"] slide_id="convert-number-1-5-into-string"
#
# hinweis zahl ansatz liste ansatz muster inhalt

# %%
str(1.5)

# %% [markdown] lang="de" slide_id="find-maximum-numbers-2-5-1-7"
#
# text ansatz funktion funktion muster zahl liste beispiel funktion schritt muster

# %%
max(2.5, 1.7)

# %% [markdown] lang="de" tags=["subslide"] slide_id="convert-string-1-234-into"
#
# inhalt ansatz modul aufgabe ansatz inhalt zahl funktion abschnitt funktion struktur
# beispiel

# %%
float("1.234") + 2.345

