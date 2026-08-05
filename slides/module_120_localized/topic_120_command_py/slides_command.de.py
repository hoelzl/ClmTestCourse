# j2 from 'macros.j2' import header_de
# {{ header_de("Thema Inhalt Zahl Liste") }}

# %% [markdown] lang="de" tags=["subslide"] slide_id="example-text-processing"
#
# ## Funktion Fall Aufgabe Zahl
#
# - aufgabe fall zahl klasse wert klasse zahl modul aufgabe

# %% tags=["keep", "subslide"] slide_id="import-dataclass"
from dataclasses import dataclass

# %% tags=["keep"]
@dataclass
class Document:
    state: str = "<empty>"

    def modify(self, change: str | None):
        print("Document.modify()")
        print("  document state before: ", self.state)
        if change is not None:
            self.state = change
        else:
            self.state = "<empty>"
        print("  document state after:  ", self.state)

    def append(self, text: str, times: int = 1):
        print(f"Document::append({text!r}, {times!r})")
        print("  document state before: ", self.state)
        self.state += text * times
        print("  document state after:  ", self.state)

# %% tags=["keep", "subslide"] slide_id="doc"
doc = Document()
doc.modify("Document Template")
doc.append("-append", 3)
doc.modify(None)

# %% [markdown] lang="de" tags=["subslide"] slide_id="command-objects-for-document"
#
# ## Wert Modul Klasse Klasse Ansatz
#
# - muster daten regel schritt funktion inhalt hinweis text regel
# - modul aufgabe funktion thema ansatz
# text text wert
# regel struktur liste
# aufgabe liste zahl
# - modul daten hinweis regel modul regel fall funktion schritt
# - funktion abschnitt struktur hinweis abschnitt struktur

# %% tags=["keep", "subslide"] slide_id="import-abc-abstractmethod"
from abc import ABC, abstractmethod  # noqa: E402

# %%
class CommandV1(ABC):
    @abstractmethod
    def execute(self, doc: Document): ...

# %% [markdown] lang="de" tags=["subslide"] slide_id="modifycommandv1"
#
# ### Zahl Funktion Inhalt

# %%
@dataclass
class ModifyCommandV1(CommandV1):
    change: str | None

    def execute(self, doc: Document):
        doc.modify(self.change)

# %% [markdown] lang="de" tags=["subslide"] slide_id="appendcommandv1"
#
# ### Zahl Text Fall Inhalt

# %% tags=["keep"]
@dataclass
class AppendCommandV1(CommandV1):
    text: str
    times: int = 1

    def execute(self, doc: Document):
        doc.append(self.text, self.times)

# %% [markdown] lang="de" tags=["subslide"] slide_id="usage"
#
# ### Text Klasse

# %%
template_command = ModifyCommandV1("Document Template")
append_command = AppendCommandV1("-append", 3)
clear_command = ModifyCommandV1(None)

# %%
doc = Document()
template_command.execute(doc)
append_command.execute(doc)
clear_command.execute(doc)

# %% [markdown] lang="de" tags=["subslide"] slide_id="functional-implementation"
#
# ## Wert Aufgabe Thema Ansatz Zahl

# %%
def template_fun(doc):
    doc.modify("Document Template")

# %%
from operator import methodcaller  # noqa: E402

append_fun = methodcaller("append", "-append", 3)

# %%
clear_fun = lambda doc: doc.modify(None)  # noqa: E731

# %%
doc = Document()
template_fun(doc)
append_fun(doc)
clear_fun(doc)

# %% tags=["keep", "subslide"] slide_id="class-commandv2"
class CommandV2(ABC):
    @abstractmethod
    def execute(self): ...

# %% tags=["keep", "subslide"] slide_id="class-modifycommandv2"
@dataclass
class ModifyCommandV2(CommandV2):
    doc: Document
    change: str | None

    def execute(self):
        self.doc.modify(self.change)

# %% tags=["keep"]
@dataclass
class AppendCommandV2(CommandV2):
    doc: Document
    text: str
    times: int = 1

    def execute(self):
        self.doc.append(self.text, self.times)

# %% [markdown] lang="de" tags=["subslide"] slide_id="usage-2"
#
# ### Text Klasse

# %%
doc = Document()
template_command = ModifyCommandV2(doc, "Document Template")
append_command = AppendCommandV2(doc, "-append", 3)
clear_command = ModifyCommandV2(doc, None)

# %%
template_command.execute()
append_command.execute()
clear_command.execute()

# %% [markdown] lang="de" tags=["subslide"] slide_id="commands-undo-functionality"
#
# ## Ansatz Text Struktur Klasse Liste

# %% tags=["start"]
class CommandV3(ABC):
    @abstractmethod
    def execute(self): ...

# %% tags=["completed"]
class CommandV3(ABC):  # noqa: F811
    history = []  # Note this is a class variable!

    @staticmethod
    def undo():
        if not CommandV3.history:
            return
        last = CommandV3.history.pop()
        last.undo_execution()

    @abstractmethod
    def execute(self): ...
    @abstractmethod
    def undo_execution(self): ...

# %% [markdown] lang="de" tags=["subslide"] slide_id="modifycommandv3"
#
# ### Schritt Muster Text

# %% tags=["start"]
@dataclass
class ModifyCommandV3(CommandV3):  # noqa
    doc: Document
    change: str | None

    def execute(self):
        self.doc.modify(self.change)

# %% tags=["completed"]
@dataclass
class ModifyCommandV3(CommandV3):  # noqa: F811
    doc: Document
    change: str | None
    saved_state: str = ""

    def execute(self):
        self.saved_state = self.doc.state
        CommandV3.history.append(self)
        self.doc.modify(self.change)

    def undo_execution(self):
        self.doc.modify(self.saved_state)

# %% [markdown] lang="de" tags=["subslide"] slide_id="appendcommandv3"
#
# ### Struktur Funktion

# %% tags=["start"]
@dataclass
class AppendCommandV3(CommandV3):  # noqa
    doc: Document
    text: str
    times: int = 1

    def execute(self):
        self.doc.append(self.text, self.times)

# %% tags=["completed"]
@dataclass
class AppendCommandV3(CommandV3):  # noqa: F811
    doc: Document
    text: str
    times: int = 1
    saved_state: str = ""

    def execute(self):
        self.saved_state = self.doc.state
        CommandV3.history.append(self)
        self.doc.append(self.text, self.times)

    def undo_execution(self):
        self.doc.modify(self.saved_state)

# %% [markdown] lang="de" tags=["subslide"] slide_id="usage-3"
#
# ### Text Klasse

# %% tags=["keep"]
doc = Document()
template_command = ModifyCommandV3(doc, "Document Template")
append_command = AppendCommandV3(doc, "-append", 3)
clear_command = ModifyCommandV3(doc, None)

# %% tags=["keep"]
template_command.execute()
append_command.execute()
clear_command.execute()

# %%
CommandV3.undo()

# %%
CommandV3.undo()

# %%
CommandV3.undo()

# %% [markdown] lang="de" tags=["subslide"] slide_id="img-src-img-command-example"
#
# muster aufgabe liste beispiel modul
# zahl struktur thema muster aufgabe fall aufgabe daten

# %% [markdown] lang="de" tags=["subslide"] slide_id="improved-implementation"
#
# ## Regel Thema Schritt Inhalt

# %% tags=["keep"]
class Command(ABC):  # noqa: F811
    history = []  # Note this is a class variable!
    redo_stack = []

    def __init__(self, doc: Document):
        self.doc = doc
        self.saved_state = ""

    @abstractmethod
    def do_execute(self): ...

    def execute(self):
        Command.redo_stack.clear()
        self._execute_keeping_redo_stack()

    def _undo_execution(self):
        self.doc.modify(self.saved_state)

    def _execute_keeping_redo_stack(self):
        self.saved_state = self.doc.state
        Command.history.append(self)
        self.do_execute()

# %% [markdown] lang="de" tags=["subslide"] slide_id="undo-redo"
#
# ### Zahl Modul

# %% tags=["keep"]
def undo():
    if not Command.history:
        return
    last = Command.history.pop()
    Command.redo_stack.append(last)
    last._undo_execution()  # noqa

# %% tags=["keep"]
def redo():
    if not Command.redo_stack:
        return
    last = Command.redo_stack.pop()
    last._execute_keeping_redo_stack()  # noqa

# %% [markdown] lang="de" tags=["subslide"] slide_id="modifycommand"
#
# ### Beispiel Funktion

# %%
class ModifyCommand(Command):
    def __init__(self, doc: Document, change: str | None):
        super().__init__(doc)
        self.change = change

    def do_execute(self):
        self.doc.modify(self.change)

# %% [markdown] lang="de" tags=["subslide"] slide_id="appendcommand"
#
# ### Ansatz Schritt

# %%
class AppendCommand(Command):  # noqa: F811
    def __init__(self, doc: Document, text: str, times: int = 1):
        super().__init__(doc)
        self.text = text
        self.times = times

    def do_execute(self):
        self.doc.append(self.text, self.times)

# %% [markdown] lang="de" tags=["subslide"] slide_id="example-usage"
#
# ### Regel Abschnitt Muster

# %% tags=["keep"]
def run_text_processing():
    doc = Document()
    while True:
        print("Document state:", doc.state)
        print("Commands: [m]odify, [a]ppend, [u]ndo, [r]edo, [q]uit")
        user_input = input("Enter command: ")
        if not user_input or user_input.lower().startswith("q"):
            break
        elif user_input.lower().startswith("u"):
            undo()
        elif user_input.lower().startswith("r"):
            redo()
        else:
            command = create_command(doc, user_input)
            command.execute()

# %% tags=["keep", "subslide"] slide_id="function-create-command"
def create_command(doc: Document, user_input: str) -> Command:
    command, *args = user_input.split()
    if command.lower().startswith("m"):
        new_state = " ".join(args) or "<empty>"
        return ModifyCommand(doc, new_state)
    elif command.lower().startswith("a"):
        text = args[0] if args else "!"
        times = int(args[1]) if len(args) > 1 else 1
        return AppendCommand(doc, text, times)
    else:
        raise ValueError(f"Unknown command: {command}")

# %%
# block item token beta

# %% [markdown] lang="de" tags=["slide"] slide_id="intent"
#
# ### Abschnitt
#
# abschnitt struktur fall funktion wert liste muster klasse liste text zahl aufgabe
# text klasse klasse text funktion klasse schritt liste ansatz klasse regel
# beispiel fall funktion funktion liste regel modul funktion

# %% [markdown] lang="de" tags=["subslide"] slide_id="also-known-as"
#
# ### Abschnitt Thema
#
# struktur inhalt klasse

# %% [markdown] lang="de" tags=["subslide"] slide_id="motivation"
#
# ### Regel Regel
#
# wert funktion fall schritt daten klasse inhalt
#
# - aufgabe regel inhalt wert funktion daten text thema muster inhalt
# - struktur daten ansatz beispiel klasse
# - ansatz liste funktion liste muster
# - beispiel abschnitt regel funktion text zahl ansatz
# - abschnitt klasse funktion modul modul inhalt

# %% [markdown] lang="de" tags=["subslide"] slide_id="each-command-implemented"
#
# beispiel daten daten abschnitt fall daten fall
#
# - liste schritt thema daten zahl struktur hinweis
# - fall muster zahl abschnitt wert liste fall inhalt modul muster
# - daten aufgabe struktur aufgabe klasse daten aufgabe liste abschnitt thema
# klasse schritt

# %% [markdown] lang="de" tags=["subslide"] slide_id="structure"
#
# ### Thema Daten
#
# hinweis muster beispiel inhalt
# aufgabe funktion beispiel text zahl beispiel hinweis

# %% [markdown] lang="de" tags=["subslide"] slide_id="participants"
#
# ### Modul Zahl
#
# - zahl wert
# hinweis schritt daten thema abschnitt struktur regel hinweis abschnitt
# - schritt thema modul
# abschnitt aufgabe muster hinweis schritt muster daten aufgabe fall fall
# ansatz liste
# muster liste schritt aufgabe abschnitt struktur hinweis funktion text muster
# hinweis schritt daten
# - inhalt struktur
# fall thema struktur daten regel struktur muster abschnitt struktur abschnitt
# - muster daten
# inhalt struktur abschnitt schritt text fall wert schritt struktur abschnitt

# %% [markdown] lang="de" tags=["subslide"] slide_id="sequence-diagram"
#
# ### Fall Struktur Schritt
#
# modul fall fall fall schritt thema
# zahl struktur thema muster aufgabe fall aufgabe daten

# %% [markdown] lang="de" tags=["subslide"] slide_id="consequences"
#
# ### Beispiel Inhalt
#
# - struktur hinweis hinweis zahl funktion regel daten hinweis ansatz fall
# wert abschnitt daten zahl
# - regel funktion thema aufgabe liste thema regel daten zahl wert aufgabe regel
# - muster inhalt fall wert text fall thema schritt wert daten text hinweis schritt
# klasse schritt
# - abschnitt daten abschnitt liste fall inhalt funktion inhalt beispiel abschnitt funktion

# %% [markdown] lang="de" tags=["subslide"] slide_id="implementation"
#
# ### Hinweis Modul Regel
#
# - beispiel schritt schritt fall liste funktion zahl modul struktur fall abschnitt
# daten liste liste fall klasse modul aufgabe daten text modul
# - hinweis

# %% tags=["keep", "subslide"] slide_id="import-document-command-undo"
from document_commands import Document, Command, undo, redo  # noqa
from typing import Callable  # noqa: E402

# %% tags=["keep"]
class SimpleCommand(Command):
    def __init__(self, doc: Document, action: Callable, *args, **kwargs):
        super().__init__(doc)
        self.action = action
        self.args = args
        self.kwargs = kwargs

    def do_execute(self):
        self.action(self.doc, *self.args, **self.kwargs)

# %% tags=["keep", "subslide"] slide_id="doc-2"
doc = Document()
template_command = SimpleCommand(doc, Document.modify, "Document Template")
append_command = SimpleCommand(doc, Document.append, "-123", 2)
modify_command = SimpleCommand(doc, Document.modify, None)

# %% tags=["keep"]
template_command.execute()
append_command.execute()
modify_command.execute()

# %% tags=["keep", "subslide"] slide_id="undo"
undo()

# %% tags=["keep"]
undo()

# %% tags=["keep"]
redo()

# %% tags=["keep", "subslide"] slide_id="simplecommand-execute"
SimpleCommand(
    doc, lambda doc, text: doc.modify(f"{text}? {text}!"), "That's new"
).execute()

# %% tags=["keep"]
redo()

# %% [markdown] lang="de" tags=["subslide", "workshop"] slide_id="workshop-command-pattern"
#
# ## Struktur Inhalt Klasse Daten
#
# ### Fall Klasse
#
# hinweis struktur liste fall abschnitt thema hinweis schritt modul regel
# zahl klasse thema inhalt funktion liste thema ansatz aufgabe funktion fall
# thema inhalt ansatz klasse abschnitt funktion ansatz abschnitt ansatz
# zahl hinweis daten inhalt ansatz muster schritt abschnitt text inhalt text fall
# fall inhalt beispiel modul abschnitt ansatz wert zahl fall struktur
# klasse beispiel schritt

# %% [markdown] lang="de" tags=["subslide"] slide_id="objective"
#
# ### Klasse
#
# schritt klasse inhalt klasse struktur thema ansatz struktur aufgabe
# struktur text inhalt modul liste text schritt fall modul modul zahl inhalt thema
# wert schritt aufgabe abschnitt abschnitt hinweis text klasse struktur
# thema abschnitt

# %% [markdown] lang="de" tags=["subslide"] slide_id="starter-code"
#
# ### Struktur Aufgabe

# %% tags=["keep"]
class Account:
    def __init__(self, initial_balance):
        self.balance = initial_balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: ${amount}. New Balance: ${self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: ${amount}. New Balance: ${self.balance}")
        else:
            print(f"Insufficient funds. Current Balance: ${self.balance}")

    def get_balance(self):
        return self.balance

# %% lang="de" tags=["subslide", "keep"] slide_id="class-atm"
class ATM:
    def __init__(self, initial_balance):
        self.account = Account(initial_balance)

    # wert thema hinweis funktion hinweis aufgabe zahl liste inhalt thema funktion
    # klasse muster muster klasse

# %% tags=["subslide", "alt"] slide_id="class-command"
from abc import ABC, abstractmethod  # noqa: E402

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass

# %% tags=["subslide", "alt"] slide_id="class-depositcommand"
class DepositCommand(Command):
    def __init__(self, account, amount):
        self.account = account
        self.amount = amount

    def execute(self):
        self.account.deposit(self.amount)

    def undo(self):
        print(f"Returning deposit of ${self.amount} to client.")
        self.account.withdraw(self.amount)  # Undo deposit by withdrawing

# %% tags=["alt", "subslide"] slide_id="class-withdrawcommand"
class WithdrawCommand(Command):
    def __init__(self, account, amount):
        self.account = account
        self.amount = amount

    def execute(self):
        self.account.withdraw(self.amount)

    def undo(self):
        print(f"Asking client to return ${self.amount}.")
        self.account.deposit(self.amount)  # Undo withdrawal by depositing

# %% tags=["subslide", "alt"] slide_id="class-atm-2"
class ATM:
    def __init__(self, initial_balance):
        self.account = Account(initial_balance)
        self.last_command = None

    def deposit(self, amount):
        self.last_command = DepositCommand(self.account, amount)
        self.last_command.execute()

    def withdraw(self, amount):
        self.last_command = WithdrawCommand(self.account, amount)
        self.last_command.execute()

    def undo_last_transaction(self):
        if self.last_command:
            self.last_command.undo()
            self.last_command = (
                None  # Ensure undo can only be called once for the last transaction
            )
        else:
            print("No transaction to undo.")

# %% tags=["subslide", "alt"] slide_id="function-run-atm"
def run_atm():
    atm = ATM(1000)
    atm.deposit(100)
    atm.withdraw(200)
    atm.undo_last_transaction()
    atm.undo_last_transaction()

# %% tags=["subslide", "alt"] slide_id="run-atm"
run_atm()
