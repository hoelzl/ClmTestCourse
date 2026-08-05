# j2 from 'macros.j2' import header_de
# {{ header("Block Alpha", "Beta Gamma" }}


# %% [markdown] lang="de" tags=["subslide"] slide_id="signature"
#
# ## Abschnitt
#
# aufgabe beispiel daten funktion funktion inhalt hinweis hinweis zahl
# struktur fall funktion regel regel beispiel
#
# schritt daten schritt schritt klasse ansatz aufgabe hinweis muster thema
# funktion

# %% tags=["keep"]
def say_hi(greeting, name="world", end="."):
    print(greeting + " " + name + end)


# %%
# token block token omega alpha unit beta
say_hi


# %% tags=["keep"]
def add_ints(m: int, n: int) -> int:
    return m + n


# %%
# token block token omega alpha unit beta
add_ints


# %% [markdown] lang="de" tags=["subslide"] slide_id="types-can-combined-default"
#
# schritt schritt schritt liste abschnitt daten regel hinweis

# %%
def say_hello(greeting: str, name: str = "world", end: str = ".") -> None:
    print(greeting + " " + name + end)


# %%
# token block token omega alpha unit beta
say_hello
