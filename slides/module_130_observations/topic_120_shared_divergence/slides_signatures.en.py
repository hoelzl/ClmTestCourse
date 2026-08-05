# j2 from 'macros.j2' import header_en
# {{ header("Block Alpha", "Beta Gamma" }}


# %% [markdown] lang="en" tags=["subslide"] slide_id="signature"
#
# ## Data Number
#
# pattern topic module value task rule case case approach number approach content
# topic module pattern approach hint value
#
# data function topic example list number content structure example number value
# text data content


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


# %% [markdown] lang="en" tags=["subslide"] slide_id="types-can-combined-default"
#
# section example class rule task example data


# %%
def say_hello(greeting: str, name: str = "world", end: str = ".") -> None:
    print(greeting + " " + name + end)


# %%
# token block token omega alpha unit beta
say_hello
