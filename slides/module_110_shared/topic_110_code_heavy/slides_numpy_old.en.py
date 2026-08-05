# j2 from 'macros.j2' import header_en
# {{ header_en("Section") }}

# %% [markdown] lang="en" tags=["slide"] slide_id="introduction-to-numpy"
#
# # Data List Function Function

# %% [markdown] lang="en" tags=["slide"] slide_id="listen-als-vektoren-und"
#
# ## Example Value List Class List
#
# data approach task structure approach hint rule

# %% 
vector1 = [3, 2, 4]
vector2 = [8, 9, 7]


# %% [markdown] lang="en" slide_id="vector-operations-on-lists"
#
# data task example section hint module example pattern section approach

# %%  tags=["subslide"] slide_id="function-vector-sum"
def vector_sum(v1, v2):
    assert len(v1) == len(v2)
    result = [0] * len(v1)
    for i in range(len(v1)):
        result[i] = v1[i] + v2[i]
    return result


# %% 
vector_sum(vector1, vector2)

# %% [markdown] lang="en" tags=["subslide"] slide_id="matrizen-koennten-dann-als"
#
# approach value function rule hint hint rule topic section

# %% 
matrix = [[1, 2, 3],
          [2, 3, 4],
          [3, 4, 5]]

# %% [markdown] lang="en" tags=["subslide"] slide_id="performanz"
#
# example topic case structure pattern module example case class
# - text value
# section module
# topic class
# task example approach rule
# - topic number
# content topic module
# approach topic data module value task class step class
# step content
# - hint

# %% [markdown] lang="en" tags=["slide"] slide_id="numpy"
#
# # Section
#
# class topic pattern structure task number text structure approach list step function list hint data approach content list structure
# - section
# - pattern
# - example text class class pattern
# - approach step pattern step
#
# data list task text class step function case hint data data class text number number example pattern class example value content structure

# %% [markdown] lang="en" tags=["slide"] slide_id="ueberblick"
#
# ## Section

# %% 
import numpy as np

# %% 
v1 = np.array([3, 2, 4])
v2 = np.array([8, 9, 7])

# %% 
type(v1)

# %%  slideshow={"slide_type": ""}
v1.dtype

# %%  tags=["subslide"] slide_id="v1-v2"
v1 + v2

# %% 
v1 * v2 # Elementweises (Hadamard) Produkt

# %% 
v1.dot(v2)

# %%
v1 @ v2

# %%  tags=["subslide"] slide_id="v1-sum"
v1.sum()

# %% 
v1.mean()

# %% 
v1.max()

# %% 
v1.argmax(), v1[v1.argmax()]

# %%  tags=["subslide"] slide_id="m1"
m1 = np.array([[1, 2, 3],
               [4, 5, 6]])
m2 = np.array([[1, 0],
               [0, 1],
               [2, 3]])

 # %%
 # node unit

# %%
m1.T

# %% 
m1.T + m2

# %% 
m1.dot(m2)

# %%
m1 @ m2

# %% [markdown] lang="en" tags=["slide"] slide_id="erzeugen-von-numpy-arrays"
#
# ## Function Module Approach
#
# ### List Structure Rule
#
# value topic section case list rule example task list approach

# %%  tags=["subslide"] slide_id="vector"
vector = np.array([1, 2, 3, 4])
vector

# %% 
vector.shape

# %%  tags=["subslide"] slide_id="matrix"
matrix = np.array([[1, 2, 3], [4, 5, 6]])
matrix

# %% 
matrix.shape

# %%
np.shape(matrix)

# %%  tags=["subslide"] slide_id="tensor"
tensor = np.array([[[1, 2], [3, 4]],
                   [[5, 6], [7, 8]]])
tensor

# %% 
tensor.shape

# %% [markdown] lang="en" tags=["subslide"] slide_id="als-intervall-bzw-folge"
#
# ### Number Example Topic Number

# %% 
np.arange(10)

# %% 
np.arange(10.0)

# %% 
np.arange(2, 10)

# %% 
np.arange(3., 23., 5.)

# %%  tags=["subslide"] slide_id="np-linspace"
np.linspace(0, 10, 5)

# %% 
np.linspace(0.1, 1, 10)

# %% 
np.arange(0.1, 1.1, 0.1)

# %% [markdown] lang="en" tags=["subslide"] slide_id="konstant-0-oder-1"
#
# ### Class Topic Text

# %% 
np.zeros(3)

# %% 
np.zeros((3,))

# %% 
np.zeros((3, 3))

# %%  tags=["subslide"] slide_id="np-ones"
np.ones(2)

# %% 
np.ones((4, 5))

# %% [markdown] lang="en" tags=["subslide"] slide_id="als-identitaetsmatrix"
#
# ### Content Hint Number Number

# %% 
np.eye(4)

# %% [markdown] lang="en" slide_id="as-an-uninitialized-matrix"
#
# ### Example Value Data Module

# %%
np.empty((4, 5))

# %% [markdown] lang="en" tags=["subslide"] slide_id="aus-zufallsverteilung"
#
# ### Step Data Step Task List Module
#
# number content topic content task content pattern
# number approach section class hint function rule approach structure text value
# step module data example number data list topic function

# %% [markdown] lang="en" slide_id="setting-the-seed-value"
#
# #### Content Data Content Case

# %% 
np.random.seed(101)

# %% [markdown] lang="en" tags=["subslide"] slide_id="gleichverteilt-in-0-1"
#
# #### Section Text Step Case Task Case

# %% 
# token alpha unit node beta
np.random.seed(101)
np.random.rand(10)

# %% 
np.random.rand(4, 5)

# %% 
# item omega
# gamma block alpha omega

# %%  tags=["subslide"] slide_id="np-random-seed"
np.random.seed(101)
np.random.random(10)

# %% 
np.random.random((4, 5))

# %% [markdown] lang="en" tags=["subslide"] slide_id="normalverteilte-zufallszahlen"
#
# #### Class Module Data Pattern Text Data

# %% 
# token alpha unit node beta
np.random.seed(101)
np.random.randn(10)

# %% 
np.random.randn(4, 5)

# %% 
# item omega
# omega node block item gamma

# %%  tags=["subslide"] slide_id="np-random-seed-2"
np.random.seed(101)
np.random.standard_normal(10)

# %% 
np.random.standard_normal((4, 5))

# %% 
np.random.seed(101)
np.random.normal(10.0, 1.0, 10)

# %%  tags=["subslide"] slide_id="np-random-normal"
np.random.normal(0.0, 1.0, (4, 5))

# %% 
np.random.normal(10.0, 0.2, (2, 5))

# %% [markdown] lang="en" tags=["subslide"] slide_id="multivariate-normalverteilung"
#
# #### Content Rule Topic Approach Rule
#

# %%
means = np.array([0.0, 2.0, 1.0])
cov = np.array([[2.0, -1.0, 0.0],
                [-1.0, 2.0, -1.0],
                [0.0, -1.0, 2.0]])
np.random.multivariate_normal(means, cov, (3,))

# %% [markdown] lang="en" tags=["subslide"] slide_id="andere-verteilungen"
#
# #### Task Approach Example

# %% 
np.random.binomial(10, 0.2, 88)

# %% 
np.random.multinomial(20, [1/6.0] * 6, 10)

# %% [markdown] lang="en" slide_id="distribution-documentation"
#
# approach
# module section class function approach pattern module example data pattern data step
# structure topic topic structure rule hint example rule module

# %% [markdown] lang="en" tags=["subslide", "workshop"] slide_id="mini-workshop"
#
# ## Content Class
#
# - step approach approach
# - class text pattern class content
#

# %% [markdown] lang="en" tags=["slide"] slide_id="exkurs-loesen-von"
#
# ## Task Function Step Pattern Case Value Value
#
# module content module structure structure list text value content function section
#
# value
# example data content pattern
# pattern content approach
# data function
# value

# %% tags=["subslide"] slide_id="a"
a = np.array([[2., 1., 1.],
              [1., 3., 2.],
              [1., 0., 0.]])
b = np.array([4., 5., 6.])

# %%
x = np.linalg.solve(a, b)
x

# %% tags=["subslide"] slide_id="test"
# alpha
a @ x, b

# %% [markdown] lang="en" slide_id="scipy-special-solvers"
#
# text approach pattern rule approach hint structure rule function pattern
# module structure function number

# %% slideshow={"slide_type": "-"}
import scipy.linalg as linalg
lu = linalg.lu_factor(a)

# %%
lu

# %% tags=["subslide"] slide_id="x"
x = linalg.lu_solve(lu, b)

# %%
x

# %%
a @ x

# %% tags=["subslide"] slide_id="hermite-sche-matrix-positiv"
# unit item alpha omega block node gamma
a = np.array([[10., -1., 2., 0.],
             [-1., 11., -1., 3.],
             [2., -1., 10., -1.],
             [0., 3., -1., 8.]])
b= np.array([6., 25., -11., 15.])

# %% tags=["subslide"] slide_id="cholesky"
cholesky = linalg.cholesky(a)

# %%
cholesky

# %% tags=["subslide"] slide_id="cholesky-t-conj-cholesky"
cholesky.T.conj() @ cholesky

# %% tags=["subslide"] slide_id="y"
y = np.linalg.solve(cholesky.T.conj(), b)

# %%
x = np.linalg.solve(cholesky, y)

# %%
x

# %%
a @ x

# %% [markdown] lang="en" tags=["slide", "workshop"] slide_id="mini-workshop-2"
#
# ## Content Class
#
# - step approach approach
# - task rule pattern class section

# %% [markdown] lang="en" tags=["slide"] slide_id="attribute-von-arrays"
#
# ## Step Number List

# %% 
int_array = np.arange(36)
float_array = np.arange(36.0)

# %% 
int_array.dtype

# %% 
float_array.dtype

# %%  tags=["subslide"] slide_id="int-array-shape"
int_array.shape

# %% 
int_array.size

# %% 
int_array.itemsize

# %% 
float_array.itemsize

# %%  tags=["subslide"] slide_id="np-info"
np.info(int_array)

# %%  tags=["subslide"] slide_id="np-info-2"
np.info(float_array)

# %% [markdown] lang="en" tags=["slide"] slide_id="aendern-von-shape-und-groesse"
#
# ## Value Function Task Class

# %% 
float_array.shape

# %% 
float_matrix = float_array.reshape((6, 6))

# %% 
float_matrix

# %% 
float_matrix.shape

# %%  tags=["subslide"] slide_id="float-array-shape"
float_array.shape

# %% 
float_array.reshape(3, 12)

# %% 
# item omega
# block token gamma node item

# %%  tags=["subslide"] slide_id="float-array-reshape"
float_array.reshape((4, 9), order='F')

# %%
float_array.reshape((9, 4)).T

# %% tags=["subslide"] slide_id="np-resize"
np.resize(float_array, (4, 8))

# %%
float_array.shape

# %% tags=["subslide"] slide_id="np-resize-2"
np.resize(float_array, (8, 10))

# %% [markdown] lang="en" tags=["subslide", "workshop"] slide_id="mini-workshop-3"
#
# ## Content Class
#
# - hint list function case
# - topic rule case task text number
#

# %% [markdown] lang="en" tags=["slide"] slide_id="broadcasting-von-operationen"
#
# ## Hint Function Approach List
#
# hint data class hint structure pattern example pattern number number content

# %% 
arr = np.arange(8)
arr

# %% 
arr + 5

# %% 
arr * 2

# %%  tags=["subslide"] slide_id="arr-2-2"
arr ** 2

# %% 
2 ** arr

# %% 
arr > 5

# %% [markdown] lang="en" tags=["slide"] slide_id="minimum-maximum-summe"
#
# ## Hint List Data Step Hint Text

# %% 
np.random.seed(101)
vec = np.random.rand(10)
vec

# %% 
vec.max()

# %% 
vec.argmax()

# %%  tags=["subslide"] slide_id="vec-min"
vec.min()

# %% 
vec.argmin()

# %%  tags=["subslide"] slide_id="arr"
np.random.seed(101)
arr = np.random.rand(2, 5)
arr

# %% 
arr.max()

# %% 
arr.argmax()

# %%  tags=["subslide"] slide_id="arr-min"
arr.min()

# %% 
arr.argmin()

# %% [markdown] lang="en" tags=["subslide", "workshop"] slide_id="mini-workshop-4"
#
# ## Content Class
#
# - hint list function case
# - topic case list approach
#

# %%  tags=["subslide"] slide_id="arr-reshape-arr-size-arr"
arr.reshape(arr.size)[arr.argmin()]

# %% 
arr[np.unravel_index(arr.argmin(), arr.shape)]

# %% tags=["subslide"] slide_id="arr-4"
arr

# %%
arr.sum()

# %%
arr.sum(axis=0)

# %%
arr.sum(axis=1)

# %% tags=["subslide"] slide_id="arr-mean"
arr.mean()

# %%
arr.mean(axis=0)

# %%
arr.mean(axis=1)


# %% [markdown] lang="en" tags=["subslide", "workshop"] slide_id="mini-workshop-5"
#
# ## Content Class
#
# - hint list function case
# - list case topic
#

# %% [markdown] lang="en" tags=["slide"] slide_id="exkurs-einfache-monte-carlo"
#
# ## Task Approach Class Task Text Approach Hint
#
# structure section section class section rule case content text task data section rule
#
# class structure function value number text number approach approach example function function topic data rule module text number content topic pattern text function step
# text module structure hint
#
# list pattern data text pattern step text pattern data structure data hint list pattern hint hint function rule task data

# %% tags=["subslide"] slide_id="function-mc-pi-1"
def mc_pi_1(n):
    num_in_circle = 0
    for i in range(n):
        xy = np.random.random(2)
        if (xy ** 2).sum() < 1:
            num_in_circle += 1
    return num_in_circle * 4 / n


# %% tags=["subslide"] slide_id="def-test-mc-pi"
def test(mc_pi):
    np.random.seed(64)
    for n in [100, 10_000, 100_000, 1_000_000]:
        %time print(f"𝜋 ≈ {mc_pi(n)} ({n} iterations).")
        "ignore me..."

# %%
test(mc_pi_1)

# %% [markdown] lang="en" slide_id="numba-jit-speedup"
#
# module module example value case data function case list number example data

# %%
import numba
mc_pi_1_nb = numba.jit(mc_pi_1)

# %%
test(mc_pi_1_nb)


# %% [markdown] lang="en" slide_id="vectorized-implementation"
#
# topic class example step content list module structure topic data

# %% tags=["subslide"] slide_id="function-mc-pi-2"
def mc_pi_2(n):
    x = np.random.random(n)
    y = np.random.random(n)
    return ((x ** 2 + y ** 2) < 1).sum() * 4 / n


# %% tags=["subslide"] slide_id="test-2"
test(mc_pi_2)

# %%
# unit gamma unit delta block

# %% [markdown] lang="en" slide_id="numba-speedup-vectorized"
#
# task number data module function topic topic step step task case pattern function example

# %%
mc_pi_2_nb = numba.jit(mc_pi_2)

# %%
test(mc_pi_2_nb)

# %%
# gamma gamma item delta item token

# %% [markdown] lang="en" tags=["subslide", "workshop"] slide_id="mini-workshop-6"
#
# ## Content Class
#
# - hint list function case
# - class step example
#

# %% [markdown] lang="en" tags=["slide"] slide_id="indizieren-von-numpy-arrays"
#
# ## Approach Structure Value

# %% 
vec = np.arange(10)

# %% 
vec

# %% 
vec[3]

# %%  tags=["subslide"] slide_id="vec-3-8"
vec[3:8]

# %% 
vec[-1]

# %% tags=["subslide"] slide_id="arr-2"
arr = np.arange(24).reshape(4, 6)

# %% 
arr

# %% 
arr[1]

# %% 
arr[1][2]

# %% 
arr[1, 2]

# %%  tags=["subslide"] slide_id="arr-5"
arr

# %% 
arr[1:3]

# %% 
arr[1:3][2:4]

# %% 
arr[1:3, 2:4]

# %%  tags=["subslide"] slide_id="arr-2-4"
arr[:, 2:4]

# %% 
# omega delta
arr[: 2:4]

# %% 
arr[:, 1:6:2]

# %%
arr

# %%
arr[[1, 3]]

# %% [markdown] lang="en" tags=["slide"] slide_id="broadcasting-auf-slices"
#
# ## Case Example Function
#
# hint module case example list function section rule list content rule task content

# %% 
arr = np.ones((3, 3))

# %% 
arr[1:, 1:] = 2.0

# %% 
arr

# %%  tags=["subslide"] slide_id="lst"
lst = [1, 2, 3]
vec = np.array([1, 2, 3])

# %% 
lst[:] = [99]

# %% 
vec[:] = [99]

# %% 
lst

# %% 
vec

# %% 
vec[:] = 11
vec

# %% [markdown] lang="en" tags=["subslide"] slide_id="vorsicht-beim-lst-idiom"
#
# ### Content Step Module Step Example

# %% 
lst1 = list(range(10))
lst2 = lst1[:]
vec1 = np.arange(10)
vec2 = vec1[:]

# %% 
lst1[:] = [22] * 10
lst1

# %% 
lst2

# %%  tags=["subslide"] slide_id="vec1-22"
vec1[:] = 22
vec1

# %% 
vec2

# %%  tags=["subslide"] slide_id="vec1"
vec1 = np.arange(10)
vec2 = vec1.copy()

# %% 
vec1[:] = 22
vec1

# %% 
vec2

# %% [markdown] lang="en" tags=["slide"] slide_id="bedingte-selektion"
#
# ## Value Pattern Example
#
# structure structure text pattern data task function pattern hint pattern example data list module example class function
#
# step module structure structure module class function approach content number value content approach structure pattern

# %% 
vec = np.arange(8)
bool_vec = (vec % 2 == 0)

# %% 
vec[bool_vec]

# %%  tags=["subslide"] slide_id="arr-3"
arr = np.arange(8).reshape(2, 4)
bool_arr = (arr % 2 == 0)
bool_arr

# %% 
arr[bool_arr]

# %% 
# token node
# token item alpha

# %%  tags=["subslide"] slide_id="vec-vec-2-0"
vec[vec % 2 > 0]

# %% 
arr[arr < 5]

# %% [markdown] lang="en" tags=["subslide"] slide_id="boole-sche-operationen-auf"
#
# ### Task List Approach Section Value Value

# %% 
bool_vec

# %% 
neg_vec = np.logical_not(bool_vec)

# %% 
bool_vec & neg_vec

# %% 
bool_vec | neg_vec

# %% [markdown] lang="en"  tags=["slide"] slide_id="universelle-numpy-operationen"
#
# ## Value Task Content Value Value
#
# approach structure pattern content function task data section case class function class hint hint

# %%
vec1 = np.random.randn(5)
vec2 = np.random.randn(5)
list1 = list(vec1)
list2 = list(vec2)

# %%
vec1

# %%
list1

# %% tags=["subslide"] slide_id="np-sin"
np.sin(vec1)

# %%
np.sin(list1)

# %%
import math
np.sin(math.pi)

# %% tags=["subslide"] slide_id="np-sum"
np.sum(vec1)

# %%
np.sum(list1)

# %% tags=["subslide"] slide_id="np-mean"
np.mean(vec1)

# %%
np.median(vec1)

# %%
np.std(vec1)

# %% tags=["subslide"] slide_id="np-greater"
np.greater(vec1, vec2)

# %%
np.greater(list1, list2)

# %%
np.greater(vec1, list2)

# %% slideshow={"slide_type": "-"}
np.maximum(vec1, vec2)

# %%
np.maximum(list1, list2)

# %%
np.maximum(list1, vec2)

# %% [markdown] lang="en" slide_id="ufunc-documentation"
#
# pattern list number structure number task class number module value list list approach pattern example task structure

# %%
