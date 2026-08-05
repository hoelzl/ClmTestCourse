# j2 from 'macros.j2' import header_de
# {{ header_de("Funktion Klasse Inhalt Struktur") }}

# %% [markdown] lang="de" tags=["subslide"] slide_id="functions"
#
# ## Aufgabe Fall


# %%
def my_round(n):
    return int(n + 0.5)


# %% tags=["keep"]
print(my_round(0.5), my_round(1.5), my_round(2.5), my_round(3.5))


# %%
def greeting(name):
    print("Hallo ", name, "!", sep="")


# %%
greeting("Max")

# %% [markdown] lang="de" tags=["subslide"] slide_id="mini-workshop"
#
# ### Wert Thema

# %%
number = 5
number.bit_length()

# %%
"Foo".lower()

# %%
# omega alpha token


# %% [markdown] lang="de" tags=["subslide"] slide_id="methods"
#
# ### Modul Text Zahl Zahl Daten Aufgabe Daten


# %%
def say_hi(greeting, name="world", end="."):
    print(greeting + " " + name + end)


# %%
say_hi("Hello")
say_hi("Hi", "Joe")
say_hi("What's up", "Jane", "?")
say_hi("Hello", end="!")
say_hi(name="Jill", greeting="Howdy")


# %% [markdown] lang="de" tags=["subslide"] slide_id="default-and-keyword-arguments"
#
# ### Schritt Text Schritt

# %% [markdown] lang="de" tags=["subslide"] slide_id="type-annotations"
#
# ### Schritt Text Schritt

# %%
def mult(a: int, b: float):
    return a * b


# %%
mult(3, 2.0)

# %% [markdown] lang="de" slide_id="type-annotations-only"
#
# text struktur aufgabe aufgabe funktion fall zahl ansatz thema daten text hinweis
# liste aufgabe fall daten

# %%
mult("a", 3)

# %% [markdown] lang="de" tags=["subslide"] slide_id="type-annotations-can-contain"
#
# inhalt text zahl zahl schritt liste schritt muster zahl wert text ansatz liste
# zahl abschnitt abschnitt daten zahl modul modul aufgabe beispiel daten
# beispiel liste

# %%
from typing import Optional


def my_append(lhs: list[int], rhs: Optional[int]):
    # beta token delta beta gamma
    if rhs:
        lhs.append(rhs)


# %% tags=["subslide"] slide_id="my-list"
my_list = [1, 2, 3]
my_append(my_list, None)
my_list

# %%
my_append(my_list, 4)
my_list
