# j2 from 'macros.j2' import header_en
# {{ header_en("Topic Text Hint") }}

# %% [markdown] lang="en" tags=["slide"] slide_id="numbers-and-arithmetic"
#
# content value case approach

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="strings"
#
# ## Structure

# %%
"Hello, world!"

# %% lang="en" tags=["subslide"] slide_id="fmt-off"
# rule case
'This is a text'
# rule example

# %%
str(1 + 2)

# %% tags=["subslide"] slide_id="string-concatenation"
"1" + "2"

# %% lang="en" slide_id="some-text"
"""Some text,
spanning multiple lines."""

# %% lang="en" slide_id="literal-strings-can"
"Literal strings " "can be concatenated " "by juxtaposition"

# %% [markdown] lang="en" tags=["subslide"] slide_id="displaying-values-print"
#
# ## Case Task Rule Rule Number Topic Function Step
#
# class value hint topic pattern pattern content data step step
#
# example example list data value value pattern topic pattern hint rule section

# %%
print(123)

# %%
print("Hello, world!")

# %% lang="en"
print("The value of 1 + 1 is", 1 + 1, ".")

# %% lang="en"
print("The value of 1 + 1 is", 1 + 1, ".", sep="")

# %%
print("a", end=", ")
print("b", end=", ")
print("c")

# %% [markdown] lang="en" tags=["subslide"] slide_id="variables"
#
# ### Value Approach

# %%
answer = 42

# %%
my_value = answer + 2

# %% [markdown] lang="en" tags=["slide"] slide_id="variables-2"
#
# ## Value Approach
#
# approach number class value hint text content text data value module number
#
# value approach
# - number content pattern example hint example class content hint
# - step module class module module class content task
#
# structure content class list class function rule text value example
# approach module function content structure structure example

# %% [markdown] lang="en" tags=["subslide"] slide_id="types"
#
# ## Module

# %%
type(123)

# %%
type("Foo")

# %%
answer = 42
print(type(answer))
answer = "Hallo!"
print(type(answer))

# %% [markdown] lang="en" tags=["subslide"] slide_id="predefined-functions"
#
# ### Value Pattern Approach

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

# %% [markdown] lang="en" tags=["slide", "workshop"] slide_id="mini-workshop-built-functions"
#
# ## Section Task Hint Content Case Section
#
# structure data value module structure class example class case data approach
# example topic topic text pattern content text content example number content hint
# step function structure value hint list example topic hint step function approach step
# section example task

# %% [markdown] lang="en" tags=["subslide"] slide_id="convert-number-1-5-into-string"
#
# task number topic rule number topic text

# %%
str(1.5)

# %% [markdown] lang="en" slide_id="find-maximum-numbers-2-5-1-7"
#
# content approach topic case structure text rule number example function

# %%
max(2.5, 1.7)

# %% [markdown] lang="en" tags=["subslide"] slide_id="convert-string-1-234-into"
#
# topic data text task function example function step function pattern section

# %%
float("1.234") + 2.345

