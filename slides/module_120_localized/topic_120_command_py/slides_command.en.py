# j2 from 'macros.j2' import header_en
# {{ header_en("Topic Content Number") }}

# %% [markdown] lang="en" tags=["subslide"] slide_id="example-text-processing"
#
# ## Module Topic Data Class
#
# - hint data pattern number rule content value task case task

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="command-objects-for-document"
#
# ## List Value Rule Structure Number
#
# - example class task number class text module module data structure rule
# - task module content approach
# example pattern
# data section topic
# approach data example
# - structure task approach text section example
# - value class module task topic pattern content module

# %% tags=["keep", "subslide"] slide_id="import-abc-abstractmethod"
from abc import ABC, abstractmethod  # noqa: E402

# %%
class CommandV1(ABC):
    @abstractmethod
    def execute(self, doc: Document): ...

# %% [markdown] lang="en" tags=["subslide"] slide_id="modifycommandv1"
#
# ### Number Function Content

# %%
@dataclass
class ModifyCommandV1(CommandV1):
    change: str | None

    def execute(self, doc: Document):
        doc.modify(self.change)

# %% [markdown] lang="en" tags=["subslide"] slide_id="appendcommandv1"
#
# ### Number Text Case

# %% tags=["keep"]
@dataclass
class AppendCommandV1(CommandV1):
    text: str
    times: int = 1

    def execute(self, doc: Document):
        doc.append(self.text, self.times)

# %% [markdown] lang="en" tags=["subslide"] slide_id="usage"
#
# ### Data

# %%
template_command = ModifyCommandV1("Document Template")
append_command = AppendCommandV1("-append", 3)
clear_command = ModifyCommandV1(None)

# %%
doc = Document()
template_command.execute(doc)
append_command.execute(doc)
clear_command.execute(doc)

# %% [markdown] lang="en" tags=["subslide"] slide_id="functional-implementation"
#
# ## Example Module Case List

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="usage-2"
#
# ### Data

# %%
doc = Document()
template_command = ModifyCommandV2(doc, "Document Template")
append_command = AppendCommandV2(doc, "-append", 3)
clear_command = ModifyCommandV2(doc, None)

# %%
template_command.execute()
append_command.execute()
clear_command.execute()

# %% [markdown] lang="en" tags=["subslide"] slide_id="commands-undo-functionality"
#
# ## Section Pattern Approach Section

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="modifycommandv3"
#
# ### Step Pattern Text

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="appendcommandv3"
#
# ### Structure Function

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="usage-3"
#
# ### Data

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="img-src-img-command-example"
#
# pattern task list example module module
# number structure topic pattern task case task data

# %% [markdown] lang="en" tags=["subslide"] slide_id="improved-implementation"
#
# ## Data Class Content Module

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="undo-redo"
#
# ### Number Module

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

# %% [markdown] lang="en" tags=["subslide"] slide_id="modifycommand"
#
# ### Example Function

# %%
class ModifyCommand(Command):
    def __init__(self, doc: Document, change: str | None):
        super().__init__(doc)
        self.change = change

    def do_execute(self):
        self.doc.modify(self.change)

# %% [markdown] lang="en" tags=["subslide"] slide_id="appendcommand"
#
# ### Approach Step Function

# %%
class AppendCommand(Command):  # noqa: F811
    def __init__(self, doc: Document, text: str, times: int = 1):
        super().__init__(doc)
        self.text = text
        self.times = times

    def do_execute(self):
        self.doc.append(self.text, self.times)

# %% [markdown] lang="en" tags=["subslide"] slide_id="example-usage"
#
# ### Content Data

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

# %% [markdown] lang="en" tags=["slide"] slide_id="intent"
#
# ### Data Approach
#
# - rule list value approach function example task rule task case case example class
# hint number step step text data value function module example text hint
# number approach

# %% [markdown] lang="en" tags=["subslide"] slide_id="also-known-as"
#
# ### Example Value
#
# structure content class

# %% [markdown] lang="en" tags=["subslide"] slide_id="motivation"
#
# ### Rule Rule
#
# step structure rule approach number module
#
# - structure text class hint function text module topic structure
# - case function number list
# - data step section
# - list class class
# - approach data text content data

# %% [markdown] lang="en" tags=["subslide"] slide_id="each-command-implemented"
#
# example approach case step module approach
#
# - function section hint hint task task case
# - function value rule function text class example hint class text
# - content task case section example example example number value section content

# %% [markdown] lang="en" tags=["subslide"] slide_id="structure"
#
# ### Topic Function
#
# hint pattern example content approach
# task function example text number example hint task

# %% [markdown] lang="en" tags=["subslide"] slide_id="participants"
#
# ### Topic Approach
#
# - number value
# value function class text rule example data hint text
# - step topic module
# list section section text function example case content case hint
# class module hint rule structure value function pattern topic hint hint
# structure class
# - content
# step content structure value function structure hint task data
# - pattern data
# value text example value step number case value approach example structure

# %% [markdown] lang="en" tags=["subslide"] slide_id="sequence-diagram"
#
# ### Topic Task Number
#
# module case case case step topic section
# number structure topic pattern task case task data

# %% [markdown] lang="en" tags=["subslide"] slide_id="consequences"
#
# ### Data Module
#
# - value data class data approach data module text value structure task function content
# class structure
# - hint list number pattern hint example value step data data pattern
# - function list number pattern hint content rule function structure function pattern
# number
# - step pattern module class hint rule topic function rule content number

# %% [markdown] lang="en" tags=["subslide"] slide_id="implementation"
#
# ### Text Step Approach
#
# - rule case step hint hint text function module case data data rule list class
# number content hint content class
# - hint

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

# %% [markdown] lang="en" tags=["subslide", "workshop"] slide_id="workshop-command-pattern"
#
# ## Structure Content Class Data
#
# ### Number Function
#
# text list text function rule text text task data task rule step hint
# hint value text structure function structure case number example number
# structure number section task data data data value step task task value
# number case function case function class content number structure task rule
# topic structure section step number

# %% [markdown] lang="en" tags=["subslide"] slide_id="objective"
#
# ### Approach
#
# task pattern list case rule list pattern function text topic example hint
# text number text approach task topic module value section value pattern
# section approach value example function approach

# %% [markdown] lang="en" tags=["subslide"] slide_id="starter-code"
#
# ### Structure Task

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

# %% lang="en" tags=["subslide", "keep"] slide_id="class-atm"
class ATM:
    def __init__(self, initial_balance):
        self.account = Account(initial_balance)

    # data section value section list number rule step content list content
    # structure text example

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
