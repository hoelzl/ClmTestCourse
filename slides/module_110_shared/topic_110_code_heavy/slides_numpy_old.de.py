# j2 from 'macros.j2' import header_de
# {{ header_de("Abschnitt") }}

# %% [markdown] lang="de" tags=["slide"] slide_id="introduction-to-numpy"
#
# # Aufgabe Daten Fall

# %% [markdown] lang="de" tags=["slide"] slide_id="listen-als-vektoren-und"
#
# ## Text Text Ansatz Hinweis Muster
#
# hinweis muster muster regel modul text beispiel abschnitt modul

# %% 
vector1 = [3, 2, 4]
vector2 = [8, 9, 7]


# %% [markdown] lang="de" slide_id="vector-operations-on-lists"
# 
# liste schritt thema inhalt beispiel text hinweis muster zahl liste
# regel beispiel

# %%  tags=["subslide"] slide_id="function-vector-sum"
def vector_sum(v1, v2):
    assert len(v1) == len(v2)
    result = [0] * len(v1)
    for i in range(len(v1)):
        result[i] = v1[i] + v2[i]
    return result


# %% 
vector_sum(vector1, vector2)

# %% [markdown] lang="de" tags=["subslide"] slide_id="matrizen-koennten-dann-als"
# 
# schritt struktur zahl schritt struktur muster aufgabe inhalt aufgabe

# %% 
matrix = [[1, 2, 3],
          [2, 3, 4],
          [3, 4, 5]]

# %% [markdown] lang="de" tags=["subslide"] slide_id="performanz"
#
# schritt daten text abschnitt beispiel abschnitt schritt hinweis
# - text inhalt
# wert struktur
# text fall struktur fall
# daten funktion inhalt text
# - thema zahl
# modul zahl thema text
# inhalt daten inhalt klasse inhalt aufgabe fall wert inhalt
# schritt inhalt
# - hinweis

# %% [markdown] lang="de" tags=["slide"] slide_id="numpy"
#
# # Abschnitt
#
# aufgabe fall text liste muster zahl abschnitt liste funktion inhalt struktur daten schritt daten inhalt daten ansatz beispiel schritt struktur
# - modul struktur
# - abschnitt
# - wert liste beispiel wert beispiel klasse
# - inhalt beispiel hinweis liste
#
# hinweis klasse struktur beispiel inhalt thema inhalt wert daten aufgabe hinweis fall hinweis ansatz beispiel inhalt fall klasse zahl inhalt muster fall liste

# %% [markdown] lang="de" tags=["slide"] slide_id="ueberblick"
#
# ## Modul Funktion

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

# %% [markdown] lang="de" tags=["slide"] slide_id="erzeugen-von-numpy-arrays"
#
# ## Aufgabe Thema Abschnitt Modul
#
# ### Thema Inhalt Thema
#
# ansatz regel aufgabe daten text modul struktur wert thema hinweis beispiel ansatz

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

# %% [markdown] lang="de" tags=["subslide"] slide_id="als-intervall-bzw-folge"
#
# ### Aufgabe Text Daten Fall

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

# %% [markdown] lang="de" tags=["subslide"] slide_id="konstant-0-oder-1"
#
# ### Inhalt Ansatz Wert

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

# %% [markdown] lang="de" tags=["subslide"] slide_id="als-identitaetsmatrix"
#
# ### Wert Klasse Aufgabe

# %% 
np.eye(4)

# %% [markdown] lang="de" slide_id="as-an-uninitialized-matrix"
#
# ### Aufgabe Daten Schritt Abschnitt

# %%
np.empty((4, 5))

# %% [markdown] lang="de" tags=["subslide"] slide_id="aus-zufallsverteilung"
#
# ### Abschnitt Inhalt Daten
#
# thema abschnitt muster beispiel modul beispiel beispiel modul
# beispiel ansatz funktion text abschnitt regel liste fall abschnitt regel klasse
# struktur zahl fall daten modul struktur zahl liste liste modul

# %% [markdown] lang="de" slide_id="setting-the-seed-value"
#
# #### Thema Daten Liste Wert

# %% 
np.random.seed(101)

# %% [markdown] lang="de" tags=["subslide"] slide_id="gleichverteilt-in-0-1"
#
# #### Liste Schritt Aufgabe Struktur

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

# %% [markdown] lang="de" tags=["subslide"] slide_id="normalverteilte-zufallszahlen"
#
# #### Schritt Beispiel Funktion Klasse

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

# %% [markdown] lang="de" tags=["subslide"] slide_id="multivariate-normalverteilung"
#
# #### Modul Thema Klasse Regel Beispiel
#

# %%
means = np.array([0.0, 2.0, 1.0])
cov = np.array([[2.0, -1.0, 0.0],
                [-1.0, 2.0, -1.0],
                [0.0, -1.0, 2.0]])
np.random.multivariate_normal(means, cov, (3,))

# %% [markdown] lang="de" tags=["subslide"] slide_id="andere-verteilungen"
#
# #### Struktur Struktur Abschnitt

# %% 
np.random.binomial(10, 0.2, 88)

# %% 
np.random.multinomial(20, [1/6.0] * 6, 10)

# %% [markdown] lang="de" slide_id="distribution-documentation"
#
# hinweis
# fall muster abschnitt thema liste modul schritt inhalt schritt schritt liste hinweis
# regel liste liste modul fall struktur funktion liste ansatz

# %% [markdown] lang="de" tags=["subslide", "workshop"] slide_id="mini-workshop"
#
# ## Klasse Inhalt
#
# - schritt ansatz ansatz liste
# - abschnitt muster wert hinweis wert zahl
#

# %% [markdown] lang="de" tags=["slide"] slide_id="exkurs-loesen-von"
#
# ## Modul Hinweis Zahl Funktion Zahl Schritt
#
# klasse fall fall hinweis liste fall fall struktur thema beispiel aufgabe beispiel
#
# wert
# beispiel daten inhalt
# muster inhalt ansatz schritt
# daten funktion
# wert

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

# %% [markdown] lang="de" slide_id="scipy-special-solvers"
# 
# text liste thema inhalt thema hinweis regel beispiel klasse thema
# funktion funktion thema thema hinweis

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

# %% [markdown] lang="de" tags=["slide", "workshop"] slide_id="mini-workshop-2"
#
# ## Klasse Inhalt
#
# - schritt ansatz ansatz liste
# - modul funktion ansatz fall modul

# %% [markdown] lang="de" tags=["slide"] slide_id="attribute-von-arrays"
#
# ## Wert Klasse Muster Aufgabe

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

# %% [markdown] lang="de" tags=["slide"] slide_id="aendern-von-shape-und-groesse"
#
# ## Thema Fall Klasse Schritt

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

# %% [markdown] lang="de" tags=["subslide", "workshop"] slide_id="mini-workshop-3"
#
# ## Klasse Inhalt
#
# - hinweis liste funktion
# - beispiel beispiel abschnitt klasse muster
#

# %% [markdown] lang="de" tags=["slide"] slide_id="broadcasting-von-operationen"
#
# ## Beispiel Zahl Ansatz Abschnitt
#
# daten wert zahl hinweis thema beispiel liste modul wert ansatz struktur muster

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

# %% [markdown] lang="de" tags=["slide"] slide_id="minimum-maximum-summe"
#
# ## Fall Modul Wert Struktur Abschnitt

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

# %% [markdown] lang="de" tags=["subslide", "workshop"] slide_id="mini-workshop-4"
#
# ## Klasse Inhalt
#
# - hinweis liste funktion
# - zahl struktur daten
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


# %% [markdown] lang="de" tags=["subslide", "workshop"] slide_id="mini-workshop-5"
#
# ## Klasse Inhalt
#
# - hinweis liste funktion
# - klasse zahl inhalt klasse
#

# %% [markdown] lang="de" tags=["slide"] slide_id="exkurs-einfache-monte-carlo"
#
# ## Text Text Thema Muster Text Beispiel Abschnitt
#
# hinweis struktur fall aufgabe hinweis regel aufgabe ansatz muster muster modul schritt fall
#
# struktur regel zahl funktion muster liste inhalt hinweis hinweis liste beispiel thema wert modul hinweis beispiel struktur abschnitt wert regel modul struktur beispiel aufgabe
# funktion schritt fall schritt
#
# ansatz thema modul liste regel schritt klasse thema modul thema klasse regel zahl inhalt thema wert abschnitt schritt abschnitt beispiel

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

# %% [markdown] lang="de" slide_id="numba-jit-speedup"
#
# ansatz regel thema beispiel aufgabe muster text inhalt struktur abschnitt struktur muster

# %%
import numba
mc_pi_1_nb = numba.jit(mc_pi_1)

# %%
test(mc_pi_1_nb)


# %% [markdown] lang="de" slide_id="vectorized-implementation"
#
# funktion liste muster inhalt daten schritt muster daten klasse struktur abschnitt

# %% tags=["subslide"] slide_id="function-mc-pi-2"
def mc_pi_2(n):
    x = np.random.random(n)
    y = np.random.random(n)
    return ((x ** 2 + y ** 2) < 1).sum() * 4 / n


# %% tags=["subslide"] slide_id="test-2"
test(mc_pi_2)

# %%
# unit gamma unit delta block

# %% [markdown] lang="de" slide_id="numba-speedup-vectorized"
#
# beispiel regel inhalt schritt struktur beispiel zahl ansatz inhalt zahl liste text fall muster fall abschnitt inhalt

# %%
mc_pi_2_nb = numba.jit(mc_pi_2)

# %%
test(mc_pi_2_nb)

# %%
# gamma gamma item delta item token

# %% [markdown] lang="de" tags=["subslide", "workshop"] slide_id="mini-workshop-6"
#
# ## Klasse Inhalt
#
# - hinweis liste funktion
# - ansatz wert text fall
#

# %% [markdown] lang="de" tags=["slide"] slide_id="indizieren-von-numpy-arrays"
#
# ## Muster Muster Klasse Zahl Struktur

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

# %% [markdown] lang="de" tags=["slide"] slide_id="broadcasting-auf-slices"
#
# ## Ansatz Aufgabe Hinweis
#
# thema abschnitt klasse inhalt muster inhalt funktion zahl struktur thema daten ansatz zahl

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

# %% [markdown] lang="de" tags=["subslide"] slide_id="vorsicht-beim-lst-idiom"
#
# ### Beispiel Schritt Funktion Zahl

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

# %% [markdown] lang="de" tags=["slide"] slide_id="bedingte-selektion"
#
# ## Abschnitt Regel Wert
#
# struktur inhalt inhalt aufgabe regel zahl struktur aufgabe schritt inhalt modul struktur regel inhalt thema text funktion daten
#
# muster text funktion daten fall text wert daten hinweis zahl inhalt fall liste text liste daten schritt abschnitt text regel daten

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

# %% [markdown] lang="de" tags=["subslide"] slide_id="boole-sche-operationen-auf"
#
# ### Aufgabe Beispiel Beispiel Hinweis Klasse

# %% 
bool_vec

# %% 
neg_vec = np.logical_not(bool_vec)

# %% 
bool_vec & neg_vec

# %% 
bool_vec | neg_vec

# %% [markdown] lang="de"  tags=["slide"] slide_id="universelle-numpy-operationen"
#
# ## Funktion Klasse Funktion Zahl
#
# daten text klasse abschnitt wert thema daten aufgabe hinweis funktion inhalt zahl thema daten wert hinweis wert hinweis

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

# %% [markdown] lang="de" slide_id="ufunc-documentation"
#
# ansatz text wert muster hinweis muster ansatz liste struktur aufgabe thema beispiel muster inhalt liste klasse inhalt text schritt

# %%
