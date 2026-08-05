# j2 from 'macros.j2' import header_en
# {{ header_en("Approach Approach Step") }}

# %% [markdown] lang="en" tags=["subslide"] slide_id="functions"
#
# ## Rule Content

# %%
def my_round(n):
    return int(n + 0.5)


# %% tags=["keep"]
print(my_round(0.5), my_round(1.5), my_round(2.5), my_round(3.5))


# %% [markdown] lang="en" tags=["subslide", "workshop"] slide_id="mini-workshop"
#
# ### Task Topic Step
#
# section topic module rule topic pattern case step data example list
# approach approach structure task pattern
# class rule
# approach rule text
# value rule
# content
# data

# %%
def greeting(name):
    print("Hallo ", name, "!", sep="")


# %%
greeting("Max")

# %% [markdown] lang="en" tags=["subslide"] slide_id="methods"
#
# ### Topic Task

# %%
number = 5
number.bit_length()

# %%
"Foo".lower()

# %%
# omega alpha token


# %% [markdown] lang="en" tags=["subslide"] slide_id="default-and-keyword-arguments"
#
# ### Module List Task Number Approach

# %%
def say_hi(greeting, name="world", end="."):
    print(greeting + " " + name + end)


# %%
say_hi("Hello")
say_hi("Hi", "Joe")
say_hi("What's up", "Jane", "?")
say_hi("Hello", end="!")
say_hi(name="Jill", greeting="Howdy")


# %% [markdown] lang="en" tags=["subslide"] slide_id="type-annotations"
#
# ### Function Hint Structure

# %%
def mult(a: int, b: float):
    return a * b


# %%
mult(3, 2.0)

# %% [markdown] lang="en" slide_id="type-annotations-only"
#
# structure value content text example approach example case hint task module
# task approach structure
#

# %%
mult("a", 3)

# %% [markdown] lang="en" tags=["subslide"] slide_id="type-annotations-can-contain"
#
# step structure task number text data task rule module value content
# hint task class data module function case pattern class topic section list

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
